"""Context-validating adapter to the existing PICF-DAL FeedbackEngine.

This adapter validates Anchor Post and Temporal State references before
registering a reasoning path or applying feedback. It does not train an LLM.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from nnad_contracts import ContractError


FEEDBACK_SOURCES = ("user", "automated_test", "environment_telemetry", "model_assessment")


@dataclass(frozen=True)
class ValidatedPathContext:
    path_id: str
    anchor_id: str
    profile_id: str
    sequence_id: str
    temporal_state_id: str
    source_packet_id: str


class PICFDALContextAdapter:
    """Validate cross-component context, then delegate scalar updates unchanged."""

    def __init__(self, *, feedback_engine: Any, anchor_registry: Any,
                 temporal_store: Any):
        for name, value in (
            ("feedback_engine", feedback_engine),
            ("anchor_registry", anchor_registry),
            ("temporal_store", temporal_store),
        ):
            if value is None:
                raise ContractError(f"{name} is required")
        self.feedback_engine = feedback_engine
        self.anchor_registry = anchor_registry
        self.temporal_store = temporal_store

    def _resolve_context(self, *, anchor_id: str, temporal_state_id: str,
                         source_packet_id: str) -> ValidatedPathContext:
        for name, value in (
            ("anchor_id", anchor_id), ("temporal_state_id", temporal_state_id),
            ("source_packet_id", source_packet_id),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ContractError(f"{name} must be a non-empty string")
        anchor = self.anchor_registry.get_anchor(anchor_id)
        if anchor is None:
            raise ContractError(f"unknown anchor: {anchor_id}")
        if anchor.status != "active":
            raise ContractError("feedback requires an active anchor")
        if anchor.temporal_state_id != temporal_state_id:
            raise ContractError("anchor temporal-state reference mismatch")
        if anchor.packet_id != source_packet_id:
            raise ContractError("anchor source-packet reference mismatch")
        state = self.temporal_store.get_state(temporal_state_id)
        if state is None:
            raise ContractError(f"unknown temporal state: {temporal_state_id}")
        if (anchor.profile_id, anchor.sequence_id, anchor.owner_id) != (
            state.profile_id, state.sequence_id, state.owner_id
        ):
            raise ContractError("anchor and temporal state context mismatch")
        known_packets = {state.current_packet_id, *state.prior_packet_ids}
        if source_packet_id not in known_packets:
            raise ContractError("source packet is not present in temporal-state history")
        return ValidatedPathContext(
            path_id="", anchor_id=anchor_id, profile_id=anchor.profile_id,
            sequence_id=anchor.sequence_id, temporal_state_id=temporal_state_id,
            source_packet_id=source_packet_id,
        )

    def register_path(self, *, path_id: str, anchor_id: str,
                      temporal_state_id: str, source_packet_id: str,
                      original_intent: str, candidate: str):
        if not isinstance(path_id, str) or not path_id.strip():
            raise ContractError("path_id must be a non-empty string")
        if not isinstance(original_intent, str) or not original_intent.strip():
            raise ContractError("original_intent must be a non-empty string")
        if not isinstance(candidate, str) or not candidate.strip():
            raise ContractError("candidate must be a non-empty string")
        self._resolve_context(anchor_id=anchor_id, temporal_state_id=temporal_state_id,
                              source_packet_id=source_packet_id)
        try:
            return self.feedback_engine.register_path(
                path_id=path_id, anchor_id=anchor_id,
                original_intent=original_intent, candidate=candidate,
            )
        except (ValueError, KeyError) as exc:
            raise ContractError(f"PICF-DAL path registration rejected: {exc}") from exc

    def apply_feedback(self, *, path_id: str, anchor_id: str,
                       temporal_state_id: str, source_packet_id: str,
                       score: float, rationale: str = "", source: str = "user"):
        if source not in FEEDBACK_SOURCES:
            raise ContractError(f"source must be one of {FEEDBACK_SOURCES}")
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not -1.0 <= score <= 1.0:
            raise ContractError("score must be a number between -1 and 1")
        if not isinstance(rationale, str):
            raise ContractError("rationale must be a string")
        self._resolve_context(anchor_id=anchor_id, temporal_state_id=temporal_state_id,
                              source_packet_id=source_packet_id)
        path = self.feedback_engine.get_path(path_id)
        if path is None:
            raise ContractError(f"unknown PICF-DAL path: {path_id}")
        if path.anchor_id != anchor_id:
            raise ContractError("PICF-DAL path anchor mismatch")
        try:
            return self.feedback_engine.apply_feedback(
                path_id=path_id, score=score, rationale=rationale,
                source=source, expected_anchor_id=anchor_id,
            )
        except (ValueError, KeyError) as exc:
            raise ContractError(f"PICF-DAL feedback rejected: {exc}") from exc
