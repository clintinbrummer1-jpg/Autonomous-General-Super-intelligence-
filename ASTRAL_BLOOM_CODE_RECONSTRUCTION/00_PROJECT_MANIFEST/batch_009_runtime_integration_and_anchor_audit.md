# Batch 009 — runtime integration, temporal state and Anchor Post audit

**Source baseline:** `main` at `01f310af2160ffc4573ba1d66cdc46a8e3818135`  
**Working branch:** `astral-bloom-code-reconstruction`

## Scope
This batch traces the runtime paths connecting sequential-key generation, temporal context, Chloe input, spatial routing, hardware actions and Anchor Posts.

## Source representations
- `substrate_sequential_key_runtime.md`
- `temporal_reconstruction_runtime.md`
- `astral_orchestrator_integration_audit.md`
- `chloe_temporal_bridge.md`
- `sovereign_bridge_runtime.md`
- `anchor_post_runtime_and_spec.md`
- `spatial_process_manager_and_gate.md`

## Integration trace

```text
Orchestrator.generate_path_key(input)
  -> SequentialKeyLayering.generate_layered_key
  -> five SHA-256 transformations
  -> returns opaque digest

Orchestrator.sequence_key_vault
  -> no insertion producer found in inspected orchestrator
  -> process_subdermal_momentum iterates entries if externally populated
  -> target = Python hash(key) % 464
  -> UnifiedMatrix lookup
  -> SpatialProcessManager gate check
  -> textual cluster marker / essence result

ChloeBridge.handle_perceptive_input(input, space_id)
  -> its own TemporalReconstructionEngine
  -> stores {input, observer_status}
  -> returns initiate_percept_weighted_2

SovereignBridge.execute_protocol(command)
  -> its own TemporalReconstructionEngine
  -> stores action/result/status packet

Orchestrator.picfdal_injection(feedback)
  -> literal STT string replacement
  -> observer_context deque
  -> force_conscious_refresh (no-op)
```

## Main findings
1. The five-layer SHA key generator is executable, but does not encode the five semantic layers described by the protocol note.
2. Temporal reconstruction is field-count suffixing, not semantic reconstruction. Its data is process-local.
3. The orchestrator, ChloeBridge and SovereignBridge instantiate separate temporal engines; no shared state or synchronization adapter is shown.
4. The orchestrator has no visible producer for its sequence-key vault. If populated externally, the processing loop has no consumption/acknowledgement and can repeatedly process entries without sleeping.
5. The target calculation uses process-randomized Python `hash()` and produces 0–463, while the UnifiedMatrix builds 1-based space IDs. This creates a possible invalid target 0 and nondeterministic routing between runs.
6. The per-space gate accepts any key containing `weighted`, so the temporal suffix can bypass space-specific prefix validation. This is a permissive predicate, not cryptographic validation.
7. The spatial manager does not invoke actual cluster instances; it adds textual markers to the payload.
8. The environmental anchor example stores a simple dictionary record. It is not linked to the FeedbackEngine anchor ID, NNAD registry, temporal vault or progression/regression graph.
9. The orchestrator's PICF-DAL injection does not call FeedbackEngine; the refresh method is a no-op.
10. SovereignBridge exposes Termux device and file operations. Path containment, action confirmation and subprocess result validation need to be addressed before production use.

## Integration status matrix

| Interface | Current evidence | Status |
|---|---|---|
| Input → ChloeBridge → temporal dictionary | Direct method call | Narrow prototype |
| Five-state key generation | SequentialKeyLayering | Implemented primitive |
| Five-layer semantic packet | Documentation only | Specification only |
| Temporal data persistence | In-memory dictionary | Missing |
| Orchestrator vault producer | No producer in inspected class | Not established |
| Temporal state sharing | Three independent instances | Not integrated |
| Key → space routing | Python hash modulo 464 | Prototype; unstable and indexing mismatch |
| Gate validation | Prefix or substring check | Weak placeholder |
| Space → cognitive cluster execution | Text concatenation | Simulated routing |
| Anchor → feedback path | No call-site link found | Not integrated |
| PICF-DAL → orchestrator | Literal replacement + no-op refresh | Not integrated |
| Device action safety | Raw Termux subprocesses and file paths | Requires security hardening |

## Priority engineering work
1. Define the canonical 464/416/208 ID map and explicitly specify index base.
2. Replace process-randomized target hashing with a stable, versioned mapping and test bounds.
3. Define a typed five-layer sequential-key packet distinct from its digest identifier.
4. Establish a single owner for temporal state and pass dependencies explicitly.
5. Add a queue with atomic enqueue/dequeue, acknowledgement, retries and idempotency.
6. Implement an Anchor Post registry with provenance, versioning, retrieval and links to reasoning paths.
7. Connect PICF-DAL feedback to the anchor/path ledger through a versioned adapter.
8. Replace gate substring acceptance with explicit schema, target binding and integrity validation.
9. Replace textual cluster markers with typed cluster dispatch and integration tests.
10. Add path containment, action allowlists and explicit confirmation to hardware/file operations.

## Safety
This is source inspection only. No scripts, device commands, migrations, file operations or model training were executed.
