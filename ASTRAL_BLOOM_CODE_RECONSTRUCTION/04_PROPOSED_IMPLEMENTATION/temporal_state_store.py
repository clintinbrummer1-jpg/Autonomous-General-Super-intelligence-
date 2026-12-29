"""Isolated proposed temporal-state event store for NNAD.

Uses SQLite transactions for a durable event history and a materialized current
state. It is not connected to the existing Gemi/Chloe runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
import sqlite3
from typing import Optional

from nnad_contracts import ContractError, PROFILES


@dataclass(frozen=True)
class TemporalState:
    state_id: str
    profile_id: str
    sequence_id: str
    current_packet_id: str
    prior_packet_ids: tuple[str, ...]
    state_revision: int
    created_at: str
    updated_at: str
    expires_at: Optional[str]
    owner_id: str


@dataclass(frozen=True)
class TemporalStateEvent:
    event_id: str
    state_id: str
    revision: int
    previous_packet_id: Optional[str]
    current_packet_id: str
    occurred_at: str
    owner_id: str


def _required(value: object, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ContractError(f"{name} must be a non-empty string")
    return value


def _revision(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ContractError("expected_revision must be a positive integer")
    return value


class TemporalStateStore:
    """SQLite-backed append-only transitions with optimistic revision checks."""

    def __init__(self, database_path: str):
        self.database_path = _required(database_path, "database_path")
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path, timeout=10.0)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS temporal_state_events (
                    event_id TEXT PRIMARY KEY,
                    state_id TEXT NOT NULL,
                    revision INTEGER NOT NULL,
                    previous_packet_id TEXT,
                    current_packet_id TEXT NOT NULL,
                    occurred_at TEXT NOT NULL,
                    owner_id TEXT NOT NULL,
                    UNIQUE(state_id, revision)
                )
            """)
            connection.execute("""
                CREATE TABLE IF NOT EXISTS temporal_state_current (
                    state_id TEXT PRIMARY KEY,
                    profile_id TEXT NOT NULL,
                    sequence_id TEXT NOT NULL,
                    current_packet_id TEXT NOT NULL,
                    prior_packet_ids_json TEXT NOT NULL,
                    state_revision INTEGER NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    expires_at TEXT,
                    owner_id TEXT NOT NULL,
                    FOREIGN KEY(state_id, state_revision)
                      REFERENCES temporal_state_events(state_id, revision)
                )
            """)

    @staticmethod
    def _state(row: sqlite3.Row) -> TemporalState:
        try:
            prior = json.loads(row["prior_packet_ids_json"])
        except (TypeError, json.JSONDecodeError) as exc:
            raise ContractError("stored temporal history is corrupt") from exc
        if not isinstance(prior, list) or any(not isinstance(item, str) for item in prior):
            raise ContractError("stored temporal history has invalid shape")
        return TemporalState(
            state_id=row["state_id"],
            profile_id=row["profile_id"],
            sequence_id=row["sequence_id"],
            current_packet_id=row["current_packet_id"],
            prior_packet_ids=tuple(prior),
            state_revision=row["state_revision"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            expires_at=row["expires_at"],
            owner_id=row["owner_id"],
        )

    def create_state(
        self, *, state_id: str, profile_id: str, sequence_id: str,
        initial_packet_id: str, owner_id: str, created_at: str,
        expires_at: Optional[str] = None, event_id: str,
    ) -> TemporalState:
        state_id = _required(state_id, "state_id")
        profile_id = _required(profile_id, "profile_id")
        sequence_id = _required(sequence_id, "sequence_id")
        initial_packet_id = _required(initial_packet_id, "initial_packet_id")
        owner_id = _required(owner_id, "owner_id")
        created_at = _required(created_at, "created_at")
        event_id = _required(event_id, "event_id")
        if expires_at is not None:
            expires_at = _required(expires_at, "expires_at")
        if profile_id not in PROFILES:
            raise ContractError(f"unknown architecture profile: {profile_id}")
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                """INSERT INTO temporal_state_events
                   (event_id,state_id,revision,previous_packet_id,current_packet_id,occurred_at,owner_id)
                   VALUES (?,?,?,?,?,?,?)""",
                (event_id, state_id, 1, None, initial_packet_id, created_at, owner_id),
            )
            connection.execute(
                """INSERT INTO temporal_state_current
                   (state_id,profile_id,sequence_id,current_packet_id,prior_packet_ids_json,
                    state_revision,created_at,updated_at,expires_at,owner_id)
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",
                (state_id, profile_id, sequence_id, initial_packet_id, "[]",
                 1, created_at, created_at, expires_at, owner_id),
            )
            row = connection.execute(
                "SELECT * FROM temporal_state_current WHERE state_id=?", (state_id,)
            ).fetchone()
            connection.commit()
            return self._state(row)
        except sqlite3.IntegrityError as exc:
            connection.rollback()
            raise ContractError(f"state or event already exists / violates integrity: {exc}") from exc
        finally:
            connection.close()

    def get_state(self, state_id: str) -> Optional[TemporalState]:
        state_id = _required(state_id, "state_id")
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM temporal_state_current WHERE state_id=?", (state_id,)
            ).fetchone()
            return None if row is None else self._state(row)

    def transition(
        self, *, state_id: str, expected_revision: int,
        next_packet_id: str, owner_id: str, occurred_at: str, event_id: str,
    ) -> TemporalState:
        state_id = _required(state_id, "state_id")
        expected_revision = _revision(expected_revision)
        next_packet_id = _required(next_packet_id, "next_packet_id")
        owner_id = _required(owner_id, "owner_id")
        occurred_at = _required(occurred_at, "occurred_at")
        event_id = _required(event_id, "event_id")
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT * FROM temporal_state_current WHERE state_id=?", (state_id,)
            ).fetchone()
            if row is None:
                raise ContractError(f"unknown temporal state: {state_id}")
            if row["owner_id"] != owner_id:
                raise ContractError("temporal state owner mismatch")
            if row["state_revision"] != expected_revision:
                raise ContractError(
                    f"revision conflict: expected {expected_revision}, "
                    f"current {row['state_revision']}"
                )
            prior = json.loads(row["prior_packet_ids_json"])
            previous_packet_id = row["current_packet_id"]
            revision = expected_revision + 1
            connection.execute(
                """INSERT INTO temporal_state_events
                   (event_id,state_id,revision,previous_packet_id,current_packet_id,occurred_at,owner_id)
                   VALUES (?,?,?,?,?,?,?)""",
                (event_id, state_id, revision, previous_packet_id,
                 next_packet_id, occurred_at, owner_id),
            )
            prior.append(previous_packet_id)
            connection.execute(
                """UPDATE temporal_state_current
                   SET current_packet_id=?, prior_packet_ids_json=?,
                       state_revision=?, updated_at=?
                   WHERE state_id=? AND state_revision=?""",
                (next_packet_id, json.dumps(prior, separators=(",", ":")),
                 revision, occurred_at, state_id, expected_revision),
            )
            updated = connection.execute(
                "SELECT * FROM temporal_state_current WHERE state_id=?", (state_id,)
            ).fetchone()
            connection.commit()
            return self._state(updated)
        except ContractError:
            connection.rollback()
            raise
        except sqlite3.IntegrityError as exc:
            connection.rollback()
            raise ContractError(f"event identity or revision conflict: {exc}") from exc
        finally:
            connection.close()

    def list_events(self, state_id: str) -> tuple[TemporalStateEvent, ...]:
        state_id = _required(state_id, "state_id")
        with self._connect() as connection:
            rows = connection.execute(
                """SELECT * FROM temporal_state_events
                   WHERE state_id=? ORDER BY revision ASC""", (state_id,)
            ).fetchall()
        return tuple(
            TemporalStateEvent(
                event_id=row["event_id"], state_id=row["state_id"],
                revision=row["revision"], previous_packet_id=row["previous_packet_id"],
                current_packet_id=row["current_packet_id"],
                occurred_at=row["occurred_at"], owner_id=row["owner_id"],
            )
            for row in rows
        )
