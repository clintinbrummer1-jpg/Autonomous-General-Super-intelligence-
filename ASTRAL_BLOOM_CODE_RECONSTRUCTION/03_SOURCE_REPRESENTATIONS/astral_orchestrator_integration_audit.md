# Source representation: Astral Bloom orchestrator integration audit

- **Original path:** `Gemi/core/orchestrator.py`
- **Source branch:** `main`
- **Source blob SHA:** `233b5d3f3fa35b432fe7eba053bc384b6f4ce861`

## Declared architecture
The orchestrator constructs a UnifiedMatrix, SubstrateFoundation, TemporalReconstructionEngine and SpatialProcessManager. It defines Stem/Base/Conscious ranges across 464 IDs, a sequence-key vault and an observer-context deque. `generate_path_key` generates a key by applying five AdaptiveState hash layers. `process_subdermal_momentum` loops over the vault, calculates a target and routes the key through the matrix/manager.

## Observed integration gaps
- No method in this class inserts a generated key into `sequence_key_vault`; the visible key-generation method only returns a digest.
- The loop has no sleep or removal/acknowledgement after processing, so populated entries can be repeatedly processed in a tight loop.
- `calculate_consequential_target` uses Python's built-in `hash()`, which is process-randomized by default and maps to 0–463, while the expanded matrix is built with 1-based IDs. Target 0 will not resolve; mappings are not stable across process launches.
- The orchestrator's temporal engine is a private instance. The inspected ChloeBridge and SovereignBridge each construct separate temporal engines, so their context is not automatically visible to this orchestrator.
- `picfdal_injection` performs a literal text replacement, appends the result to an in-memory deque and calls `force_conscious_refresh`, which is a no-op.
- No import or call to the executable `FeedbackEngine` is present in this file.
- `observe_internal_state` and `force_conscious_refresh` are placeholders.
- The module's main block constructs the engine but leaves `run_observer_loop` commented out.

## Assessment
The file is an orchestration prototype with several connected objects and a routing outline, but the visible code does not establish a continuously functioning end-to-end cognitive loop or PICF-DAL integration.
