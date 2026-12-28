# PICF-DAL Implementation Contract

**Status:** Initial executable foundation; integration with the wider Astral Bloom runtime remains pending.

This document separates the intended learning architecture from the behaviour currently implemented in code. A documented capability is not treated as implemented until executable code and tests demonstrate it.

## 1. Purpose and boundaries

Prompted Interactive Contextualized Feedback-Driven AI Learning (PICF-DAL) is intended to turn contextual interaction and feedback into traceable changes to reusable reasoning structures.

- PICF-DAL records context, provenance, evaluation and feedback-derived changes.
- NNAD owns processing spaces and relationships in which reasoning structures may be represented.
- Chloe / the language model interprets inputs and proposes candidate reasoning.
- Runtime and hardware execute deterministic operations and provide telemetry.

PICF-DAL does not, by itself, alter the weights of a hosted or local language model. A scalar path-weight update is not neural-network training.

## 2. Minimum learning record

A reasoning path retains a stable path identifier, anchor identifier, original intent, candidate reasoning, bounded support weight, active/pruned status, feedback count and timestamps.

The original intent and anchor preserve provenance. They do not imply semantic correctness has been automatically proven.

## 3. Initial feedback update rule

The first executable rule is:

    w_next = clamp(w_current + learning_rate * score, 0, 1)

where score is in [-1, 1]. Positive feedback reinforces; negative feedback reduces; zero records neutral feedback. Paths at or below the prune threshold are marked pruned, not deleted. Later positive feedback can reactivate them.

Every registration and update is appended to a JSON Lines ledger so state can be reconstructed after restart. This is a transparent baseline, not a validated cognitive learning law, quantum amplitude, probability, synaptic plasticity or language-model gradient update.

## 4. Executable foundation

- core/picf_dal/feedback_engine.py: path registration, provenance, bounded feedback, anchor checking, append-only persistence, deterministic replay and reversible pruning.
- tests/test_picf_dal_feedback_engine.py: standard-library unit tests.

Run from the Gemi directory:

    python -m unittest discover -s tests -p 'test_*.py'

The tests cover this feedback primitive only, not the full Astral Bloom cognitive model.

## 5. Integration work still required

1. Define a stable context/anchor schema and connect it to the memory vault.
2. Preserve the user's objective separately from the model's interpretation.
3. Implement a regression validator comparing candidate reasoning with original intent and evidence. This must be more than model self-rating.
4. Distinguish explicit user feedback, automated test results, environment telemetry and model-generated assessments.
5. Map path identifiers and weights to versioned NNAD spaces/connections through an adapter.
6. Define multi-process transaction and concurrency semantics. The initial engine uses a process-local lock and is not a multi-process database.
7. Define ledger rotation, corruption recovery, backup and migration.
8. Evaluate held-out accuracy, intent preservation, calibration and regression performance.

## 6. Existing implementation gaps

The following files currently contain placeholder processing rather than a complete learning implementation:

- core/clusters/memory_reasoning.py
- core/clusters/dissonance_reasoning.py
- core/clusters/sub_observer_feedback.py

src/core/nnad_core.py provides cognitive-space registration and JSON serialization, not feedback learning.

scripts/local_memory_sync.py persists conversation turns and supplies them as chat history. Conversation persistence is useful context, but is not equivalent to extracting, validating and consolidating reasoning structures.

The feedback engine is an independent foundation. It does not silently replace existing cluster interfaces or claim that integration gaps are closed.

## 7. Architectural counts requiring reconciliation

Repository documents refer to 52 cognitive spaces, 208 logical spaces, 416 logical-plus-temporal spaces and 464 expanded spaces. These may describe different abstraction levels or revisions. A canonical, versioned mapping is required before treating them as interchangeable indices.

## 8. Acceptance criteria

PICF-DAL should not be called fully implemented until an interaction can be ingested with immutable source reference; candidate paths can be linked to anchors and original intent; regression validation is reproducible and evidence-based; feedback changes versioned state; changes survive restart and can be audited or reversed; NNAD consumes validated updates through a documented adapter; automated tests cover the flow; and evaluation demonstrates measurable improvement without unacceptable regression or drift.

## 9. Reliability constraints

- Model confidence is not independent proof of correctness.
- Preserve rejected paths for audit rather than erasing them.
- Keep user feedback distinct from automated evaluations.
- Do not interpret path weights as quantum states or physical probabilities.
- Make persistent changes attributable, versioned and reversible.
- Bound recursive/asynchronous work with timeouts, cancellation and retry limits.
