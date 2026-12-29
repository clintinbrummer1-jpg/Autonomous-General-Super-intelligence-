# Source representation: substrate foundation and sequential-key runtime

- **Original path:** `Gemi/core/substrate/logic_foundation.py`
- **Source branch:** `main`
- **Source blob SHA:** `4c8d56fd77e3855331eeefa28c42d395283c9252`

## Behaviour
`AdaptiveState` labels integer states 1–5 and stores a context-derivative scalar initialized to zero. `SubstrateFoundation` declares 464 total spaces, 208 logical and 208 temporal, plus unity constant 1.0. `resolve_adaptive_bridge` hashes a string composed of the previous key and state index. `SequentialKeyLayering.generate_layered_key` hashes the string form of the input, then applies five successive SHA-256 layers using the state indices. `stack_weighted_values` returns the arithmetic mean of two inputs.

## Limits and mismatches
- The generated result is one opaque hexadecimal digest; it does not contain the five semantic fields described by the separate five-layer key document.
- The generated digest is not itself a typed packet or a reversible pointer to contextual data.
- `context_derivative` is initialized but not used in key generation.
- No validation ensures the supplied states are exactly 1–5, ordered or unique.
- The averaging function does not validate ranges, provenance or weighting semantics.

## Assessment
This is an executable deterministic key-generation primitive and scalar averaging helper. It is not a complete implementation of the five-layer semantic sequential-key protocol.
