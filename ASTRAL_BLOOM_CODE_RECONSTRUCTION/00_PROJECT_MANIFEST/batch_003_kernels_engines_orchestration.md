# Reconstruction batch 003 — kernels, engines and orchestration

Source repository: `clintinbrummer1-jpg/Autonomous-General-Super-intelligence-`
Source branch: `main`
Source revision: `01f310af2160ffc4573ba1d66cdc46a8e3818135`
Reconstruction branch: `astral-bloom-code-reconstruction`

## Source files examined

- `Gemi/core/cognitive_kernel.py`
- `Gemi/core/cognitive_engine.py`
- `Gemi/core/cognitive_engine_v2.py`
- `Gemi/core/orchestrator.py`
- `Gemi/core/temporal/reconstruction_engine.py` (direct dependency)
- `Gemi/core/spatial_process_manager.py` (direct dependency)

Each has a corresponding source-identified record in `12_FILE_BY_FILE_RECONSTRUCTIONS`.

## Architecture findings

### A. There are at least three distinguishable processing implementations

1. `cognitive_kernel.py`: a 464-space kernel with seven cluster objects, sequential pass-through execution, five-stage SHA-256 key layering and a token-budget heuristic.
2. `cognitive_engine.py`: an independent 464-instance, zero-based threaded prototype. Each instance computes the same consequence for the same seed because the space ID and weight are not included in the calculation.
3. `cognitive_engine_v2.py`: a separate 416-space asynchronous prototype with a 120/160/136 Stem/Base/Conscious allocation. Each space hashes the seed, its ID and current time.

These implementations should not be merged into one presumed runtime. Their interfaces and chronology require further evidence.

### B. Orchestration and routing have concrete gaps

- `orchestrator.py` declares a 1-based matrix range (1–464), but its target function returns 0–463. This can select nonexistent space 0 and never selects space 464.
- The orchestrator's polling loop does not remove or mark processed vault entries. If entries are populated, they are repeatedly routed.
- No producer for `sequence_key_vault` appears in the inspected orchestrator file.
- `force_conscious_refresh` and `observe_internal_state` are placeholders.
- The spatial manager does not invoke the seven cluster objects. It appends cluster labels to a string based on range metadata.
- The spatial manager reads momentum but does not use it.

### C. Gate and key semantics do not currently align

The spatial manager validates keys using `QuantumGate.validate_key`. That method accepts a key with a matching `key_{space_id}_` prefix or any key containing the substring `weighted`. The five-layer sequential key method returns a SHA-256 hexadecimal digest. Such a digest does not carry the expected prefix and cannot contain the word `weighted`, so the two paths do not naturally interoperate as written.

### D. Temporal reconstruction is currently a simple metadata-count suffix

The temporal engine stores explanatory dictionaries in memory. Its reconstruction method appends the number of dictionary entries to the key as `_weighted_N`; it does not numerically weight the key or use the imported SequentialKeyLayering function. The reconstructed_keys list is not populated.

### E. Measurement and capability claims remain unverified

The threaded engine calculates throughput as 464 divided by elapsed wall-clock seconds. This is a timing-derived throughput metric for its own task loop, not evidence of cognitive performance or hardware-core utilization. Likewise, declared token budgets and RAM targets are configuration, not verified capacity.

## Critical follow-up

Before making implementation changes, trace the producers and consumers of:
- `sequence_key_vault`
- `carry_contextual_value`
- `execute_space_sequence`
- `validate_key`
- `generate_layered_key`
- `force_conscious_refresh`

Then compare the separate kernel and engine generations against repository history and the architectural notes. Preserve all contradictions and version boundaries; do not silently "fix" the source during reconstruction.
