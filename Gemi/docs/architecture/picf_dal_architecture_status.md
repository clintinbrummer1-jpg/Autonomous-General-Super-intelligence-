# PICF-DAL Architecture Status and Reconciliation

## Executive summary

PICF-DAL is the documented training methodology for contextual, feedback-driven refinement in Astral Bloom. Its intended loop is:

**Input → Contextual anchor → Candidate reasoning → Regression against original intent → Feedback → Path update/pruning → Recall → Reuse.**

The repository contains methodology documents, questioning material, manifests and interaction logs. It also contains useful scaffolding. The complete loop is not yet implemented end-to-end.

## Evidence map

| Area | Repository evidence | Assessment |
|---|---|---|
| Methodology | data/Data_Factory/PICF-DAL/training_methodology_exhaustive_detail.md | Design specification |
| Training stages | training_schedule.md and picf_dal_140_manifest.json | Programme/checkpoints |
| Anchors | docs/architecture/anchor_post_mechanics.md | Design specification |
| Context reconstruction | docs/architecture/contextual_reconstruction_detail.md | Design specification |
| Progression/regression | docs/architecture/situational_progression_regression_detail.md | Design specification |
| Dissonance | docs/architecture/dissonance_reasoning_cluster_detail.md | Design specification |
| Memory reasoning | docs/architecture/memory_reasoning_context_cluster_detail.md | Design specification |
| Secondary observer | docs/architecture/sub_observer_feedback_cluster_detail.md | Design specification |
| NNAD registry | src/core/nnad_core.py | Registration and serialization scaffold |
| Memory persistence | scripts/local_memory_sync.py | Conversation-history persistence |
| Cognitive clusters | core/clusters/memory_reasoning.py, dissonance_reasoning.py, sub_observer_feedback.py | Placeholder process methods |
| Feedback primitive | core/picf_dal/feedback_engine.py | Initial executable foundation |

## Keep these concepts distinct

1. Conversation memory: stored user/model turns.
2. Contextual memory: extracted facts and relations linked to source context.
3. Reasoning path: a candidate sequence of inference or processing steps.
4. Feedback state: an auditable update associated with a specific path.
5. NNAD structure: representation and coordination of processing spaces and relationships.
6. Model learning: changes to the underlying language model parameters, which this feedback primitive does not perform.

These concepts may interact, but one is not proof of another.

## Architectural counts requiring reconciliation

The repository uses several counts:

- 52 cognitive spaces and 51 principalities in the PICF-DAL manifest and nnad_core.py;
- 208 logical spaces in the core Astral Bloom description;
- 416 spaces described as 208 logical plus 208 temporal;
- 464 spaces in expanded UnifiedMatrix/build material.

These may describe different abstraction levels or revisions. A canonical versioned mapping must state which count belongs to which layer, how identifiers map between them, and which implementation consumes each mapping. Do not silently substitute one count for another.

## Training dataset claims

The repository describes a 140-point methodology and multiple review-question collections. It also contains a 25,000-hour training-foundation document. These are project documentation claims. They do not independently establish that a complete source dataset is present, that all hours are machine-readable, or that the methodology has been empirically validated.

## Recommended implementation order

1. Define canonical schemas for anchors, intents, paths, feedback events and source references.
2. Implement immutable interaction ingestion and provenance.
3. Implement a regression/evidence interface comparing candidate reasoning to original intent.
4. Connect the feedback ledger to a versioned NNAD adapter.
5. Integrate memory, dissonance and sub-observer clusters through explicit interfaces.
6. Add concurrency, crash recovery and migration tests.
7. Evaluate on held-out prompts and adversarial corrections.
8. Only then describe the full PICF-DAL loop as implemented.

## Reliability constraints

Never treat model confidence as independent proof of correctness. Preserve negative feedback and rejected paths for audit. Distinguish user feedback from automated evaluations. Do not interpret path weights as quantum amplitudes. Make persistent changes attributable, versioned and reversible.
