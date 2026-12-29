# Source representation: Sovereign hardware and logical bridge

- **Original path:** `Gemi/core/sovereign_bridge.py`
- **Source branch:** `main`
- **Source blob SHA:** `9b6158a4890e961852b7694a32a173732186f632`

## Behaviour
The asynchronous `execute_protocol` parses JSON commands and supports battery status, camera capture, vibration, SMS listing, memory-file reads and arbitrary file reads. It records a compact action/result/status packet in its own TemporalReconstructionEngine. `vocalize` launches the speech script. A global bridge instance is created at import time.

## Security and reliability observations
- The `read_file` action accepts a caller-provided path and checks only whether it exists; no project-root containment check is present.
- `read_memory` joins an untrusted relative filename under the memories directory without normalizing and enforcing containment.
- Device actions have no explicit per-action consent/confirmation or allowlist in this module.
- Camera and vibration subprocess return codes are not checked before reporting success.
- The result packet labels status SUCCESS after a recognized or unrecognized action branch unless an exception is raised.
- The bridge's temporal engine is separate from the orchestrator and ChloeBridge instances.
- A module-level instance is constructed on import, coupling import to bridge initialization.

## Assessment
This is a real Termux command bridge prototype with meaningful device capabilities, but it needs path validation, action authorization, result validation and shared state ownership before being treated as a safe production bridge. Do not execute these device actions as part of reconstruction.
