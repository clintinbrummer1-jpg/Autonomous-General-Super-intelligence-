# Batch 015 — proposed temporal-state event store

**Type:** isolated proposed implementation in the reconstruction workspace.  
**Scope:** durable temporal state, append-auditable transitions, optimistic revision checks and restart recovery.  
**Runtime impact:** none; existing Gemi/Chloe runtime files are unchanged.

## Files added

- `04_PROPOSED_IMPLEMENTATION/temporal_state_store.py`
- `05_PROPOSED_TESTS/test_temporal_state_store.py`

## Behaviour implemented

- `TemporalStateStore` persists state in SQLite using the Python standard library.
- A state has a stable state ID, architecture profile ID, sequence ID, current packet ID, prior packet IDs, revision, timestamps, optional expiry metadata and owner ID.
- Initial creation writes revision 1 to an event table and materializes the current-state row in the same transaction.
- Each transition runs under `BEGIN IMMEDIATE`, checks the expected revision and owner ID, appends a transition event, then updates the current-state projection in the same transaction.
- A stale revision, mismatched owner, duplicate event ID, duplicate state ID or unknown profile is rejected.
- Event history can be read in revision order; state can be reopened from the same database after constructing a new store instance.

## Tests added

The new unittest file covers initial creation/read, transition history, revision conflict, owner mismatch, duplicate identities, invalid profile/revision, reopening the database and preservation of expiry metadata. The GitHub Actions workflow was updated to discover all `test_*.py` files in the proposed test directory rather than only the original NNAD contract test file.

## Important limits

- This is a local SQLite prototype, not a distributed state service or multi-host consensus mechanism.
- The owner ID is an application-level ownership check, not authentication or authorization by itself.
- The event table is append-only through this API, but the database file is not tamper-proof against a process with direct write access.
- Expiry is stored as metadata; automatic expiry enforcement and retention/compaction are not implemented.
- Packet IDs are recorded as references but are not yet checked against a packet repository.
- Event timestamps are non-empty strings; timezone and monotonic-clock validation are not yet enforced.
- No Anchor Post, PICF-DAL, Chloe or NNAD runtime integration is claimed.

## Verification status

The code and tests are committed, but no passing test result is claimed until the expanded workflow is observed completing successfully. The workflow change should cause both test modules to be discovered on the reconstruction branch.

## Next boundary

Before adding Anchor Posts, the temporal event store needs an executable local test run and a visible CI result. Then a separate anchor registry can reference packet and temporal lineage without conflating anchors with temporal state.
