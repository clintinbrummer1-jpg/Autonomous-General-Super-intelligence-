"""Isolated proposed Anchor Post registry with provenance and lineage.

Anchor Posts reference packet and temporal-state identifiers. This registry does
not assert that those external objects exist; cross-store validation belongs in
a future integration adapter. Existing Gemi/Chloe runtime is not modified.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
import sqlite3
from typing import Optional

from nnad_contracts import ContractError, PROFILES


ANCHOR_STATUSES = ("active", "superseded", "archived")


def _required(value: object, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ContractError(f"{name} must be a non-empty string")
    return value


def _revision(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ContractError("expected_revision must be a positive integer")
    return value


@dataclass(frozen=True)
class AnchorRecord:
    anchor_id: str
    profile_id: str
    sequence_id: str
    temporal_state_id: str
    packet_id: str
    parent_anchor_id: Optional[str]
    anchor_kind: str
    label: str
    source_component: str
    source_record_id: str
    source_timestamp: str
    revision: int
    status: str
    created_at: str
    updated_at: str
    owner_id: str


@dataclass(frozen=True)
class AnchorEvent:
    event_id: str
    anchor_id: str
    revision: int
    event_type: str
    payload: dict
    occurred_at: str
    owner_id: str


class AnchorPostRegistry:
    """SQLite registry with immutable parent lineage and append-only revisions."""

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
                CREATE TABLE IF NOT EXISTS anchor_events (
                    event_id TEXT PRIMARY KEY,
                    anchor_id TEXT NOT NULL,
                    revision INTEGER NOT NULL,
                    event_type TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    occurred_at TEXT NOT NULL,
                    owner_id TEXT NOT NULL,
                    UNIQUE(anchor_id, revision)
                )
            """)
            connection.execute("""
                CREATE TABLE IF NOT EXISTS anchor_current (
                    anchor_id TEXT PRIMARY KEY,
                    profile_id TEXT NOT NULL,
                    sequence_id TEXT NOT NULL,
                    temporal_state_id TEXT NOT NULL,
                    packet_id TEXT NOT NULL,
                    parent_anchor_id TEXT,
                    anchor_kind TEXT NOT NULL,
                    label TEXT NOT NULL,
                    source_component TEXT NOT NULL,
                    source_record_id TEXT NOT NULL,
                    source_timestamp TEXT NOT NULL,
                    revision INTEGER NOT NULL,
                    status TEXT NOT NULL CHECK(status IN ('active','superseded','archived')),
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    owner_id TEXT NOT NULL,
                    FOREIGN KEY(anchor_id, revision)
                      REFERENCES anchor_events(anchor_id, revision),
                    FOREIGN KEY(parent_anchor_id) REFERENCES anchor_current(anchor_id)
                )
            """)

    @staticmethod
    def _record(row: sqlite3.Row) -> AnchorRecord:
        return AnchorRecord(
            anchor_id=row["anchor_id"], profile_id=row["profile_id"],
            sequence_id=row["sequence_id"], temporal_state_id=row["temporal_state_id"],
            packet_id=row["packet_id"], parent_anchor_id=row["parent_anchor_id"],
            anchor_kind=row["anchor_kind"], label=row["label"],
            source_component=row["source_component"],
            source_record_id=row["source_record_id"],
            source_timestamp=row["source_timestamp"], revision=row["revision"],
            status=row["status"], created_at=row["created_at"],
            updated_at=row["updated_at"], owner_id=row["owner_id"],
        )

    @staticmethod
    def _snapshot(record: AnchorRecord) -> dict:
        return {
            "anchor_id": record.anchor_id, "profile_id": record.profile_id,
            "sequence_id": record.sequence_id,
            "temporal_state_id": record.temporal_state_id,
            "packet_id": record.packet_id, "parent_anchor_id": record.parent_anchor_id,
            "anchor_kind": record.anchor_kind, "label": record.label,
            "source_component": record.source_component,
            "source_record_id": record.source_record_id,
            "source_timestamp": record.source_timestamp,
            "revision": record.revision, "status": record.status,
            "created_at": record.created_at, "updated_at": record.updated_at,
            "owner_id": record.owner_id,
        }

    def create_anchor(
        self, *, anchor_id: str, profile_id: str, sequence_id: str,
        temporal_state_id: str, packet_id: str, anchor_kind: str, label: str,
        source_component: str, source_record_id: str, source_timestamp: str,
        created_at: str, owner_id: str, event_id: str,
        parent_anchor_id: Optional[str] = None,
    ) -> AnchorRecord:
        fields = {
            "anchor_id": anchor_id, "profile_id": profile_id,
            "sequence_id": sequence_id, "temporal_state_id": temporal_state_id,
            "packet_id": packet_id, "anchor_kind": anchor_kind, "label": label,
            "source_component": source_component, "source_record_id": source_record_id,
            "source_timestamp": source_timestamp, "created_at": created_at,
            "owner_id": owner_id, "event_id": event_id,
        }
        for name, value in fields.items():
            fields[name] = _required(value, name)
        if parent_anchor_id is not None:
            parent_anchor_id = _required(parent_anchor_id, "parent_anchor_id")
            if parent_anchor_id == anchor_id:
                raise ContractError("an anchor cannot be its own parent")
        if profile_id not in PROFILES:
            raise ContractError(f"unknown architecture profile: {profile_id}")

        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            if parent_anchor_id is not None:
                parent = connection.execute(
                    "SELECT * FROM anchor_current WHERE anchor_id=?", (parent_anchor_id,)
                ).fetchone()
                if parent is None:
                    raise ContractError(f"unknown parent anchor: {parent_anchor_id}")
                if (parent["profile_id"], parent["sequence_id"], parent["owner_id"]) != (
                    profile_id, sequence_id, owner_id
                ):
                    raise ContractError("parent anchor profile, sequence or owner mismatch")
                if parent["status"] == "archived":
                    raise ContractError("archived anchor cannot be used as a new parent")
            record = AnchorRecord(
                anchor_id=anchor_id, profile_id=profile_id, sequence_id=sequence_id,
                temporal_state_id=temporal_state_id, packet_id=packet_id,
                parent_anchor_id=parent_anchor_id, anchor_kind=anchor_kind, label=label,
                source_component=source_component, source_record_id=source_record_id,
                source_timestamp=source_timestamp, revision=1, status="active",
                created_at=created_at, updated_at=created_at, owner_id=owner_id,
            )
            snapshot = self._snapshot(record)
            payload = json.dumps(snapshot, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
            connection.execute(
                """INSERT INTO anchor_events
                   (event_id,anchor_id,revision,event_type,payload_json,occurred_at,owner_id)
                   VALUES (?,?,?,?,?,?,?)""",
                (event_id, anchor_id, 1, "created", payload, created_at, owner_id),
            )
            connection.execute(
                """INSERT INTO anchor_current
                   (anchor_id,profile_id,sequence_id,temporal_state_id,packet_id,parent_anchor_id,
                    anchor_kind,label,source_component,source_record_id,source_timestamp,revision,
                    status,created_at,updated_at,owner_id)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (anchor_id, profile_id, sequence_id, temporal_state_id, packet_id,
                 parent_anchor_id, anchor_kind, label, source_component, source_record_id,
                 source_timestamp, 1, "active", created_at, created_at, owner_id),
            )
            connection.commit()
            return record
        except ContractError:
            connection.rollback()
            raise
        except sqlite3.IntegrityError as exc:
            connection.rollback()
            raise ContractError(f"anchor or event identity conflict: {exc}") from exc
        finally:
            connection.close()

    def get_anchor(self, anchor_id: str) -> Optional[AnchorRecord]:
        anchor_id = _required(anchor_id, "anchor_id")
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM anchor_current WHERE anchor_id=?", (anchor_id,)
            ).fetchone()
            return None if row is None else self._record(row)

    def revise_anchor(
        self, *, anchor_id: str, expected_revision: int, owner_id: str,
        event_id: str, occurred_at: str, temporal_state_id: Optional[str] = None,
        packet_id: Optional[str] = None, label: Optional[str] = None,
        status: Optional[str] = None,
    ) -> AnchorRecord:
        anchor_id = _required(anchor_id, "anchor_id")
        expected_revision = _revision(expected_revision)
        owner_id = _required(owner_id, "owner_id")
        event_id = _required(event_id, "event_id")
        occurred_at = _required(occurred_at, "occurred_at")
        updates = {}
        for name, value in (
            ("temporal_state_id", temporal_state_id), ("packet_id", packet_id),
            ("label", label), ("status", status),
        ):
            if value is not None:
                updates[name] = _required(value, name)
        if not updates:
            raise ContractError("at least one anchor field must be revised")
        if "status" in updates and updates["status"] not in ANCHOR_STATUSES:
            raise ContractError(f"status must be one of {ANCHOR_STATUSES}")

        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT * FROM anchor_current WHERE anchor_id=?", (anchor_id,)
            ).fetchone()
            if row is None:
                raise ContractError(f"unknown anchor: {anchor_id}")
            if row["owner_id"] != owner_id:
                raise ContractError("anchor owner mismatch")
            if row["revision"] != expected_revision:
                raise ContractError(
                    f"revision conflict: expected {expected_revision}, current {row['revision']}"
                )
            if row["status"] == "archived":
                raise ContractError("archived anchor is immutable")
            if row["status"] == "superseded" and updates.get("status") == "active":
                raise ContractError("superseded anchor cannot be reactivated")
            values = {key: row[key] for key in row.keys()}
            values.update(updates)
            values["revision"] = expected_revision + 1
            values["updated_at"] = occurred_at
            updated = AnchorRecord(**values)
            event_type = "status_changed" if set(updates) == {"status"} else "revised"
            payload = json.dumps(
                self._snapshot(updated), sort_keys=True, separators=(",", ":"), ensure_ascii=False
            )
            connection.execute(
                """INSERT INTO anchor_events
                   (event_id,anchor_id,revision,event_type,payload_json,occurred_at,owner_id)
                   VALUES (?,?,?,?,?,?,?)""",
                (event_id, anchor_id, updated.revision, event_type, payload, occurred_at, owner_id),
            )
            assignments = ", ".join(f"{key}=?" for key in updates)
            params = list(updates.values()) + [updated.revision, occurred_at, anchor_id, expected_revision]
            connection.execute(
                f"UPDATE anchor_current SET {assignments}, revision=?, updated_at=? "
                "WHERE anchor_id=? AND revision=?", params,
            )
            connection.commit()
            return updated
        except ContractError:
            connection.rollback()
            raise
        except sqlite3.IntegrityError as exc:
            connection.rollback()
            raise ContractError(f"anchor event identity or revision conflict: {exc}") from exc
        finally:
            connection.close()

    def list_events(self, anchor_id: str) -> tuple[AnchorEvent, ...]:
        anchor_id = _required(anchor_id, "anchor_id")
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM anchor_events WHERE anchor_id=? ORDER BY revision",
                (anchor_id,),
            ).fetchall()
        events = []
        for row in rows:
            try:
                payload = json.loads(row["payload_json"])
            except (TypeError, json.JSONDecodeError) as exc:
                raise ContractError("stored anchor event payload is corrupt") from exc
            events.append(AnchorEvent(
                event_id=row["event_id"], anchor_id=row["anchor_id"],
                revision=row["revision"], event_type=row["event_type"],
                payload=payload, occurred_at=row["occurred_at"], owner_id=row["owner_id"],
            ))
        return tuple(events)

    def lineage(self, anchor_id: str) -> tuple[AnchorRecord, ...]:
        """Return root-to-anchor lineage; parent links are immutable."""
        anchor_id = _required(anchor_id, "anchor_id")
        chain = []
        seen = set()
        with self._connect() as connection:
            current_id = anchor_id
            while current_id is not None:
                if current_id in seen:
                    raise ContractError("anchor lineage cycle detected")
                seen.add(current_id)
                row = connection.execute(
                    "SELECT * FROM anchor_current WHERE anchor_id=?", (current_id,)
                ).fetchone()
                if row is None:
                    if not chain:
                        return ()
                    raise ContractError("anchor lineage references a missing parent")
                record = self._record(row)
                chain.append(record)
                current_id = record.parent_anchor_id
        return tuple(reversed(chain))
