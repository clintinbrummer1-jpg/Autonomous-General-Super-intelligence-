# Source representation: stem_build_range.md

- Source path: Gemi/core/architecture/builds/stem_build.py
- Source revision: main
- Source blob SHA: 2f083a216a8eaa9d977a9cc046b5a533cf8f9788
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

Constructs logical IDs 1–56 and temporal IDs 57–112. Declares cluster ranges SIT Ingestion [1,18], Memory-to-Structure [19,36], Sequential States [37,56]. Each logical space gets Transitioning, Distribution and Deconstruction subspaces. It builds objects and metadata only; no cluster execution or temporal persistence is wired.

## Interpretation boundary

This record describes only the inspected source revision. Comments, names and state labels are treated as intent rather than proof of runtime capability. No source code was changed by this representation.
