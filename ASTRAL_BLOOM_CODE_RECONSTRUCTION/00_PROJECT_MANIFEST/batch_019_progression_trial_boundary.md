# Batch 019 — Progression trial boundary

**Type:** isolated proposed evaluation harness.  
**Evidence basis:** source representations of the cognitive engine, sequential packet, temporal state store, and the user's clarification that the intelligence layer predicts progression through an existing infrastructure.  
**Runtime impact:** none; this proposal is not wired into NNAD, Chloe or Gemi.

## Architectural boundary

The harness separates two responsibilities:

1. Prediction receives a defensive copy of the initial state and intervention and emits a predicted outcome.
2. Progression execution receives independent copies and evolves the state one step at a time through a supplied transition function.

The predictor's output is never passed into the transition function. This prevents the prediction from contaminating the state evolution it is meant to evaluate. Each before/after state and observation is recorded for later comparison.

## Determinism is not assumed

The harness records deterministic, stochastic or unspecified as an execution-mode declaration. It does not infer the transition model's mathematics. In stochastic mode, the transition implementation remains responsible for its random source; the optional seed is retained as trial metadata and is not silently applied to a global generator.

## Files added

- 04_PROPOSED_IMPLEMENTATION/progression_trial.py
- 05_PROPOSED_TESTS/test_progression_trial.py

## Tests

Seven tests cover predictor/executor isolation, trace preservation, early termination, execution-mode metadata, invalid transition output, non-JSON state rejection and invalid configuration.

## Limitations and next work

- This is a generic harness, not evidence that the original NNAD runtime is implemented or integrated through this interface.
- Prediction comparison is exact JSON-state equality. Domain-specific scoring, confidence calibration, partial matches and multi-branch forecasts remain undefined.
- The harness currently runs one progression path. Parallel branch exploration, rollback, search and resource scheduling need explicit contracts.
- No conclusion is made about whether NNAD transitions are deterministic, stochastic or hybrid. That must be established from the actual source modules and architecture specification.
- The repository contains distinct 416/464 declarations; this proposal does not reinterpret 464 spaces as a tensor shape.

This batch establishes a safe experimental boundary: predict, execute independently, preserve the trace, then evaluate. It does not alter the source infrastructure or base definitions.
