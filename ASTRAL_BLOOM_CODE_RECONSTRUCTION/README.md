# Astral Bloom — Code Reconstruction

This directory is a parallel, traceable, code-native representation of the source repository.

## Ground rules

- The original project files are not modified by this reconstruction.
- Every representation records its exact source path and, where available, source blob SHA.
- A representation is an interpretation, not a replacement for the source.
- Never claim runtime behaviour that the source does not establish.
- Separate implemented behaviour, experimental behaviour, conceptual specifications, historical records, and opaque assets.
- Preserve contradictions and uncertainty as explicit findings rather than silently resolving them.
- Do not copy credentials, tokens, private keys, or secret values into this workspace. Secret-bearing files receive metadata-only representations.
- Binary assets receive structural/metadata descriptions unless their contents can be safely and meaningfully inspected.

## Representation types

1. `faithful_translation` — behaviour translated from inspectable source code.
2. `behavioural_model` — a model of observable or specified behaviour, with assumptions stated.
3. `conceptual_specification` — a machine-readable representation of an idea or design.
4. `historical_record` — a structured representation of dated project history or discussion.
5. `asset_metadata` — metadata for a binary, external, or otherwise opaque asset.
6. `security_redacted` — metadata-only treatment for a file that may contain secrets.

## Status vocabulary

- `verified_from_source`
- `partially_verified`
- `specification_only`
- `historical_only`
- `opaque_asset`
- `redacted_for_security`
- `needs_review`

## Traceability

Each generated file must identify:
- source repository and source path;
- source revision and blob SHA when available;
- the method used to interpret the source;
- claims supported by source content;
- assumptions, ambiguities, and unresolved questions;
- whether generated code is executable or descriptive only.

The reconstruction must not be presented as a fully validated implementation of Astral Bloom, NNAD, Chloe, Gemi, or quantum hardware integration until the corresponding evidence has been independently checked.


## Reconstruction progress

Source-level reconstruction batches 001–013 and proposed implementation batches 012–017 have been documented in `00_PROJECT_MANIFEST/`.

- 80 additional source-file representations added across eleven batches.
- Architecture, kernels, engines, orchestration, Chloe runtime, hardware bridges, memory persistence, NNAD and PICF-DAL have been examined.
- Source identity is recorded per representation, using the source revision and blob SHA where available.
- Parallel architecture versions and count discrepancies are intentionally preserved.
- The original `main` branch remains unchanged.

Latest verified comparison at this update: reconstruction branch is ahead of `main` by 126 commits, with 103 changed files in the comparison. This count includes the initial reconstruction workspace, batch reports and file representations; it is not a count of completed source files in the original 1,026-entry inventory.

Versioned architecture and runtime relationship map: see `00_PROJECT_MANIFEST/versioned_architecture_and_runtime_map.md`. Batch 008 adds NNAD v2, the five-layer sequential-key protocol, the quantum-to-classical transition specification, anchor-enhanced PICF-DAL methodology and the 12-section training manifest. Batch 009 traces the orchestrator, temporal engine, Chloe/Sovereign bridges, spatial gate and environmental anchor implementation. Batch 010 audits the cognitive kernel, pass-through cluster stages, 416/464 engine variants, build ranges and permissive QuantumGate predicate. Batch 011 confirms all seven kernel-registered cluster classes are pass-through implementations and rechecks the orchestrator's missing vault producer, non-acknowledged loop and inactive entry point. Batch 012 adds proposed canonical interface contracts and an acceptance-test matrix; these are design proposals, not existing runtime features. Batch 013 adds an isolated proposed profile registry, five-layer packet contract, unit tests and a GitHub Actions workflow. Batch 014 hardens field validation, adds profile-local segment lookup without claiming cross-profile equivalence, and expands integrity and invalid-type tests. Batch 015 adds an isolated SQLite temporal-state event store with revision-checked transitions, append-auditable history and restart recovery; its workflow now discovers all proposed test modules. The expanded GitHub Actions run completed successfully with 21 tests passing and no failures (Python 3.11; see Batch 015 for the run reference). This verifies isolated unit behaviour only, not end-to-end runtime integration. Batch 016 adds an isolated Anchor Post registry with provenance, immutable parent lineage, revisioned event snapshots and lifecycle states. GitHub Actions completed successfully with 31 tests passing (Python 3.11). Batch 017 adds a proposed PICF-DAL context adapter that validates Anchor Post and Temporal State references before delegating to the existing scalar feedback engine. Its tests use a test double and validate the adapter boundary only; they do not prove full runtime integration, idempotent retries or language-model training. See `00_PROJECT_MANIFEST/batch_016_anchor_post_registry.md` and `00_PROJECT_MANIFEST/batch_017_picfdal_context_adapter.md`.


Batch 018 adds an append-only evidence review ledger for candidate assessments; the combined GitHub Actions suite completed successfully on Python 3.11 (run 52553111563). Batch 019 adds an isolated progression-trial harness that separates prediction from state-transition execution, records the progression trace and compares predicted and final states. Deterministic/stochastic/unspecified modes are declared rather than inferred. Neither proposal is wired into the source runtime.
