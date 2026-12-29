import tempfile
import unittest
from pathlib import Path

from evidence_review_ledger import (
    EvidenceReference,
    EvidenceReviewLedger,
    IdempotencyConflict,
)


class EvidenceReviewLedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.db = Path(self.temp_dir.name) / "reviews.sqlite"
        self.ledger = EvidenceReviewLedger(self.db)
        self.evidence = (
            EvidenceReference(
                source_id="doc-17",
                source_kind="repository_file",
                locator="docs/intent.md#L10-L14",
                relevance="Defines the requested behaviour.",
            ),
        )

    def submit(self, **overrides):
        args = {
            "review_id": "review-1",
            "idempotency_key": "idem-1",
            "candidate_id": "candidate-1",
            "original_intent": "Preserve the user's stated objective.",
            "verdict": "supported",
            "rationale": "The cited source directly supports the candidate.",
            "assessor_id": "reviewer-1",
            "assessor_kind": "human",
            "evidence": self.evidence,
        }
        args.update(overrides)
        return self.ledger.submit(**args)

    def test_submit_and_read_back(self):
        review = self.submit()
        loaded = self.ledger.get_by_idempotency_key("idem-1")
        self.assertEqual(review, loaded)
        self.assertEqual(loaded.evidence[0].source_id, "doc-17")

    def test_exact_retry_is_idempotent(self):
        first = self.submit()
        second = self.submit()
        self.assertEqual(first, second)
        self.assertEqual(len(self.ledger.list_reviews()), 1)

    def test_reused_key_with_different_payload_is_rejected(self):
        self.submit()
        with self.assertRaises(IdempotencyConflict):
            self.submit(rationale="Different assessment.")

    def test_supported_verdict_requires_evidence(self):
        with self.assertRaises(ValueError):
            self.submit(evidence=())

    def test_insufficient_evidence_can_have_no_references(self):
        review = self.submit(verdict="insufficient_evidence", evidence=())
        self.assertEqual(review.evidence, ())

    def test_invalid_verdict_and_assessor_kind_are_rejected(self):
        with self.assertRaises(ValueError):
            self.submit(verdict="probably_true")
        with self.assertRaises(ValueError):
            self.submit(assessor_kind="unknown")

    def test_invalid_evidence_shape_is_rejected(self):
        with self.assertRaises(ValueError):
            self.submit(evidence=("not-a-reference",))

    def test_candidate_filter_and_reopen(self):
        self.submit()
        self.submit(
            review_id="review-2",
            idempotency_key="idem-2",
            candidate_id="candidate-2",
            verdict="unsupported",
            evidence=(),
        )
        reopened = EvidenceReviewLedger(self.db)
        self.assertEqual(len(reopened.list_reviews("candidate-1")), 1)
        self.assertEqual(len(reopened.list_reviews("candidate-2")), 1)
        self.assertEqual(len(reopened.list_reviews()), 2)

    def test_review_records_are_not_updated_by_submission_api(self):
        original = self.submit()
        with self.assertRaises(IdempotencyConflict):
            self.submit(rationale="Attempted replacement.")
        self.assertEqual(self.ledger.get_by_idempotency_key("idem-1"), original)


if __name__ == "__main__":
    unittest.main()
