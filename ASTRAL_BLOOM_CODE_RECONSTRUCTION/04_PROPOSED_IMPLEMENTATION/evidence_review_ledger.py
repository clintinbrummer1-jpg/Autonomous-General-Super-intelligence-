"""Append-only evidence review ledger for NNAD candidate reasoning.

This records assessments and provenance. It does not decide semantic truth,
train model parameters, or automatically feed PICF-DAL.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Iterable


VERDICTS = {"supported", "partially_supported", "unsupported", "insufficient_evidence"}
ASSESSOR_KINDS = {"human", "automated_test", "model_assessment"}


@dataclass(frozen=True)
class EvidenceReference:
    source_id: str
    source_kind: str
    locator: str
    relevance: str


@dataclass(frozen=True)
class EvidenceReview:
    review_id: str
    idempotency_key: str
    candidate_id: str
    original_intent: str
    verdict: str
    rationale: str
    assessor_id: str
    assessor_kind: str
    evidence: tuple[EvidenceReference, ...]
    created_at: str


class IdempotencyConflict(ValueError):
    """An idempotency key was reused for a different review payload."""


class EvidenceReviewLedger:
    """SQLite ledger with immutable review records and idempotent submission."""

    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)
        Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS evidence_reviews (
                    review_id TEXT PRIMARY KEY,
                    idempotency_key TEXT NOT NULL UNIQUE,
                    payload_hash TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)

    def _connect(self):
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        return connection

    @staticmethod
    def _required_text(value, field):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string")
        return value.strip()

    @classmethod
    def _normalise_evidence(cls, evidence: Iterable[EvidenceReference]):
        if isinstance(evidence, (str, bytes)):
            raise ValueError("evidence must be an iterable of EvidenceReference")
        try:
            items = tuple(evidence)
        except TypeError as exc:
            raise ValueError("evidence must be iterable") from exc
        normalised = []
        for item in items:
            if not isinstance(item, EvidenceReference):
                raise ValueError("each evidence item must be an EvidenceReference")
            normalised.append({
                "source_id": cls._required_text(item.source_id, "evidence.source_id"),
                "source_kind": cls._required_text(item.source_kind, "evidence.source_kind"),
                "locator": cls._required_text(item.locator, "evidence.locator"),
                "relevance": cls._required_text(item.relevance, "evidence.relevance"),
            })
        return normalised

    def submit(
        self,
        *,
        review_id: str,
        idempotency_key: str,
        candidate_id: str,
        original_intent: str,
        verdict: str,
        rationale: str,
        assessor_id: str,
        assessor_kind: str,
        evidence: Iterable[EvidenceReference] = (),
    ) -> EvidenceReview:
        fields = {
            "review_id": self._required_text(review_id, "review_id"),
            "idempotency_key": self._required_text(idempotency_key, "idempotency_key"),
            "candidate_id": self._required_text(candidate_id, "candidate_id"),
            "original_intent": self._required_text(original_intent, "original_intent"),
            "verdict": self._required_text(verdict, "verdict"),
            "rationale": self._required_text(rationale, "rationale"),
            "assessor_id": self._required_text(assessor_id, "assessor_id"),
            "assessor_kind": self._required_text(assessor_kind, "assessor_kind"),
        }
        if fields["verdict"] not in VERDICTS:
            raise ValueError("verdict is not recognised")
        if fields["assessor_kind"] not in ASSESSOR_KINDS:
            raise ValueError("assessor_kind is not recognised")
        evidence_items = self._normalise_evidence(evidence)
        if fields["verdict"] in {"supported", "partially_supported"} and not evidence_items:
            raise ValueError("supported verdicts require at least one evidence reference")

        payload = {**fields, "evidence": evidence_items}
        payload_json = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        payload_hash = hashlib.sha256(payload_json.encode("utf-8")).hexdigest()
        created_at = datetime.now(timezone.utc).isoformat()

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            existing = connection.execute(
                "SELECT payload_hash, payload_json, created_at FROM evidence_reviews WHERE idempotency_key = ?",
                (fields["idempotency_key"],),
            ).fetchone()
            if existing is not None:
                if existing["payload_hash"] != payload_hash:
                    raise IdempotencyConflict("idempotency key already belongs to a different review")
                return self._to_review(fields["review_id"], fields["idempotency_key"],
                                       json.loads(existing["payload_json"]), existing["created_at"])
            connection.execute(
                "INSERT INTO evidence_reviews "
                "(review_id, idempotency_key, payload_hash, payload_json, created_at) VALUES (?, ?, ?, ?, ?)",
                (fields["review_id"], fields["idempotency_key"], payload_hash, payload_json, created_at),
            )
        return self._to_review(fields["review_id"], fields["idempotency_key"], payload, created_at)

    @staticmethod
    def _to_review(review_id, idempotency_key, payload, created_at):
        evidence = tuple(EvidenceReference(**item) for item in payload["evidence"])
        return EvidenceReview(
            review_id=review_id,
            idempotency_key=idempotency_key,
            candidate_id=payload["candidate_id"],
            original_intent=payload["original_intent"],
            verdict=payload["verdict"],
            rationale=payload["rationale"],
            assessor_id=payload["assessor_id"],
            assessor_kind=payload["assessor_kind"],
            evidence=evidence,
            created_at=created_at,
        )

    def get_by_idempotency_key(self, idempotency_key: str):
        key = self._required_text(idempotency_key, "idempotency_key")
        with self._connect() as connection:
            row = connection.execute(
                "SELECT review_id, idempotency_key, payload_json, created_at "
                "FROM evidence_reviews WHERE idempotency_key = ?", (key,)
            ).fetchone()
        if row is None:
            return None
        return self._to_review(row["review_id"], row["idempotency_key"],
                               json.loads(row["payload_json"]), row["created_at"])

    def list_reviews(self, candidate_id: str | None = None):
        query = "SELECT review_id, idempotency_key, payload_json, created_at FROM evidence_reviews"
        args = ()
        if candidate_id is not None:
            query += " WHERE json_extract(payload_json, '$.candidate_id') = ?"
            args = (self._required_text(candidate_id, "candidate_id"),)
        query += " ORDER BY created_at, review_id"
        with self._connect() as connection:
            rows = connection.execute(query, args).fetchall()
        return [
            self._to_review(row["review_id"], row["idempotency_key"],
                            json.loads(row["payload_json"]), row["created_at"])
            for row in rows
        ]
