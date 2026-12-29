# Source representation: PICF-DAL training methodology document

- **Original path:** `Gemi/docs/architecture/training_methodology_exhaustive_detail.md`
- **Source branch:** `main`
- **Source blob SHA:** `5d6e627e6de81f8a9c5ebe5e1d65f1673100bd22`
- **Type:** methodology and implementation narrative.

## Recorded methodology
The document defines PICF-DAL as Prompted Interactive Contextualized Feedback-Driven AI Learning. It describes recursive self-analysis against original user intent, contextual temperance through changing attention parameters, and feedback integration that reinforces logical weights or prunes failed paths. It refers to a 140-point methodology and states that a training cycle is being executed locally on Snapdragon hardware.

## Evidence distinction
The claims about dynamic attention adjustment, global logical-tensor reweighting, RPPS-Avoidance and an active local training cycle are assertions in this document. The inspected executable feedback primitive only changes scalar path weights in a JSONL-backed registry; it does not update transformer parameters. The PICF-DAL architecture-status document separately says the complete loop is not implemented end-to-end. No runtime evidence or training telemetry was found in the inspected material to validate the broader execution claims.

## Reconciliation
The document's description is retained as intended methodology. Its claims must not be merged with implementation facts from the narrower FeedbackEngine without an adapter, call site and end-to-end tests.
