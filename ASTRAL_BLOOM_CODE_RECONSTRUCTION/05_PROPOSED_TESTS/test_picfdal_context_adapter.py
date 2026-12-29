"""Tests for the PICF-DAL context adapter using an engine test double."""
import unittest
from types import SimpleNamespace

from nnad_contracts import ContractError
from picfdal_context_adapter import PICFDALContextAdapter


class FakeEngine:
    def __init__(self):
        self.paths = {}
        self.applied = []

    def register_path(self, path_id, anchor_id, original_intent, candidate):
        if path_id in self.paths:
            raise ValueError("duplicate path")
        record = SimpleNamespace(path_id=path_id, anchor_id=anchor_id,
                                 original_intent=original_intent, candidate=candidate,
                                 weight=0.5, status="active")
        self.paths[path_id] = record
        return record

    def get_path(self, path_id):
        return self.paths.get(path_id)

    def apply_feedback(self, path_id, score, rationale="", source="user",
                       expected_anchor_id=None):
        record = self.paths[path_id]
        if expected_anchor_id != record.anchor_id:
            raise ValueError("anchor mismatch")
        self.applied.append((path_id, score, source))
        record.weight = max(0.0, min(1.0, record.weight + 0.2 * score))
        return record


class PICFDALContextAdapterTests(unittest.TestCase):
    def setUp(self):
        self.engine = FakeEngine()
        self.anchor = SimpleNamespace(
            anchor_id="anchor-1", profile_id="profile-1", sequence_id="sequence-1",
            temporal_state_id="state-1", packet_id="packet-1",
            owner_id="owner-a", status="active",
        )
        self.state = SimpleNamespace(
            state_id="state-1", profile_id="profile-1", sequence_id="sequence-1",
            owner_id="owner-a", current_packet_id="packet-2",
            prior_packet_ids=("packet-1",),
        )
        self.adapter = PICFDALContextAdapter(
            feedback_engine=self.engine,
            anchor_registry=SimpleNamespace(get_anchor=lambda key:
                self.anchor if key == "anchor-1" else None),
            temporal_store=SimpleNamespace(get_state=lambda key:
                self.state if key == "state-1" else None),
        )
        self.adapter.register_path(
            path_id="path-1", anchor_id="anchor-1", temporal_state_id="state-1",
            source_packet_id="packet-1", original_intent="Find the cause",
            candidate="Cause is supported by evidence",
        )

    def test_registration_validates_and_preserves_original_intent(self):
        path = self.engine.get_path("path-1")
        self.assertEqual(path.original_intent, "Find the cause")
        self.assertEqual(path.anchor_id, "anchor-1")

    def test_feedback_delegates_after_context_validation(self):
        result = self.adapter.apply_feedback(
            path_id="path-1", anchor_id="anchor-1", temporal_state_id="state-1",
            source_packet_id="packet-1", score=0.5,
            rationale="Evidence supports this candidate", source="user",
        )
        self.assertEqual(result.weight, 0.6)
        self.assertEqual(self.engine.applied, [("path-1", 0.5, "user")])

    def test_rejects_missing_anchor_state_and_packet_mismatch(self):
        with self.assertRaises(ContractError):
            self.adapter.register_path(
                path_id="bad", anchor_id="missing", temporal_state_id="state-1",
                source_packet_id="packet-1", original_intent="intent", candidate="candidate",
            )
        with self.assertRaises(ContractError):
            self.adapter.apply_feedback(
                path_id="path-1", anchor_id="anchor-1", temporal_state_id="wrong",
                source_packet_id="packet-1", score=0.2,
            )
        with self.assertRaises(ContractError):
            self.adapter.apply_feedback(
                path_id="path-1", anchor_id="anchor-1", temporal_state_id="state-1",
                source_packet_id="packet-unknown", score=0.2,
            )

    def test_rejects_context_mismatch_and_inactive_anchor(self):
        self.state.owner_id = "different-owner"
        with self.assertRaises(ContractError):
            self.adapter.apply_feedback(
                path_id="path-1", anchor_id="anchor-1", temporal_state_id="state-1",
                source_packet_id="packet-1", score=0.2,
            )
        self.state.owner_id = "owner-a"
        self.anchor.status = "archived"
        with self.assertRaises(ContractError):
            self.adapter.apply_feedback(
                path_id="path-1", anchor_id="anchor-1", temporal_state_id="state-1",
                source_packet_id="packet-1", score=0.2,
            )

    def test_rejects_path_anchor_mismatch_and_unknown_source(self):
        self.engine.paths["other-path"] = SimpleNamespace(path_id="other-path",
                                                           anchor_id="other-anchor")
        with self.assertRaises(ContractError):
            self.adapter.apply_feedback(
                path_id="other-path", anchor_id="anchor-1", temporal_state_id="state-1",
                source_packet_id="packet-1", score=0.2,
            )
        with self.assertRaises(ContractError):
            self.adapter.apply_feedback(
                path_id="path-1", anchor_id="anchor-1", temporal_state_id="state-1",
                source_packet_id="packet-1", score=0.2, source="unknown-source",
            )

    def test_invalid_feedback_score_is_rejected_by_engine(self):
        with self.assertRaises(ContractError):
            self.adapter.apply_feedback(
                path_id="path-1", anchor_id="anchor-1", temporal_state_id="state-1",
                source_packet_id="packet-1", score=2.0,
            )


if __name__ == "__main__":
    unittest.main()
