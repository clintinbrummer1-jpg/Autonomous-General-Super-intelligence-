"""Persistent, auditable feedback updates for PICF-DAL reasoning paths.

This module stores explicit path provenance and scalar feedback weights. It is
not a language-model trainer, quantum simulator, or semantic correctness oracle.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import threading
from typing import Dict, List, Optional


@dataclass
class PathRecord:
    path_id: str
    anchor_id: str
    original_intent: str
    candidate: str
    weight: float
    status: str = "active"
    feedback_count: int = 0
    created_at: str = ""
    updated_at: str = ""


@dataclass
class FeedbackEvent:
    event_type: str
    timestamp: str
    path_id: str
    score: Optional[float] = None
    rationale: str = ""
    source: str = "user"
    previous_weight: Optional[float] = None
    new_weight: Optional[float] = None
    anchor_id: Optional[str] = None
    original_intent: Optional[str] = None
    candidate: Optional[str] = None


class FeedbackEngine:
    """Append-only JSONL ledger with replayable path-weight state."""

    def __init__(
        self,
        ledger_path: str,
        learning_rate: float = 0.2,
        initial_weight: float = 0.5,
        prune_threshold: float = 0.05,
    ) -> None:
        for name, value in (
            ("learning_rate", learning_rate),
            ("initial_weight", initial_weight),
            ("prune_threshold", prune_threshold),
        ):
            if not isinstance(value, (int, float)) or not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be between 0 and 1")
        self.ledger_path = Path(ledger_path)
        self.learning_rate = float(learning_rate)
        self.initial_weight = float(initial_weight)
        self.prune_threshold = float(prune_threshold)
        self._paths: Dict[str, PathRecord] = {}
        self._lock = threading.RLock()
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        self._replay()

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat()

    def _append(self, event: FeedbackEvent) -> None:
        with self.ledger_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(asdict(event), ensure_ascii=False) + "\n")
            handle.flush()
            os.fsync(handle.fileno())

    def _replay(self) -> None:
        if not self.ledger_path.exists():
            return
        with self._lock, self.ledger_path.open("r", encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                if not line.strip():
                    continue
                try:
                    event = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid feedback ledger JSON at line {line_number}") from exc
                kind = event.get("event_type")
                if kind == "path_registered":
                    record = PathRecord(
                        path_id=event["path_id"],
                        anchor_id=event["anchor_id"],
                        original_intent=event["original_intent"],
                        candidate=event["candidate"],
                        weight=float(event["new_weight"]),
                        status="active" if float(event["new_weight"]) > self.prune_threshold else "pruned",
                        created_at=event["timestamp"],
                        updated_at=event["timestamp"],
                    )
                    self._paths[record.path_id] = record
                elif kind == "feedback_applied":
                    record = self._paths.get(event["path_id"])
                    if record is None:
                        raise ValueError(f"Feedback references unknown path {event['path_id']!r}")
                    record.weight = float(event["new_weight"])
                    record.feedback_count += 1
                    record.status = "pruned" if record.weight <= self.prune_threshold else "active"
                    record.updated_at = event["timestamp"]
                else:
                    raise ValueError(f"Unknown feedback event type at line {line_number}: {kind!r}")

    def register_path(
        self,
        path_id: str,
        anchor_id: str,
        original_intent: str,
        candidate: str,
        initial_weight: Optional[float] = None,
    ) -> PathRecord:
        values = (path_id, anchor_id, original_intent, candidate)
        if any(not isinstance(value, str) or not value.strip() for value in values):
            raise ValueError("path_id, anchor_id, original_intent and candidate are required")
        weight = self.initial_weight if initial_weight is None else initial_weight
        if not isinstance(weight, (int, float)) or not 0.0 <= weight <= 1.0:
            raise ValueError("initial_weight must be between 0 and 1")
        with self._lock:
            if path_id in self._paths:
                raise ValueError(f"path {path_id!r} is already registered")
            timestamp = self._now()
            self._append(FeedbackEvent(
                event_type="path_registered", timestamp=timestamp, path_id=path_id,
                new_weight=float(weight), anchor_id=anchor_id,
                original_intent=original_intent, candidate=candidate,
            ))
            record = PathRecord(
                path_id, anchor_id, original_intent, candidate, float(weight),
                "active" if weight > self.prune_threshold else "pruned",
                0, timestamp, timestamp,
            )
            self._paths[path_id] = record
            return PathRecord(**asdict(record))

    def apply_feedback(
        self,
        path_id: str,
        score: float,
        rationale: str = "",
        source: str = "user",
        expected_anchor_id: Optional[str] = None,
    ) -> PathRecord:
        """Apply signed feedback in [-1, 1]; positive reinforces, negative reduces."""
        if not isinstance(score, (int, float)) or not -1.0 <= score <= 1.0:
            raise ValueError("score must be a number between -1 and 1")
        if not isinstance(source, str) or not source.strip():
            raise ValueError("source must be a non-empty string")
        with self._lock:
            record = self._paths.get(path_id)
            if record is None:
                raise KeyError(f"unknown path: {path_id}")
            if expected_anchor_id is not None and expected_anchor_id != record.anchor_id:
                raise ValueError("feedback anchor does not match the registered path")
            previous = record.weight
            updated = min(1.0, max(0.0, previous + self.learning_rate * float(score)))
            timestamp = self._now()
            self._append(FeedbackEvent(
                event_type="feedback_applied", timestamp=timestamp, path_id=path_id,
                score=float(score), rationale=rationale, source=source,
                previous_weight=previous, new_weight=updated,
            ))
            record.weight = updated
            record.feedback_count += 1
            record.status = "pruned" if updated <= self.prune_threshold else "active"
            record.updated_at = timestamp
            return PathRecord(**asdict(record))

    def get_path(self, path_id: str) -> Optional[PathRecord]:
        with self._lock:
            record = self._paths.get(path_id)
            return None if record is None else PathRecord(**asdict(record))

    def list_paths(self, status: Optional[str] = None) -> List[PathRecord]:
        if status not in (None, "active", "pruned"):
            raise ValueError("status must be 'active', 'pruned' or None")
        with self._lock:
            records = [
                PathRecord(**asdict(record))
                for record in self._paths.values()
                if status is None or record.status == status
            ]
            return sorted(records, key=lambda item: item.path_id)
