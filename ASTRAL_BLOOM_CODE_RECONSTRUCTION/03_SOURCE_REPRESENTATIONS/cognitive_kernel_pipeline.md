# Source representation: cognitive_kernel_pipeline.md

- Source path: Gemi/core/cognitive_kernel.py
- Source revision: main
- Source blob SHA: 90bb110b0c5a319a15cc0594b7716c24d5f5e240
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

Kernel declares 464 spaces, 208 core, 208 temporal and 48 auxiliary, instantiates seven clusters and runs them sequentially, replacing context with each return value. generate_sequential_momentum delegates to SequentialKeyLayering with five AdaptiveState values. Token budget estimates chars/4 and imposes a 512 minimum. Four inspected cluster classes (memory, temporal, dissonance, sub-observer) return context unchanged. The 208+208+48 partition differs from build modules' 112+208+144 and the separate 416 engine. FORMULA_ENGINE = Kernel() constructs at import. No training loop or FeedbackEngine integration is present.

## Interpretation boundary

This record describes only the inspected source revision. Comments, names and state labels are treated as intent rather than proof of runtime capability. No source code was changed by this representation.
