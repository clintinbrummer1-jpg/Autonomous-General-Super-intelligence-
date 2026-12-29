# Reconstruction batch 004 — Chloe interfaces and sovereign bridge

Source branch: `main`
Source revision: `01f310af2160ffc4573ba1d66cdc46a8e3818135`
Reconstruction branch: `astral-bloom-code-reconstruction`

## Files represented

- `Gemi/core/chloe_bridge.py`
- `Gemi/core/sovereign_bridge.py`
- `Gemi/src/chloe/core/chloe_cli.py`

Their source-identified records are in `12_FILE_BY_FILE_RECONSTRUCTIONS`.

## Newly established connections

### Chloe CLI execution path

The inspected CLI follows this path:

1. Terminal input is received.
2. `AstralBloomCore.process_sequence` calculates a key and throughput-derived momentum.
3. A second key is generated from `SequentialKeyLayering`.
4. Prompt template, recent history and attempted SQLite memory retrieval are assembled.
5. `ASTRAL_ENGINE.execute_cognitive_pipeline` passes the prompt through the seven cluster processors.
6. The prompt is sent to a local HTTP inference endpoint at `127.0.0.1:8080/completion`.
7. The response is printed, added to history and passed to the speech script.

The CLI imports `ASTRAL_ENGINE` from `astral_kernel.py`, not `FORMULA_ENGINE` from `cognitive_kernel.py`. The two kernel entry points should therefore remain distinct in the reconstruction.

### Temporal engine callers

Repository-wide code search found two callers of `carry_contextual_value`:
- `ChloeBridge.handle_perceptive_input`
- `SovereignBridge.execute_protocol`

No call to `carry_contextual_value` was found in the main orchestrator or the CLI. The Chloe and sovereign bridges each instantiate their own temporal engine, so shared temporal state is not established by these files.

### Sequence vault producer remains unresolved

Repository-wide code search found `sequence_key_vault` only in `orchestrator.py`, where it is initialized and iterated. No producer or population call was found in the indexed source. The earlier conclusion is therefore strengthened: the inspected orchestrator loop has no visible input path for its queue.

## Security and reliability review findings

- `SovereignBridge.execute_protocol` exposes operations for battery status, camera capture, vibration, SMS listing and file reads. No authorization or confirmation policy is implemented inside this class.
- `read_file` accepts an arbitrary path from the request parameters.
- `read_memory` does not verify that a caller-supplied path remains inside the intended memory directory.
- Camera and vibration subprocess return codes are not checked before returning success text.
- The CLI constructs its SQLite keyword query through string interpolation; parameterized SQL should replace this.
- The bridge's async method performs synchronous subprocess and file operations.

These are source-level security review findings, not claims that the functions have been exploited. Do not connect these actions to an untrusted model or user input until a permission boundary, path validation and explicit action policy are established.

## Architectural significance

This batch clarifies the separation between:
- Chloe's terminal-facing inference and speech interface;
- the cognitive engine's throughput/key-generation prototype;
- AstralKernel's cluster pipeline;
- ChloeBridge's percept-to-temporal interface;
- SovereignBridge's hardware/system action interface.

The inspected files do not yet show a single shared orchestration object connecting all of these components. Their state stores are independently instantiated unless external wiring proves otherwise.

## Next reconstruction targets

Trace:
- `Gemi/core/astral_kernel.py` in full against the CLI import and global initialization;
- local inference server startup and process supervision;
- the Termux speech script and model launch scripts;
- the memory database schema and retrieval writers;
- all code that invokes `SOVEREIGN_BRIDGE` or `ChloeBridge`.

Keep security-sensitive operations in analysis-only representations until the complete trust boundary is understood.
