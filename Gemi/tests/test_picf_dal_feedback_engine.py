"""Run from Gemi: python -m unittest discover -s tests -p 'test_*.py'."""
import tempfile
import unittest
from pathlib import Path

from core.picf_dal.feedback_engine import FeedbackEngine


class FeedbackEngineTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.ledger = str(Path(self.temp_dir.name) / "state" / "feedback.jsonl")
        self.engine = FeedbackEngine(self.ledger, learning_rate=0.2)

    def tearDown(self):
        self.temp_dir.cleanup()

    def register(self, path_id="path-1", weight=0.5):
        return self.engine.register_path(
            path_id, "anchor-original-intent",
            "Explain the architecture accurately",
            "A candidate reasoning path", weight,
        )

    def test_registration_preserves_origin_and_anchor(self):
        record = self.register()
        self.assertEqual(record.anchor_id, "anchor-original-intent")
        self.assertEqual(record.original_intent, "Explain the architecture accurately")
        self.assertEqual(record.weight, 0.5)

    def test_positive_feedback_reinforces(self):
        self.register()
        record = self.engine.apply_feedback("path-1", 1.0, "Matches intent")
        self.assertAlmostEqual(record.weight, 0.7)
        self.assertEqual(record.status, "active")
        self.assertEqual(record.feedback_count, 1)

    def test_negative_feedback_prunes_without_deleting(self):
        self.register(weight=0.1)
        record = self.engine.apply_feedback("path-1", -1.0, "Contradicts intent")
        self.assertAlmostEqual(record.weight, 0.0)
        self.assertEqual(record.status, "pruned")
        self.assertIsNotNone(self.engine.get_path("path-1"))

    def test_positive_feedback_reactivates_pruned_path(self):
        self.register(weight=0.0)
        self.engine.apply_feedback("path-1", 1.0)
        self.assertEqual(self.engine.get_path("path-1").status, "active")

    def test_state_replays_from_ledger(self):
        self.register()
        self.engine.apply_feedback("path-1", 0.5, "Partial confirmation")
        restored = FeedbackEngine(self.ledger, learning_rate=0.2)
        record = restored.get_path("path-1")
        self.assertAlmostEqual(record.weight, 0.6)
        self.assertEqual(record.feedback_count, 1)
        self.assertEqual(record.anchor_id, "anchor-original-intent")

    def test_invalid_score_and_anchor_are_rejected(self):
        self.register()
        with self.assertRaises(ValueError):
            self.engine.apply_feedback("path-1", 1.1)
        with self.assertRaises(ValueError):
            self.engine.apply_feedback("path-1", 1.0, expected_anchor_id="wrong")

    def test_duplicate_path_is_rejected(self):
        self.register()
        with self.assertRaises(ValueError):
            self.register()


if __name__ == "__main__":
    unittest.main()
