# Batch 008 — NNAD, sequential keys and PICF-DAL evidence

**Source baseline:** `main` at `01f310af2160ffc4573ba1d66cdc46a8e3818135`  
**Working branch:** `astral-bloom-code-reconstruction`

## Scope
This batch extends the NNAD/PICF-DAL investigation beyond the previously reviewed `nnad_core.py`, FeedbackEngine and PICF-DAL controller. It captures the v2 NNAD scaffold, five-layer sequential-key protocol, quantum-to-classical transition note, anchor-enhanced PICF-DAL methodology, training manifest and the architecture methodology narrative.

## Source representations added
1. `nnad_core_v2.md` — NNAD v2 registry and serialization scaffold.
2. `nnad_five_layer_sequential_key.md` — five-layer packet contract.
3. `quantum_to_classical_transition_spec.md` — classical hashing/threshold analogy and its validation limits.
4. `picf_dal_anchor_methodology.md` — anchor, regression/progression and tokenized-reduction proposal.
5. `super_intelligence_training_manifest.md` — 12-section status snapshot.
6. `picf_dal_training_methodology_docs.md` — methodology claims distinguished from executable evidence.

## Findings
### NNAD v2
The v2 class remains a metadata and serialization scaffold: registries for spaces, principalities, layers, connections and spatial regions. It has no tensor execution or optimizer. The duplicated `add_cognitive_space` definition is confirmed in v2 as well. Connections are stored without endpoint validation.

### Sequential key
The five-layer note specifies value, progressional state, formulation path, contextual rebuild and response. It is not yet an executable packet contract: no schema, lifecycle API, validation or runtime integration was established from this document.

### Quantum-to-classical translation
The transition note proposes deterministic hashing, a unity constant and threshold gates on conventional hardware. The inspected substrate bridge does implement a hash/modulo-416 selection and threshold, but that is classical routing. The O(1) statement applies at most to selecting an index after the digest is computed; SHA-256 work depends on input length. No physical quantum equivalence is demonstrated.

### PICF-DAL
The anchor methodology describes anchor-local feedback, bidirectional progression/regression, tokenized reduction and reconstruction. The existing FeedbackEngine is narrower: scalar path-weight updates with a JSONL ledger. No inspected adapter connects it to NNAD, no token expansion engine was established, and no end-to-end tests demonstrate the complete methodology.

### Training status
The repository's `Gemi/training_manifest.md` lists 12 SIT sections with mixed statuses. It is a static status document, not telemetry. Do not treat its statuses as equivalent to the user's separately reported 35 completed Astral Bloom note sections or as proof of a trained model.

## Evidence matrix (current inspected subset)

| Capability or claim | Evidence | State supported by evidence | Gap |
|---|---|---|---|
| NNAD cognitive-space registry | `Gemi/src/core/nnad_core.py`, `nnad_core_v2.py` | Metadata registry and JSON serialization | No executable neural forward pass |
| 51 principalities / 52 spaces | NNAD v2 declarations and limits | Capacity constants and list/registry support | Not proof all entries are populated or operational |
| Five-layer sequential key | `5_Layer_Key.md` | Written packet protocol | No schema or runtime contract found |
| 416 hash routing | `astral_substrate_bridge.py` | Classical SHA-256/modulo selection and threshold | No quantum computation; no end-to-end complexity benchmark |
| Anchor-based PICF-DAL | `picf_dal_methodology.md` | Written methodology | No anchor/token reconstruction implementation established |
| Scalar feedback | `feedback_engine.py` and its tests | Executable JSONL path-weight feedback primitive | Not model-weight training; no NNAD adapter |
| Training progress | `training_manifest.md` | Static 12-section status snapshot | Not runtime telemetry or training proof |
| Recursive self-analysis / dynamic attention | methodology document | Described intended behaviour | No matching end-to-end runtime evidence established |

## Next engineering priorities
1. Define a versioned sequential-key data schema and validate all five layers.
2. Define the authoritative space-index map, including 0/1-based indexing and 208/416/464 variants.
3. Implement and test the Anchor Post lifecycle and reversible token expansion.
4. Add an explicit PICF-DAL-to-NNAD adapter with provenance and bounded update semantics.
5. Add integration tests that prove user feedback changes the intended state and that state survives restart without corruption.
6. Separate classical analogy terminology from physical quantum claims in implementation and metrics.

## Safety and scope
No runtime scripts, migrations, model training, device actions or destructive operations were executed. This batch records source-level inspection only.
