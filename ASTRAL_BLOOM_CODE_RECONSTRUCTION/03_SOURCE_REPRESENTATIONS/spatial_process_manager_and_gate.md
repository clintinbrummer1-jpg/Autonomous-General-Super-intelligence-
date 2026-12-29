# Source representation: spatial process manager and per-space gate

- **Original paths:** `Gemi/core/spatial_process_manager.py`, `Gemi/core/architecture/base_types.py`
- **Source branch:** `main`
- **Source blob SHAs:** `9869143c2f6a8ebb2ecb81fb32f8dfdef093b870`, `a4949ac88d95be744b0314168071e35f4fab60f0`

## Behaviour
The manager looks up a space, asks its gate to validate a key, selects a build label from the space ID, then scans active cluster ranges and appends a textual processed-by marker. It returns an essence/source-space/layer dictionary. The gate accepts keys beginning with `key_<space_id>_` or containing the substring `weighted`.

## Critical distinction
The gate does not validate a cryptographic signature, key provenance, state sequence or correspondence to the requested space for the broad `weighted` case. TemporalReconstructionEngine's suffix `_weighted_<count>` therefore satisfies the substring condition for any target space. The current check is a permissive string predicate, not a cryptographic or quantum gate.

## Cluster execution limit
The manager's own comment says a fully integrated system would map cluster IDs to class instances; the current implementation instead concatenates a string marker. This is routing simulation/scaffolding, not execution of the substantive cognitive-cluster algorithms.
