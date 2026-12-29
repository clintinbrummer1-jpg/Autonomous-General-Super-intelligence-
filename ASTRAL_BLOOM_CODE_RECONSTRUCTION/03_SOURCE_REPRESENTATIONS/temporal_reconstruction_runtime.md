# Source representation: temporal reconstruction engine

- **Original path:** `Gemi/core/temporal/reconstruction_engine.py`
- **Source branch:** `main`
- **Source blob SHA:** `014a260d1e6cf5b864a4b88d86dda7f425903162`

## Behaviour
The engine maintains an in-memory dictionary of `TemporalSpace` instances keyed by integer space ID. Each temporal space has an explanatory-data dictionary and a reconstructed-key list. `carry_contextual_value` merges incoming dictionary fields into the explanatory data. `reconstruct_sequential_key` returns the supplied seed with a suffix containing the number of stored explanatory fields, or returns the seed unchanged when the space has no entry.

## Limits
- State is process-local and is not persisted.
- Reconstruction uses the count of explanatory fields, not their values, weights, temporal order or semantic content.
- `reconstructed_keys` is declared but never populated.
- No clear, expiry, versioning, provenance or concurrency API is present.
- The result is a string suffix, not a reconstructed five-layer packet.

## Assessment
This is a small contextual dictionary and deterministic string-decoration primitive. It demonstrates a basic temporal context holder, not high-fidelity contextual or reasoning-path reconstruction.
