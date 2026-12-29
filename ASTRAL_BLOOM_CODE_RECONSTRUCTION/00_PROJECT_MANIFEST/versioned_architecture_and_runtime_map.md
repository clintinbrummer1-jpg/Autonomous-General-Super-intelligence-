# Astral Bloom — Versioned Architecture and Runtime Relationship Map

**Source baseline:** `main` at `01f310af2160ffc4573ba1d66cdc46a8e3818135` (2026-12-28)
**Purpose:** Reconcile source-backed architectural variants without pretending that they are already one integrated runtime.

## 1. Architectural count families

| Count | Source-backed meaning | Implementation/evidence | Status |
|---:|---|---|---|
| 51 | Principalities | `Gemi/src/core/nnad_core.py` registry cap | Metadata registry |
| 52 | Cognitive spaces | `Gemi/src/core/nnad_core.py` registry cap; PICF-DAL manifest | Metadata registry |
| 208 | Logical tensor / logical spaces | Architecture documents and PICF-DAL methodology; `cognitive_kernel.py` calls this `core_spaces` | Conceptual count with several uses |
| 416 | 208 logical + 208 temporal | `logic_foundation.py` docstring and fields; some historical documents | Count declaration; not consistently implemented |
| 416 | 120 Stem + 160 Base + 136 Conscious | `cognitive_engine_v2.py` | Separate 0-based engine prototype |
| 416 | 416-entry scalar lattice | `astral_substrate_bridge.py` | Separate conventional-compute prototype |
| 464 | 112 Stem + 208 Base + 144 Conscious | `StemBuild`, `BaseBuild`, `ConsciousBuild`, `UnifiedMatrix`, `AstralKernel` | Current 464-space code architecture |
| 464 | 416 core + 48 auxiliary | `cognitive_kernel.py` fields and archived launcher comments | Declared decomposition; mapping of auxiliary spaces not shown |

### Reconciliation rules

- Do not assume the 52 cognitive-space registry equals the 464 numeric spaces.
- Do not assume 208 logical spaces equals 208 core spaces in every module.
- Do not treat the 416-space V2 engine as the same index scheme as the 416-entry substrate bridge.
- Do not treat the 416 + 48 auxiliary description as identical to the 112 + 208 + 144 builder allocation until an explicit mapping is found.
- Preserve zero-based and one-based identifiers as distinct interfaces.

## 2. 464-space builder architecture

```
UnifiedMatrix (IDs 1..464)
|
+-- StemBuild (112)
|   +-- Logical 1..56
|   +-- Temporal 57..112
|
+-- BaseBuild (208)
|   +-- Logical 113..216
|   +-- Temporal 217..320
|
+-- ConsciousBuild (144)
    +-- Logical 321..392
    +-- Temporal 393..464
```

This is the clearest numeric architecture assembled by code. The UnifiedMatrix stores CognitiveSpace objects in a Python dictionary keyed by integer ID. Cluster objects are separately listed as range metadata; the builder code does not attach those cluster objects to each space.

## 3. Processing and orchestration variants

### 3.1 AstralKernel path

`chloe_cli.py` imports the global `ASTRAL_ENGINE` from `core/astral_kernel.py`. That kernel:
- initializes SQLite `qualias` storage;
- instantiates seven CognitiveCluster classes;
- passes prompt context through them sequentially;
- logs and persists interaction state.

The seven cluster implementations currently set state labels and return context unchanged.

### 3.2 CognitiveKernel path

`cognitive_kernel.py` defines a second Kernel and global `FORMULA_ENGINE`. It also instantiates the seven clusters and implements key generation and a character-based token-budget heuristic. No inspected active CLI import uses this global; the main Chloe CLI uses `ASTRAL_ENGINE`.

### 3.3 CognitiveEngine path

`cognitive_engine.py` constructs 464 zero-based CognitiveSpace objects and submits one hash-derived consequence task per object to an eight-worker thread pool. Space ID and weight do not affect the hash result in the inspected method.

### 3.4 CognitiveEngine V2 path

`cognitive_engine_v2.py` constructs 416 zero-based ProcessingSpace objects split 120/160/136. It uses asyncio and time-dependent SHA-256 keys. It is not wired into the inspected Chloe CLI path.

### 3.5 Orchestrator path

