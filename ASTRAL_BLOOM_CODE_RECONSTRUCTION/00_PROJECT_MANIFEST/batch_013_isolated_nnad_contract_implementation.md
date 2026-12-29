# Batch 013 — first isolated NNAD contract implementation

**Type:** proposed implementation in the reconstruction workspace; not integrated into the existing Gemi runtime.  
**Scope:** architecture-profile validation, typed five-layer packet and integrity digest.

## Files added

- `04_PROPOSED_IMPLEMENTATION/nnad_contracts.py`
- `05_PROPOSED_TESTS/test_nnad_contracts.py`
- `.github/workflows/nnad-contract-tests.yml`

## Implemented proposal

### Architecture profiles

Three source-derived profiles are represented separately:
- `build-464-112-208-144-v1`: 1-based IDs 1–464.
- `kernel-464-208-208-48-v1`: 1-based IDs 1–464.
- `engine-416-120-160-136-v1`: 0-based IDs 0–415.

The registry does not convert between profiles. It validates profile membership and rejects bool values as IDs even though Python treats bool as a subclass of int.

### Five-layer packet

The proposed immutable SequentialPacket retains five independently typed LayerPayload values:
1. data_value_transfer
2. progressional_state
3. formulation_path
4. contextual_rebuild
5. response

Each layer has provenance and a revision. Packet fields are canonically serialized as JSON (sorted keys, compact separators, UTF-8, NaN disallowed), then hashed with SHA-256. The digest is separate from semantic layer values. Packet creation validates profile/target membership and rejects missing or extra layers.

## Tests added

The unittest suite covers:
- Separate 416 and 464 profiles and their ID ranges.
- Rejection of out-of-range and boolean IDs.
- Five-layer packet creation and digest verification.
- Rejection of a target outside the selected profile.
- Rejection of missing/extra layers.
- Rejection of non-JSON layer values.

A minimal GitHub Actions workflow runs this test file on relevant pushes and pull requests, using Python 3.11 and no third-party dependencies.

## Verification status

The files and workflow definition have been committed. The connector did not return a workflow run for the workflow-creation commit, so **automated test execution is not yet confirmed**. Do not treat these tests as passing until a run is visible in GitHub Actions.

## Limits

This is a first isolated contract slice. It does not modify the existing NNAD or Chloe runtime, select a canonical profile, provide cross-profile mapping, implement temporal storage, Anchor Posts, PICF-DAL integration or cluster dispatch. No model, device action, migration or training process was run.