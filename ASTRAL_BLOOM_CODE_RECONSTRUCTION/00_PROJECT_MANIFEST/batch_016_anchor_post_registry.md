# Batch 016 — Anchor Post registry

**Type:** isolated proposed implementation in the reconstruction workspace.  
**Scope:** anchor identity, provenance, parent lineage, revision history and lifecycle.  
**Runtime impact:** none; the existing Gemi/Chloe runtime is unchanged.

## Files added

- `04_PROPOSED_IMPLEMENTATION/anchor_post_registry.py`
- `05_PROPOSED_TESTS/test_anchor_post_registry.py`

## Contract

An Anchor Post has:
- a stable anchor ID;
- an architecture profile ID and sequence ID;
- references to a temporal-state ID and packet ID;
- an optional immutable parent-anchor reference;
- an anchor kind and human-readable label;
- source component, source record ID and source timestamp;
- owner, revision, lifecycle status and creation/update timestamps.

The registry persists current records and append-only event snapshots in SQLite. Creation and revision each write an event and update the current projection in one transaction. Revisions use optimistic concurrency checks and reject stale revisions and owner mismatches.

Parent anchors must exist and share the child's profile, sequence and owner. Archived anchors cannot be selected as parents. Parent links cannot be changed after creation; lineage is returned root-to-leaf.

Statuses are `active`, `superseded` and `archived`. Archived anchors are immutable. Superseded anchors cannot be reactivated.

## Test coverage

The test module covers creation/readback, parent lineage, parent identity constraints, missing/self parents, revision snapshots, stale revisions, owner mismatch, lifecycle rules, duplicate event IDs, invalid statuses and database reopening.

## Integration boundary

The registry stores packet and temporal-state IDs as references only. It does not verify that the referenced objects exist because those stores are separate and no cross-store transaction/adapter has been designed. It does not yet connect Anchor Posts to PICF-DAL or the existing Chloe runtime.

The registry is an isolated SQLite prototype, not an authorization service or tamper-proof ledger. Owner IDs are application-level consistency fields, not authentication credentials. Timestamps are stored as supplied non-empty strings; strict timezone validation is not implemented.

## Verification

The full proposed test suite is run by the existing GitHub Actions workflow, which discovers all `test_*.py` modules. Record the actual run outcome in this report after the workflow completes; do not treat committed tests as passing evidence.
