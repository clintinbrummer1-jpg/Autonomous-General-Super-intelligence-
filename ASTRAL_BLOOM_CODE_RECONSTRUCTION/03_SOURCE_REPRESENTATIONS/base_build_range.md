# Source representation: base_build_range.md

- Source path: Gemi/core/architecture/builds/base_build.py
- Source revision: main
- Source blob SHA: 18e2ab4dd39e107068f0d1afdd50a07696382bf9
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

Constructs logical IDs 113–216 and temporal IDs 217–320. Declares SEQ Processing [113,147], RPPS Avoidance [148,182], Dissonance Reasoning [183,216]. Each logical space gets Default State, Emulation, Quarantine and inception subspaces. Metadata construction only; no runtime binding or execution.

## Interpretation boundary

This record describes only the inspected source revision. Comments, names and state labels are treated as intent rather than proof of runtime capability. No source code was changed by this representation.
