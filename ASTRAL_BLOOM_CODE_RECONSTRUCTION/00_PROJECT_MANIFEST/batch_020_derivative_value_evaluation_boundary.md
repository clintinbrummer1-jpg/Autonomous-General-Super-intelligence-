# Batch 020 — Derivative-value evaluation boundary

**Type:** source-to-implementation audit and specification boundary.  
**Source baseline:** `main` at `01f310af2160ffc4573ba1d66cdc46a8e3818135`.  
**Working branch:** `astral-bloom-code-reconstruction`.  
**Runtime impact:** none; no canonical source files changed.

## Purpose

Correct the evaluation target. State instantiation, state transitions, cluster execution and process structure are supporting infrastructure. The primary evaluation object is the **value of the derivative**: what value is carried, how it is derived, what relationships it preserves, and what it contributes to reconstruction.

## Source review

This batch cross-references:
- `Gemi/data/memories/saved/temporal_derivatives_logic.md`
- `Gemi/docs/architecture/situational_progression_regression_detail.md`
- `Gemi/docs/architecture/thread_stringing_manifest.md`
- `Gemi/data/Data_Factory/Neural_Network_Architecture/5_Layer_Key.md`
- `Gemi/core/substrate/logic_foundation.py`
- `Gemi/core/temporal/reconstruction_engine.py`
- `Gemi/core/picf_dal/feedback_engine.py`
- the sequential, temporal-buffer, memory-reasoning, primary-observation and sub-observer cluster modules.

## Confirmed design statements

- The five-layer packet is specified as Data Value Transfer, Progressional State, Formulation Path, Contextual Rebuild and Response.
- The temporal-derivative note describes entry gates receiving a path and sequential key, exit gates compressing results into derivatives, and temporal collision groups combining competing conclusions into a collision value used to reconstruct "Value in Data".
- Situational progression moves from Anchor Post toward Consequence; regression traces the drafted state back to Origin, checks dissonance and validates intent.
- The thread manifest describes independent threads coupled through pins and a holistic thought path. It also defines anchor posts as synthesis points for independent learning instances.

## Confirmed implementation gaps

- The five-layer key source is a design note, not an executable packet schema.
- The current key generator hashes five numbered state indices; it does not consume the declared five packet values as typed layers.
- `AdaptiveState.context_derivative` is not used by key generation.
- Temporal reconstruction currently appends the count of explanatory fields to the seed. It does not calculate, retain or compare derivative values.
- The declared `reconstructed_keys` list is not populated.
- Several relevant clusters currently return context unchanged.
- PICF-DAL feedback implements a bounded scalar path weight and durable feedback events, but this is narrower than temporal derivative valuation and collision reconstruction.

## Mathematical caution

The source names temporal weight, collision value and Consequential Value Weighting (`W_CV`), but the inspected notes do not define their complete formulas, units, normalization or multi-stream aggregation rules. Do not invent these rules. In particular, do not assume every derivative is scalar subtraction or every collision is an arithmetic sum or average.

## Evaluation target

The audit now treats these as separate evidence dimensions:

1. Derivative value representation.
2. Derivation rule and source-state relationship.
3. Contextual and anchor provenance.
4. Per-stream identity and temporal ordering.
5. Cross-stream dependencies, contradictions, reinforcement and collisions.
6. Reconstruction outcome and retained value.
7. Evidence supporting the correctness or usefulness of the derivative.

The architecture's five-layer key and seven-layer contextual reconstruction key remain distinct. Exact seven-layer names and ordering are not asserted by this batch.

## Fifth-dimensional hierarchy

The user's higher-dimensional hierarchy is recorded as a conceptual model for representing multiple independent streams and their relationships in a shared higher-order state. This batch does not equate that representation with physical five-dimensional spacetime or physical quantum simultaneity.

## Next gate

Recover the authoritative derivative-value, temporal-weight, collision-aggregation and `W_CV` definitions from the source corpus. Only then implement the mathematical evaluator. Until those definitions are recovered, preserve declared derivative payloads and provenance without assigning invented semantics.

## Status

- Source cross-reference: complete for the listed files.
- Derivative-value semantics: partially specified in prose; mathematical contract not yet established.
- Runtime implementation: not established by this batch.
- Tests: none added, because a derivative calculation would currently require invented semantics.
