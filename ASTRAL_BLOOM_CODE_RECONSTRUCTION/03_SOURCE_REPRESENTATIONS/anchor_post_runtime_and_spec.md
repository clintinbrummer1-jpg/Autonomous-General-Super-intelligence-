# Source representation: Anchor Post design and executable environmental anchor

## Design specification
- **Original path:** `Gemi/docs/architecture/anchor_post_mechanics.md`
- **Source branch:** `main`
- **Source blob SHA:** `86b1b9e0723d06c683d677203e6127d263b5eb2a`

The document defines Anchor Posts as perceptive stabilizers in a 208-space logical tensor. It describes topic sub-diversification, progression and regression around an origin, attention-path pinning, PICF-DAL feedback between anchors and reassembly from a blank model launch state. These are design claims and do not themselves provide a runtime schema or implementation.

## Narrow executable example
- **Original path:** `Gemi/src/core/space_03_refinement.py`
- **Source branch:** `main`
- **Source blob SHA:** `6ca173d78780e20b2278dc53322f849f297844e4`

`Space03LongTermRefinement` has an in-memory `foundational_storage` dictionary. `anchor_environmental_shift` creates sequential IDs such as `ANCHOR_ENV_1` and stores a description, scalar weight and hard-coded timestamp. `assign_dimensional_set` maps a process ID to Stem, Base or Conscious, defaulting invalid domains to Stem.

## Reconciliation
The executable class demonstrates a simple environmental-marker store, not the full Anchor Post system described in the design note. It has no persistence, provenance, update/retrieval API, progression/regression graph, PICF-DAL feedback link or NNAD adapter. Its IDs and storage are not connected to the FeedbackEngine's anchor_id field in the inspected call paths.
