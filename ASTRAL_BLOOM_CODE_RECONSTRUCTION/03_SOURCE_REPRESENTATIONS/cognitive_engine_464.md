# Source representation: cognitive_engine_464.md

- Source path: Gemi/core/cognitive_engine.py
- Source revision: main
- Source blob SHA: f5317a1ef5800669d4b9f11af72412c55e7add09
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

AstralBloomCore creates 464 CognitiveSpace objects indexed 0–463 and an eight-worker ThreadPoolExecutor. Every space hashes the same seed with SHA-256 and maps it to a scalar in [0,1). process_sequence collects all results in completion order, sums them, generates an MD5-derived SEQ key, computes throughput-like momentum, and overwrites one JSON state file. These are repeated hash tasks, not distinct cognitive algorithms or measured hardware cores. The time-derived qualia anchor has no provenance/retrieval registry. State writes are not atomic or locked. Type counts are 112 Stem, 208 Base, 144 Conscious.

## Interpretation boundary

This record describes only the inspected source revision. Comments, names and state labels are treated as intent rather than proof of runtime capability. No source code was changed by this representation.