`orchestrator.py` uses the 1-based UnifiedMatrix, TemporalReconstructionEngine and SpatialProcessManager. It has a target-index mismatch (hash modulo 464 gives 0..463) and no producer for its `sequence_key_vault` in the indexed source. Its refresh and observation methods are placeholders.

## 4. Chloe runtime entry points

| Entry point | Model/inference path | Role |
|---|---|---|
| `src/chloe/core/chloe_cli.py` | `AstralBloomCore` + `ASTRAL_ENGINE` + localhost HTTP completion endpoint | Interactive terminal CLI |
| `src/chloe/core/unified_scheduler.py` | `ChloeLLMEngine`: LiteRT or Transformers | Polling/autonomy scheduler |
| `src/chloe/core/chloe_brain.py` | Keyword routing to Termux communications | Simple input command router |
| `data/memories/saved/chloe.sh` | Launches multiple substrates then CLI | Archived multi-process launcher |
| `Gemi/chloe.sh` | Imports AstralKernel then exits | Short bootstrap, not a persistent runtime |

The CLI and scheduler are distinct inference stacks. The LiteRT wrapper's `generate_text` method currently returns a static placeholder; its generic tensor invocation method is separate. The scheduler's log message mentions a llama-server but the inspected model loader does not connect to the CLI's localhost HTTP endpoint.

## 5. Bridge and hardware relationships

```
ChloeBridge
  -> own TemporalReconstructionEngine
  -> carry_contextual_value / reconstruct_sequential_key

SovereignBridge
  -> own TemporalReconstructionEngine
  -> Termux battery, camera, vibration, SMS, file access, speech

AstralBloomOrchestrator
  -> own TemporalReconstructionEngine
  -> UnifiedMatrix
  -> SpatialProcessManager
```

These constructors create independent temporal engines. Shared temporal state is not established by the inspected files.

SovereignBridge and ChloeLLMEngine/chloe_brain expose privileged device actions. A permission/consent boundary is required before any untrusted model output can invoke them.

## 6. Memory and feedback systems

| System | Stored data | What it does not establish |
|---|---|---|
| `qualias` SQLite table | role/content/state key records | Validated reasoning-path learning |
| `memories` SQLite table | imported text files and content | NNAD mapping or feedback-weight updates |
| `local_memory_sync.json` | Gemini API conversation turns | Local model training |
| TemporalReconstructionEngine | in-memory explanatory dictionaries | Durable temporal memory or numeric weighted reconstruction |
| PICF-DAL FeedbackEngine | path provenance, scalar weights, feedback events in JSONL | Transformer parameter updates or semantic correctness |
| NNAD_Architecture JSON | named spaces, layers, connections and metadata | Executable neural network or feedback integration |

The new PICF-DAL FeedbackEngine is an independent executable foundation. No call site was found connecting it to NNAD_Architecture or the existing CognitiveCluster pipeline.

## 7. Development chronology visible in Git history

- March 2026: initial workspace, 416-space prototypes and early Observer/temporal-storage concepts.
- April–May 2026: infrastructure reorganization, 464-space expansion, Termux/Chloe integration, architecture optimization and consolidation.
- December 28, 2026: PICF-DAL feedback foundation, tests, architecture-status assessment and implementation contract merged into main.

This chronology suggests evolution and parallel experimentation. Commit messages alone do not prove that one implementation superseded every earlier prototype.

## 8. Highest-priority unresolved interfaces

1. Canonical mapping between 51 principalities, 52 cognitive spaces, 208 logical spaces, 416 spaces and 464 expanded spaces.
2. Canonical runtime entry point and process ownership for Chloe.
3. A single input queue/consumer protocol replacing competing file pollers.
4. A validated mapping between generated sequential keys and QuantumGate validation.
5. A versioned adapter from PICF-DAL paths/weights to NNAD structures.
6. Evidence-based regression against original intent, rather than model self-rating alone.
7. Shared temporal-state ownership and persistence semantics.
8. Permission, consent, path validation and confirmation policy for device actions.

## 9. Reconstruction boundary

This map is a source-grounded relationship model. It does not certify the repository as a working AGI, a quantum implementation, a validated neural network, or a fully integrated PICF-DAL runtime. Those claims require independent execution tests, hardware validation, measurable evaluations and complete integration evidence.
