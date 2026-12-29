"""Proposed, isolated NNAD contract primitives.

This module is a reconstruction-branch proposal. It does not replace or modify
the existing Gemi runtime. Historical architecture profiles remain distinct;
profile-local segment lookup is not a cross-profile identity mapping.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from hashlib import sha256
import json
from typing import Any, Mapping, Optional


class ContractError(ValueError):
    """Raised when a contract value is malformed or inconsistent."""


def _require_nonempty_string(value: Any, field_name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ContractError(f"{field_name} must be a non-empty string")


def _require_positive_integer(value: Any, field_name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ContractError(f"{field_name} must be a positive integer")


def _canonical_json(value: Any) -> str:
    try:
        return json.dumps(
            value, sort_keys=True, separators=(",", ":"),
            ensure_ascii=False, allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise ContractError(f"value is not canonical JSON data: {exc}") from exc


@dataclass(frozen=True)
class ArchitectureProfile:
    profile_id: str
    schema_version: int
    declared_space_count: int
    external_id_base: int
    stem_count: int
    base_count: int
    conscious_count: int
    auxiliary_count: int = 0

    def __post_init__(self) -> None:
        _require_nonempty_string(self.profile_id, "profile_id")
        _require_positive_integer(self.schema_version, "schema_version")
        if isinstance(self.external_id_base, bool) or self.external_id_base not in (0, 1):
            raise ContractError("external_id_base must be 0 or 1")
        counts = (
            self.declared_space_count, self.stem_count, self.base_count,
            self.conscious_count, self.auxiliary_count,
        )
        if any(isinstance(value, bool) or not isinstance(value, int) for value in counts):
            raise ContractError("space counts must be integers")
        if self.declared_space_count < 1 or any(value < 0 for value in counts[1:]):
            raise ContractError("declared count must be positive; segment counts cannot be negative")
        if sum(counts[1:]) != self.declared_space_count:
            raise ContractError("declared_space_count must equal segment counts")

    @property
    def first_id(self) -> int:
        return self.external_id_base

    @property
    def last_id(self) -> int:
        return self.external_id_base + self.declared_space_count - 1

    def validate_space_id(self, space_id: int) -> int:
        if isinstance(space_id, bool) or not isinstance(space_id, int):
            raise ContractError("space_id must be an integer")
        if not self.first_id <= space_id <= self.last_id:
            raise ContractError(
                f"space_id {space_id} outside {self.profile_id} "
                f"range [{self.first_id}, {self.last_id}]"
            )
        return space_id

    def segment_for_id(self, space_id: int) -> str:
        """Return this profile's declared segment; makes no cross-profile claim."""
        self.validate_space_id(space_id)
        offset = space_id - self.external_id_base
        boundaries = (
            ("stem", self.stem_count),
            ("base", self.base_count),
            ("conscious", self.conscious_count),
            ("auxiliary", self.auxiliary_count),
        )
        for segment_name, count in boundaries:
            if offset < count:
                return segment_name
            offset -= count
        raise ContractError("space ID did not resolve to a declared segment")


# Historical declarations are intentionally represented as separate profiles.
BUILD_464 = ArchitectureProfile(
    "build-464-112-208-144-v1", 1, 464, 1, 112, 208, 144
)
KERNEL_464 = ArchitectureProfile(
    "kernel-464-208-208-48-v1", 1, 464, 1, 208, 208, 0, 48
)
ENGINE_416 = ArchitectureProfile(
    "engine-416-120-160-136-v1", 1, 416, 0, 120, 160, 136
)
PROFILES = {
    profile.profile_id: profile
    for profile in (BUILD_464, KERNEL_464, ENGINE_416)
}


@dataclass(frozen=True)
class Provenance:
    source_component: str
    source_record_id: str
    source_timestamp: str
    transformation_id: Optional[str] = None

    def __post_init__(self) -> None:
        for name in ("source_component", "source_record_id", "source_timestamp"):
            _require_nonempty_string(getattr(self, name), name)
        if self.transformation_id is not None:
            _require_nonempty_string(self.transformation_id, "transformation_id")


