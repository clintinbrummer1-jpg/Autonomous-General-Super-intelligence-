# Source representation: cognitive_engine_v2_416.md

- Source path: Gemi/core/cognitive_engine_v2.py
- Source revision: main
- Source blob SHA: 03531dccce5a2abfbf032421747fa8aeb4e8d477
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

Creates 416 ProcessingSpace objects indexed 0–415: 120 Stem, 160 Base, 136 Conscious. Each async rote_process sleeps 5 ms and hashes input, space ID and wall-clock time. gather preserves task order; _quantized_expansion hashes only keys[-10:], i.e. the final ten space IDs, not all 416 outputs. Time dependence prevents reproducibility. query_local_model passes a literal tilde-containing path to subprocess, which does not perform shell tilde expansion. No connection to the 464-space kernel or NNAD registry is established.

## Interpretation boundary

This record describes only the inspected source revision. Comments, names and state labels are treated as intent rather than proof of runtime capability. No source code was changed by this representation.
