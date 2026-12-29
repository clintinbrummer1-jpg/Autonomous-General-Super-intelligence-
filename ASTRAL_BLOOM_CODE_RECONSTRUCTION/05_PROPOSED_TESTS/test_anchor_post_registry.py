"""Tests for the isolated Anchor Post registry proposal."""
import os
import tempfile
import unittest

from nnad_contracts import BUILD_464, ContractError
from anchor_post_registry import AnchorPostRegistry


class AnchorPostRegistryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = os.path.join(self.temp_dir.name, "anchors.sqlite3")
        self.registry = AnchorPostRegistry(self.database)
        self.root = self.registry.create_anchor(
            anchor_id="anchor-root", profile_id=BUILD_464.profile_id,
            sequence_id="sequence-1", temporal_state_id="state-1",
            packet_id="packet-1", anchor_kind="intent", label="Initial intent",
            source_component="test", source_record_id="source-1",
            source_timestamp="2026-12-29T11:00:00Z",
            created_at="2026-12-29T11:00:00Z", owner_id="owner-a",
            event_id="anchor-event-1",
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_and_read_anchor(self):
        self.assertEqual(self.registry.get_anchor("anchor-root"), self.root)
        self.assertEqual(self.root.revision, 1)
        self.assertEqual(self.root.status, "active")

    def test_parent_lineage_is_root_to_leaf(self):
        child = self.registry.create_anchor(
            anchor_id="anchor-child", profile_id=BUILD_464.profile_id,
            sequence_id="sequence-1", temporal_state_id="state-2",
            packet_id="packet-2", parent_anchor_id="anchor-root",
            anchor_kind="observation", label="Derived observation",
            source_component="test", source_record_id="source-2",
            source_timestamp="2026-12-29T11:01:00Z",
            created_at="2026-12-29T11:01:00Z", owner_id="owner-a",
            event_id="anchor-event-2",
        )
        self.assertEqual([x.anchor_id for x in self.registry.lineage(child.anchor_id)],
                         ["anchor-root", "anchor-child"])

    def test_parent_profile_sequence_and_owner_must_match(self):
        with self.assertRaises(ContractError):
            self.registry.create_anchor(
                anchor_id="bad-child", profile_id=BUILD_464.profile_id,
                sequence_id="different-sequence", temporal_state_id="state-2",
                packet_id="packet-2", parent_anchor_id="anchor-root",
                anchor_kind="observation", label="Bad child",
                source_component="test", source_record_id="source-2",
                source_timestamp="now", created_at="now", owner_id="owner-a",
                event_id="event-bad",
            )

    def test_missing_or_self_parent_rejected(self):
        for parent in ("missing", "self-anchor"):
            with self.subTest(parent=parent):
                with self.assertRaises(ContractError):
                    self.registry.create_anchor(
                        anchor_id="self-anchor", profile_id=BUILD_464.profile_id,
                        sequence_id="sequence-1", temporal_state_id="state-2",
                        packet_id="packet-2", parent_anchor_id=parent,
                        anchor_kind="test", label="Invalid parent",
                        source_component="test", source_record_id="source-2",
                        source_timestamp="now", created_at="now", owner_id="owner-a",
                        event_id="event-invalid-" + parent,
                    )

    def test_revision_updates_record_and_appends_snapshot(self):
        revised = self.registry.revise_anchor(
            anchor_id="anchor-root", expected_revision=1, owner_id="owner-a",
            event_id="anchor-event-3", occurred_at="2026-12-29T11:02:00Z",
            packet_id="packet-3", label="Updated intent",
        )
        self.assertEqual(revised.revision, 2)
        self.assertEqual(revised.packet_id, "packet-3")
        events = self.registry.list_events("anchor-root")
        self.assertEqual([event.revision for event in events], [1, 2])
        self.assertEqual(events[1].payload["label"], "Updated intent")

    def test_stale_revision_and_wrong_owner_rejected(self):
        with self.assertRaises(ContractError):
            self.registry.revise_anchor(
                anchor_id="anchor-root", expected_revision=2, owner_id="owner-a",
                event_id="event-stale", occurred_at="later", label="stale",
            )
        with self.assertRaises(ContractError):
            self.registry.revise_anchor(
                anchor_id="anchor-root", expected_revision=1, owner_id="owner-b",
                event_id="event-owner", occurred_at="later", label="unauthorized",
            )

    def test_status_lifecycle_and_archived_immutability(self):
        superseded = self.registry.revise_anchor(
            anchor_id="anchor-root", expected_revision=1, owner_id="owner-a",
            event_id="event-supersede", occurred_at="later", status="superseded",
        )
        archived = self.registry.revise_anchor(
            anchor_id="anchor-root", expected_revision=2, owner_id="owner-a",
            event_id="event-archive", occurred_at="later", status="archived",
        )
        self.assertEqual(superseded.status, "superseded")
        self.assertEqual(archived.status, "archived")
        with self.assertRaises(ContractError):
            self.registry.revise_anchor(
                anchor_id="anchor-root", expected_revision=3, owner_id="owner-a",
                event_id="event-after-archive", occurred_at="later", label="no",
            )

    def test_duplicate_event_id_and_invalid_status_rejected(self):
        with self.assertRaises(ContractError):
            self.registry.revise_anchor(
                anchor_id="anchor-root", expected_revision=1, owner_id="owner-a",
                event_id="anchor-event-1", occurred_at="later", label="duplicate",
            )
        with self.assertRaises(ContractError):
            self.registry.revise_anchor(
                anchor_id="anchor-root", expected_revision=1, owner_id="owner-a",
                event_id="event-invalid-status", occurred_at="later", status="deleted",
            )

    def test_registry_survives_reopen(self):
        reopened = AnchorPostRegistry(self.database)
        self.assertEqual(reopened.get_anchor("anchor-root"), self.root)
        self.assertEqual(len(reopened.list_events("anchor-root")), 1)

    def test_unknown_profile_and_empty_update_rejected(self):
        with self.assertRaises(ContractError):
            self.registry.create_anchor(
                anchor_id="unknown-profile", profile_id="no-profile",
                sequence_id="sequence-1", temporal_state_id="state-1",
                packet_id="packet-1", anchor_kind="intent", label="bad",
                source_component="test", source_record_id="source-x",
                source_timestamp="now", created_at="now", owner_id="owner-a",
                event_id="event-unknown",
            )
        with self.assertRaises(ContractError):
            self.registry.revise_anchor(
                anchor_id="anchor-root", expected_revision=1, owner_id="owner-a",
                event_id="event-empty", occurred_at="later",
            )


if __name__ == "__main__":
    unittest.main()
