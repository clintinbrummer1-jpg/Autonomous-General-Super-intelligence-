# Reconstruction batch 005 — Chloe runtime, perception, tools and memory

Source branch: `main`
Source revision: `01f310af2160ffc4573ba1d66cdc46a8e3818135`
Reconstruction branch: `astral-bloom-code-reconstruction`

## Files represented

- `Gemi/src/chloe/core/unified_scheduler.py`
- `Gemi/src/chloe/core/chloe_llm_engine.py`
- `Gemi/src/chloe/core/chloe_os.py`
- `Gemi/src/chloe/core/chloe_perception.py`
- `Gemi/src/chloe/scripts/chloe_speak.sh`
- `Gemi/chloe.sh`
- `Gemi/scripts/init_vault.py`
- `Gemi/scripts/migrate_memories.py`
- `Gemi/scripts/verify_integration.py`
- `Gemi/src/chloe/core/chloe_comms.py`
- `Gemi/src/chloe/core/chloe_brain.py`
- `Gemi/src/chloe/core/chloe_litert_wrapper.py`

All have corresponding source-identified reconstruction records in `12_FILE_BY_FILE_RECONSTRUCTIONS`.

## Runtime architecture findings

### 1. Two different Chloe inference runtimes are present

- `chloe_cli.py` uses `AstralBloomCore`, `ASTRAL_ENGINE`, and a localhost HTTP completion endpoint.
- `unified_scheduler.py` uses `ChloeLLMEngine`, which attempts LiteRT first and Transformers second.

The scheduler's log message refers to a unified llama-server, but the inspected `ChloeLLMEngine.load_model` loads a local TFLite or Transformers model and does not connect to that HTTP endpoint. The two paths should be treated as distinct runtimes until their intended relationship is established.

### 2. LiteRT text generation is a placeholder

The wrapper can load a TFLite interpreter and invoke tensors through `run_inference`, but `generate_text` returns a fixed acknowledgement string. It does not tokenize text, autoregressively generate tokens, or decode model logits. Therefore the preferred LiteRT path in ChloeLLMEngine is not yet a working text-generation implementation in the inspected code.

### 3. Perception runs much more frequently than its comments suggest

The scheduler calls `check_system_health` every two seconds. That function itself creates and runs ChloePerception and ChloeThreads. The scheduler also calls ChloePerception directly every 30 ticks. This duplicates perception work and means sensory collection can occur at roughly the scheduler's two-second cadence.

The perception module collects battery, Wi-Fi, location, notifications, accelerometer and light-sensor data. Its vision inference path remains a placeholder.

### 4. Shared input-file consumers can race

`ChloeLLMEngine.run_loop`, `ChloeBrain` and `UnifiedAutonomyScheduler` all poll the same `data/memories/user_input.txt` path and clear it after processing. No locking, atomic handoff or single-consumer ownership protocol is present in these files.

### 5. Tool execution crosses into device-level actions

`ChloeLLMEngine.process_tools` and `ChloeBrain.process_input` can invoke SMS, calls, calendar events and notifications through `chloe_comms.py`. The inspected dispatch paths do not implement explicit user confirmation or recipient allowlists. These are security-sensitive capabilities and must remain behind a deliberate permission boundary.

### 6. Memory database has separate tables and semantics

- `init_vault.py` creates `state_vaults` and `memories`.
- `AstralKernel._init_db` creates `qualias` in the same database file.
- `chloe_cli.py` searches `memories`.
- `AstralKernel.save_qualia` writes to `qualias`.
- `migrate_memories.py` clears all existing `memories` rows before repopulating them and assigns every imported record `space_context=0`.

The three data models are not automatically interchangeable. The migration script is destructive and must not be run against a live vault without a backup and explicit authorization.

### 7. The bootstrap and speech paths need reconciliation

`Gemi/chloe.sh` refers to root-level `chloe_speak.sh` and `chloe_bridge.py`, but the inspected speech and bridge files are under `src/chloe/scripts` and `core` respectively. Fetching the root-level speech file returned 404. The bootstrap imports AstralKernel, triggering initialization, then exits; it does not start the scheduler or CLI.

### 8. Integration test overstates what it verifies

`verify_integration.py` confirms a battery command can return data and calls the cluster pipeline, but the current cluster methods return the original context unchanged. The script returns True without checking per-space activation, changed context, model inference or actual hardware-to-matrix integration.

## Safety and operational notes

- The memory migration script deletes the existing `memories` table rows before import.
- The LiteRT preferred path currently does not generate model text.
- Multiple input consumers can race and lose or duplicate user input.
- Device actions can be triggered from model output or plain text without a confirmation gate in the inspected code.
- Location, notification and sensor collection requires a clear consent and retention policy.

No original source files were changed and no Termux, device, phone, SMS, camera, sensor, database migration or inference operation was executed as part of this reconstruction.

## Next targets

Inspect the remaining runtime dependencies:
- `chloe_threads.py`, `chloe_reminders.py`, and `chloe_brain.py` integration;
- `chloe_litert_wrapper.py` model assumptions and model assets;
- Termux boot/service scripts and process supervision;
- database writers, schema history and vault data lineage;
- repository history to distinguish current, superseded and experimental entry points.

The next pass should produce a runtime topology and a versioned component map, not merge parallel implementations by assumption.