@dataclass(frozen=True)
class LayerPayload:
    value: Any
    provenance: Provenance
    revision: int = 1

    def __post_init__(self) -> None:
        _require_positive_integer(self.revision, "layer revision")
        if not isinstance(self.provenance, Provenance):
            raise ContractError("provenance must be a Provenance instance")
        _canonical_json(self.value)


LAYER_NAMES = (
    "data_value_transfer",
    "progressional_state",
    "formulation_path",
    "contextual_rebuild",
    "response",
)


@dataclass(frozen=True)
class SequentialPacket:
    packet_id: str
    sequence_id: str
    profile_id: str
    target_space_id: int
    data_value_transfer: LayerPayload
    progressional_state: LayerPayload
    formulation_path: LayerPayload
    contextual_rebuild: LayerPayload
    response: LayerPayload
    created_at: str
    schema_version: int = 1
    parent_packet_id: Optional[str] = None
    integrity_digest: str = field(default="", compare=True)

    def __post_init__(self) -> None:
        for name in ("packet_id", "sequence_id", "profile_id", "created_at"):
            _require_nonempty_string(getattr(self, name), name)
        _require_positive_integer(self.schema_version, "schema_version")
        if self.schema_version != 1:
            raise ContractError("unsupported packet schema_version")
        if self.parent_packet_id is not None:
            _require_nonempty_string(self.parent_packet_id, "parent_packet_id")
        if not isinstance(self.integrity_digest, str):
            raise ContractError("integrity_digest must be a string")
        profile = PROFILES.get(self.profile_id)
        if profile is None:
            raise ContractError(f"unknown architecture profile: {self.profile_id}")
        profile.validate_space_id(self.target_space_id)
        for name in LAYER_NAMES:
            if not isinstance(getattr(self, name), LayerPayload):
                raise ContractError(f"{name} must be a LayerPayload")
        expected = self.calculate_digest()
        if self.integrity_digest and self.integrity_digest != expected:
            raise ContractError("integrity digest mismatch")
        if not self.integrity_digest:
            object.__setattr__(self, "integrity_digest", expected)

    def payload_dict(self) -> Mapping[str, Any]:
        result = {
            "schema_version": self.schema_version,
            "packet_id": self.packet_id,
            "sequence_id": self.sequence_id,
            "profile_id": self.profile_id,
            "target_space_id": self.target_space_id,
            "created_at": self.created_at,
            "parent_packet_id": self.parent_packet_id,
        }
        for name in LAYER_NAMES:
            layer = getattr(self, name)
            result[name] = {
                "value": layer.value,
                "revision": layer.revision,
                "provenance": {
                    "source_component": layer.provenance.source_component,
                    "source_record_id": layer.provenance.source_record_id,
                    "source_timestamp": layer.provenance.source_timestamp,
                    "transformation_id": layer.provenance.transformation_id,
                },
            }
        return result

    def calculate_digest(self) -> str:
        encoded = _canonical_json(self.payload_dict()).encode("utf-8")
        return sha256(encoded).hexdigest()

    def verify_integrity(self) -> bool:
        return self.integrity_digest == self.calculate_digest()

    def to_dict(self) -> Mapping[str, Any]:
        result = dict(self.payload_dict())
        result["integrity_digest"] = self.integrity_digest
        return result


def make_packet(
    *, packet_id: str, sequence_id: str, profile_id: str,
    target_space_id: int, layers: Mapping[str, LayerPayload],
    created_at: str, parent_packet_id: Optional[str] = None,
) -> SequentialPacket:
    if not isinstance(layers, Mapping):
        raise ContractError("layers must be a mapping")
    missing = set(LAYER_NAMES) - set(layers)
    extra = set(layers) - set(LAYER_NAMES)
    if missing or extra:
        raise ContractError(
            f"layer names mismatch; missing={sorted(missing)}, extra={sorted(extra)}"
        )
    return SequentialPacket(
        packet_id=packet_id,
        sequence_id=sequence_id,
        profile_id=profile_id,
        target_space_id=target_space_id,
        created_at=created_at,
        parent_packet_id=parent_packet_id,
        **{name: layers[name] for name in LAYER_NAMES},
    )
