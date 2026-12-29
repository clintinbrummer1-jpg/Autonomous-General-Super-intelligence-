"""Typed schema for file-by-file Astral Bloom reconstruction records.

This module defines the metadata contract. It does not claim that any source
file has been translated or validated merely because a record exists.
"""
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Mapping, Optional, Sequence


class RepresentationType(str, Enum):
    FAITHFUL_TRANSLATION = "faithful_translation"
    BEHAVIOURAL_MODEL = "behavioural_model"
    CONCEPTUAL_SPECIFICATION = "conceptual_specification"
    HISTORICAL_RECORD = "historical_record"
    ASSET_METADATA = "asset_metadata"
    SECURITY_REDACTED = "security_redacted"


class EvidenceStatus(str, Enum):
    VERIFIED_FROM_SOURCE = "verified_from_source"
    PARTIALLY_VERIFIED = "partially_verified"
    SPECIFICATION_ONLY = "specification_only"
    HISTORICAL_ONLY = "historical_only"
    OPAQUE_ASSET = "opaque_asset"
    REDACTED_FOR_SECURITY = "redacted_for_security"
    NEEDS_REVIEW = "needs_review"


@dataclass(frozen=True)
class SourceIdentity:
    repository: str
    path: str
    revision: str
    blob_sha: Optional[str] = None
    byte_size: Optional[int] = None


@dataclass
class ReconstructionRecord:
    source: SourceIdentity
    output_path: str
    representation_type: RepresentationType
    evidence_status: EvidenceStatus
    purpose: str
    understood_structure: Sequence[str] = field(default_factory=tuple)
    behaviour_or_semantics: Sequence[str] = field(default_factory=tuple)
    dependencies: Sequence[str] = field(default_factory=tuple)
    relationships: Sequence[str] = field(default_factory=tuple)
    evidence: Sequence[str] = field(default_factory=tuple)
    assumptions: Sequence[str] = field(default_factory=tuple)
    unresolved_questions: Sequence[str] = field(default_factory=tuple)
    executable: bool = False
    notes: Mapping[str, Any] = field(default_factory=dict)

    def validate(self) -> None:
        if not self.source.repository or not self.source.path:
            raise ValueError("Source repository and path are required.")
        if not self.source.revision:
            raise ValueError("A source revision is required for traceability.")
        if not self.purpose.strip():
            raise ValueError("A concise purpose statement is required.")
        if self.executable and self.representation_type not in {
            RepresentationType.FAITHFUL_TRANSLATION,
            RepresentationType.BEHAVIOURAL_MODEL,
        }:
            raise ValueError(
                "Only a faithful translation or explicitly scoped behavioural "
                "model may be marked executable."
            )
        if self.evidence_status in {
            EvidenceStatus.SPECIFICATION_ONLY,
            EvidenceStatus.HISTORICAL_ONLY,
            EvidenceStatus.OPAQUE_ASSET,
            EvidenceStatus.REDACTED_FOR_SECURITY,
        } and self.executable:
            raise ValueError("Non-implementation evidence cannot be marked executable.")


def record_to_dict(record: ReconstructionRecord) -> dict:
    """Return a JSON-serializable representation of a reconstruction record."""
    record.validate()
    return {
        "source": {
            "repository": record.source.repository,
            "path": record.source.path,
            "revision": record.source.revision,
            "blob_sha": record.source.blob_sha,
            "byte_size": record.source.byte_size,
        },
        "output_path": record.output_path,
        "representation_type": record.representation_type.value,
        "evidence_status": record.evidence_status.value,
        "purpose": record.purpose,
        "understood_structure": list(record.understood_structure),
        "behaviour_or_semantics": list(record.behaviour_or_semantics),
        "dependencies": list(record.dependencies),
        "relationships": list(record.relationships),
        "evidence": list(record.evidence),
        "assumptions": list(record.assumptions),
        "unresolved_questions": list(record.unresolved_questions),
        "executable": record.executable,
        "notes": dict(record.notes),
    }
