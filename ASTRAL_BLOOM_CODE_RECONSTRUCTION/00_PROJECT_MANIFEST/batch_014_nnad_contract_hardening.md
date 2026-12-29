# Batch 014 — NNAD contract hardening and profile-local segmentation

**Type:** proposed implementation hardening in the isolated reconstruction workspace.  
**Scope:** stricter runtime type validation, profile-local segment lookup, and expanded unit-test coverage.  
**Runtime impact:** none; the existing Gemi/Chloe runtime is not modified.

## Changes

Updated:
- `04_PROPOSED_IMPLEMENTATION/nnad_contracts.py`
- `05_PROPOSED_TESTS/test_nnad_contracts.py`

### Validation hardening

- Added explicit non-empty string validation for identifiers and provenance text.
- Added positive-integer validation that rejects booleans for schema versions and layer revisions.
- Validated architecture profile count fields as integers and checked the declared total against segment counts.
- Validated optional transformation and parent-packet identifiers when present.
- Validated that packet integrity digests are strings.
- Validated that the layer collection is a mapping before inspecting its keys.
- Removed unused imports from the implementation.

### Profile-local segment lookup

Added `ArchitectureProfile.segment_for_id`, returning the declared segment for an ID within that profile.

The lookup uses each profile's own segment declarations:
- Build 464: Stem 112, Base 208, Conscious 144.
- Kernel 464: Stem 208, Base 208, Auxiliary 48.
- Engine 416: Stem 120, Base 160, Conscious 136.

This is deliberately **not** a cross-profile mapping. Similar numeric IDs across profiles are not asserted to represent the same semantic space.

## Expanded tests

Added coverage for:
- segment boundaries in all three profiles;
- invalid profile identifier and schema-version types;
- non-string provenance fields and blank optional transformation IDs;
- boolean revisions and invalid provenance objects;
- supplied/tampered digest rejection;
- digest changes when packet payload changes.

The earlier tests for ID bounds, distinct profiles, five separate layers, missing layers and JSON compatibility remain.

## Verification status

The two updated files were committed separately to the reconstruction branch. A lookup for GitHub Actions runs associated with the test-file push commit returned an empty run list. Therefore **automated execution remains unconfirmed**. The presence of test code and a workflow definition is not evidence that tests passed.

## Boundaries and next work

- No source runtime files were changed.
- No cross-profile conversion or canonical architecture count was selected.
- No temporal persistence, Anchor Post registry, PICF-DAL adapter or cluster execution was added.
- The next useful step is to establish a locally reproducible test run and obtain a visible CI result. Only then should the next isolated state-management primitive be added.
