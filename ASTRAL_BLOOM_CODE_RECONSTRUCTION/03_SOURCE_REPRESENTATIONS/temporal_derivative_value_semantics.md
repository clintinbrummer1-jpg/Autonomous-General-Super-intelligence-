# Source representation: temporal derivative value semantics

- **Primary source:** `Gemi/data/memories/saved/temporal_derivatives_logic.md`
- **Corroborating source:** `Gemi/docs/architecture/situational_progression_regression_detail.md`
- **Five-layer source:** `Gemi/data/Data_Factory/Neural_Network_Architecture/5_Layer_Key.md`
- **Source branch:** `main`

## What the design text actually specifies

1. A sequential key is described as a temporal value-string that determines data value and weighted distribution for a path in a space.
2. The five-layer packet identifies data-value transfer, progressional state, formulation path, contextual rebuild and response.
3. An exit gate compresses a result into a derivative for transfer to the next gate.
4. Competing conclusions form a temporal collision group. The combined temporal weight is called the collision value, which is used to reconstruct a unified "Value in Data".
5. Progression moves an anchored thread toward a consequence. Regression maps the drafted state back to its origin, checks dissonance and validates intent.
6. Consequential Value Weighting (`W_CV`) is named as weighting by distance from origin and architectural alignment.

## What is not mathematically or operationally specified

The sources do not supply a complete definition for:
- the domain, units, type or normalization of a derivative value;
- the exact operation that derives value from two or more states;
- whether a derivative is scalar, vector, structured payload or mixed representation;
- how temporal weight is computed or normalized;
- how collision values combine competing derivatives, including sign, confidence, dependency and correlated evidence;
- the formula and scale for `W_CV`;
- how a derivative preserves the five-layer packet's provenance through exit-gate compression;
- how seven-layer contextual reconstruction participates in derivative valuation;
- how independent stream values are coupled in the proposed higher-order hierarchy.

These are specification gaps, not evidence that the concepts are absent from the wider project.

## Implementation comparison

- `Gemi/core/substrate/logic_foundation.py` creates five numbered `AdaptiveState` objects and hashes the initiating value through five state-index layers. `context_derivative` is initialized to zero but is not read by `generate_layered_key`.
- `Gemi/core/temporal/reconstruction_engine.py` counts explanatory-data fields and appends that count to a key seed. It does not compute a derivative from field values, preserve a derivative object, or populate `reconstructed_keys`.
- `Gemi/core/clusters/seq_algorithmic_processing.py`, `temporal_buffer.py`, `memory_reasoning.py`, `primary_internal_observation.py` and `sub_observer_feedback.py` currently update an `active_state` label and return the input context unchanged.
- `Gemi/core/picf_dal/feedback_engine.py` does implement a bounded scalar path-weight update with provenance and an append-only JSONL event ledger. This is a concrete feedback-weight primitive, but it is not a general temporal-derivative engine and does not by itself establish semantic value.

## Evaluation principle

Evaluate the **value carried by a derivative and the relationships it preserves**, not merely whether the infrastructure created a state or completed a transition.

A valid future derivative-evaluation contract must keep separate:
1. **Source evidence:** the states, observations, anchors, keys and context from which a derivative is claimed to arise.
2. **Derivative value:** the actual value representation and its declared transformation.
3. **Value provenance:** which stream, gate, layer, origin and prior derivative contributed.
4. **Cross-stream relation:** dependency, collision, reinforcement, contradiction or independence between derivative values.
5. **Reconstruction result:** what value is retained, changed, combined or rejected.
6. **Evaluation evidence:** the criteria and evidence used to judge the derivative's correctness or usefulness.

Do not silently reduce all derivatives to numeric subtraction or all collisions to addition/averaging. Those operations require an authoritative definition from the architecture.

## Next specification gate

Before implementing a general derivative calculator, recover the authoritative definitions for derivative value, temporal weighting, collision aggregation and `W_CV` from the remaining source notes. Then encode those definitions as versioned, testable contracts. Until then, a proposal may preserve and evaluate declared derivative payloads, but must not invent their mathematical semantics.
