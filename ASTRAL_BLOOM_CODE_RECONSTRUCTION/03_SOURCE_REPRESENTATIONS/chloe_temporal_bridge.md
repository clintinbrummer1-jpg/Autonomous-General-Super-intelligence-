# Source representation: Chloe temporal bridge

- **Original path:** `Gemi/core/chloe_bridge.py`
- **Source branch:** `main`
- **Source blob SHA:** `f5a8081fe80a4fa51ea646095c41d40778fe29ef`

## Behaviour
`ChloeBridge` constructs its own TemporalReconstructionEngine. `handle_perceptive_input` packages the input and observer status, stores the packet under the supplied space ID and requests a reconstructed key using the fixed seed `initiate_percept`. The returned value therefore carries a suffix based on the number of fields in the stored dictionary. `vocalize_state` is a placeholder.

## Integration limits
- This bridge does not accept or share an existing temporal-engine instance.
- It does not call NNAD, FeedbackEngine, an Anchor Post registry or the five-layer packet schema.
- Its generated string is not a cryptographic digest produced by SequentialKeyLayering.
- No validation is performed on the supplied space ID or input provenance.

## Assessment
A narrow input-to-temporal-dictionary bridge exists, but its state is isolated unless an external owner explicitly shares or transfers it.
