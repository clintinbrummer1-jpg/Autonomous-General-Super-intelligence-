# Source representation: orchestrator_full_loop_recheck.md

- Source path: Gemi/core/orchestrator.py
- Source revision: main
- Source blob SHA: 233b5d3f3fa35b432fe7eba053bc384b6f4ce861
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

The orchestrator constructs UnifiedMatrix, SubstrateFoundation, a TemporalReconstructionEngine and SpatialProcessManager. It defines build ranges 1–112, 113–320 and 321–464, and an initially empty sequence_key_vault. generate_path_key returns a layered digest but does not insert it into the vault. process_subdermal_momentum polls an empty vault with 100 ms sleep, but once populated iterates a snapshot forever without removing or acknowledging entries; there is no sleep in the populated path. calculate_consequential_target uses process-randomized Python hash modulo 464, yielding 0–463 while the matrix uses 1-based IDs. route_key passes a fixed placeholder payload. PICFDAL injection performs one literal text replacement, appends to observer_context and calls force_conscious_refresh, which is pass. run_observer_loop starts the worker thread, but the module entry point does not call run_observer_loop. observe_internal_state is also pass.

## Interpretation boundary

Comments and method names are treated as design intent, not proof of implemented runtime behaviour. No source code was changed.
