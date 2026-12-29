# Reconstruction batch 006 — substrate bridge and background services

Source branch: `main`
Source revision: `01f310af2160ffc4573ba1d66cdc46a8e3818135`
Reconstruction branch: `astral-bloom-code-reconstruction`

## Files represented

- `Gemi/core/astral_substrate_bridge.py`
- `Gemi/src/chloe/core/chloe_threads.py`
- `Gemi/src/chloe/core/chloe_reminders.py`
- `Gemi/core/stem_build_monitor.py`
- `Gemi/data/memories/saved/chloe.sh` (historical launcher)

## Findings

### 1. The 416-space substrate bridge is a separate conventional-compute prototype

The bridge uses a 416-entry Python dictionary, a scalar threshold at 0.45, SHA-256 modulo 416 to choose an index, and floating-point accumulation. It does not call quantum hardware, CUDA, matrix multiplication or a quantum simulator. The source's quantum terminology is conceptual analogy; the executable operations are conventional Python.

### 2. Thread management is currently metadata management

ChloeThreads stores named pins in JSON and writes a fixed 'Synchronized' log message. Its concurrency check does not inspect active threads, processes or the 464 spaces.

### 3. Reminder scheduling is file-based

Reminders are stored in a JSON file using relative paths. The scheduler checks them on a nominal ten-second cadence. A reminder can be marked complete even when notification or speech fails, because the notification helper catches its own exceptions.

### 4. The archived launcher is more comprehensive than the active bootstrap

The archived `Gemi/data/memories/saved/chloe.sh` describes a multi-process runtime and launches many modules. However, several of those modules are one-shot scripts or do not contain the loop the launcher implies. It also starts multiple readers of the same user-input file.

The active `Gemi/chloe.sh` inspected earlier only initializes the kernel and exits. These are different artifacts and must not be conflated.

### 5. Resource-monitor claims exceed the implemented operation

The Stem monitor prints a 'Zero-Swap Protocol' warning when memory is high, but it does not change swap configuration. Its parser also checks for at least three fields before reading the fourth field, which can raise an IndexError on shorter output.

## Runtime topology status

At this point, the repository contains several overlapping entry points:
- active short bootstrap (`Gemi/chloe.sh`);
- archived full launcher (`Gemi/data/memories/saved/chloe.sh`);
- terminal CLI (`Gemi/src/chloe/core/chloe_cli.py`);
- unified scheduler (`Gemi/src/chloe/core/unified_scheduler.py`);
- independent polling loops (`chloe_brain.py`, `chloe_llm_engine.py`, reminders and perception).

No single authoritative runtime supervisor has yet been established from the inspected source.

## Next steps

1. Trace the full archived launcher against each child process and identify which are persistent, one-shot, or inert.
2. Inspect the remaining model, scheduler, memory-writer and bridge dependencies.
3. Examine commit history and dated documentation to establish which architecture is current versus historical.
4. Build a versioned runtime topology and dependency graph before proposing code repairs.

No device actions, memory migrations, process launches, or runtime tests were executed.
