"""Tests for the isolated proposed temporal-state store."""
import os
import tempfile
import unittest

from nnad_contracts import BUILD_464, ContractError
from temporal_state_store import TemporalStateStore


class TemporalStateStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = os.path.join(self.temp_dir.name, "temporal.sqlite3")
        self.store = TemporalStateStore(self.database)
        self.state = self.store.create_state(
            state_id="state-1", profile_id=BUILD_464.profile_id,
            sequence_id="sequence-1", initial_packet_id="packet-1",
            owner_id="owner-a", created_at="2026-12-29T10:00:00Z",
            event_id="event-1",
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_and_read_initial_state(self):
        self.assertEqual(self.state.state_revision, 1)
        self.assertEqual(self.state.current_packet_id, "packet-1")
        self.assertEqual(self.state.prior_packet_ids, ())
        self.assertEqual(self.store.get_state("state-1"), self.state)

    def test_transition_appends_history_and_increments_revision(self):
        updated = self.store.transition(
            state_id="state-1", expected_revision=1,
            next_packet_id="packet-2", owner_id="owner-a",
            occurred_at="2026-12-29T10:01:00Z", event_id="event-2",
        )
        self.assertEqual(updated.state_revision, 2)
        self.assertEqual(updated.current_packet_id, "packet-2")
        self.assertEqual(updated.prior_packet_ids, ("packet-1",))
        events = self.store.list_events("state-1")
        self.assertEqual([event.revision for event in events], [1, 2])
        self.assertEqual(events[1].previous_packet_id, "packet-1")

    def test_stale_revision_is_rejected(self):
        self.store.transition(
            state_id="state-1", expected_revision=1,
            next_packet_id="packet-2", owner_id="owner-a",
            occurred_at="2026-12-29T10:01:00Z", event_id="event-2",
        )
        with self.assertRaises(ContractError):
            self.store.transition(
                state_id="state-1", expected_revision=1,
                next_packet_id="packet-3", owner_id="owner-a",
                occurred_at="2026-12-29T10:02:00Z", event_id="event-3",
            )

    def test_wrong_owner_is_rejected(self):
        with self.assertRaises(ContractError):
            self.store.transition(
                state_id="state-1", expected_revision=1,
                next_packet_id="packet-2", owner_id="owner-b",
                occurred_at="2026-12-29T10:01:00Z", event_id="event-2",
            )

    def test_duplicate_state_or_event_identity_is_rejected(self):
        with self.assertRaises(ContractError):
            self.store.create_state(
                state_id="state-1", profile_id=BUILD_464.profile_id,
                sequence_id="sequence-1", initial_packet_id="packet-x",
                owner_id="owner-a", created_at="2026-12-29T10:00:00Z",
                event_id="event-x",
            )
        with self.assertRaises(ContractError):
            self.store.transition(
                state_id="state-1", expected_revision=1,
                next_packet_id="packet-2", owner_id="owner-a",
                occurred_at="2026-12-29T10:01:00Z", event_id="event-1",
            )

    def test_unknown_profile_and_invalid_revision_are_rejected(self):
        with self.assertRaises(ContractError):
            self.store.create_state(
                state_id="state-x", profile_id="unknown",
                sequence_id="sequence-x", initial_packet_id="packet-x",
                owner_id="owner-a", created_at="now", event_id="event-x",
            )
        with self.assertRaises(ContractError):
            self.store.transition(
                state_id="state-1", expected_revision=True,
                next_packet_id="packet-2", owner_id="owner-a",
                occurred_at="later", event_id="event-2",
            )

    def test_state_survives_store_reopen(self):
        reopened = TemporalStateStore(self.database)
        self.assertEqual(reopened.get_state("state-1"), self.state)
        self.assertEqual(len(reopened.list_events("state-1")), 1)

    def test_expiry_metadata_is_preserved(self):
        state = self.store.create_state(
            state_id="state-2", profile_id=BUILD_464.profile_id,
            sequence_id="sequence-2", initial_packet_id="packet-9",
            owner_id="owner-a", created_at="2026-12-29T10:00:00Z",
            expires_at="2026-12-30T10:00:00Z", event_id="event-9",
        )
        self.assertEqual(state.expires_at, "2026-12-30T10:00:00Z")


if __name__ == "__main__":
    unittest.main()
