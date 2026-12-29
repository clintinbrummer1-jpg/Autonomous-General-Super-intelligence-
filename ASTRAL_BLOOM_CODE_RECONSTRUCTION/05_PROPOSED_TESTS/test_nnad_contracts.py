"""Unit tests for the proposed isolated NNAD contract primitives."""
import unittest

from nnad_contracts import (
    BUILD_464, ENGINE_416, KERNEL_464, ContractError,
    LayerPayload, Provenance, LAYER_NAMES, make_packet,
)


def example_layers():
    provenance = Provenance("unit-test", "record-1", "2026-12-29T00:00:00Z")
    return {
        name: LayerPayload({"layer": name, "value": 2}, provenance)
        for name in LAYER_NAMES
    }


class ArchitectureProfileTests(unittest.TestCase):
    def test_historical_profiles_remain_distinct(self):
        self.assertEqual((BUILD_464.first_id, BUILD_464.last_id), (1, 464))
        self.assertEqual((KERNEL_464.first_id, KERNEL_464.last_id), (1, 464))
        self.assertEqual((ENGINE_416.first_id, ENGINE_416.last_id), (0, 415))
        self.assertNotEqual(BUILD_464.profile_id, KERNEL_464.profile_id)

    def test_rejects_out_of_range_and_bool_ids(self):
        with self.assertRaises(ContractError):
            BUILD_464.validate_space_id(0)
        with self.assertRaises(ContractError):
            ENGINE_416.validate_space_id(416)
        with self.assertRaises(ContractError):
            BUILD_464.validate_space_id(True)


class SequentialPacketTests(unittest.TestCase):
    def test_five_layers_round_trip_and_digest(self):
        packet = make_packet(
            packet_id="packet-1", sequence_id="seq-1",
            profile_id=BUILD_464.profile_id, target_space_id=464,
            layers=example_layers(), created_at="2026-12-29T00:00:00Z",
        )
        self.assertEqual(len([packet.data_value_transfer,
                              packet.progressional_state,
                              packet.formulation_path,
                              packet.contextual_rebuild,
                              packet.response]), 5)
        self.assertTrue(packet.verify_integrity())
        self.assertEqual(packet.to_dict()["integrity_digest"],
                         packet.calculate_digest())

    def test_wrong_profile_target_rejected(self):
        with self.assertRaises(ContractError):
            make_packet(
                packet_id="packet-2", sequence_id="seq-2",
                profile_id=ENGINE_416.profile_id, target_space_id=416,
                layers=example_layers(), created_at="2026-12-29T00:00:00Z",
            )

    def test_missing_or_extra_layer_rejected(self):
        layers = example_layers()
        layers.pop("response")
        with self.assertRaises(ContractError):
            make_packet(
                packet_id="packet-3", sequence_id="seq-3",
                profile_id=BUILD_464.profile_id, target_space_id=1,
                layers=layers, created_at="2026-12-29T00:00:00Z",
            )

    def test_non_json_layer_value_rejected(self):
        layers = example_layers()
        provenance = Provenance("unit-test", "record-2", "2026-12-29T00:00:00Z")
        layers["response"] = LayerPayload({"not-json": object()}, provenance)
        with self.assertRaises(ContractError):
            make_packet(
                packet_id="packet-4", sequence_id="seq-4",
                profile_id=BUILD_464.profile_id, target_space_id=1,
                layers=layers, created_at="2026-12-29T00:00:00Z",
            )


if __name__ == "__main__":
    unittest.main()
