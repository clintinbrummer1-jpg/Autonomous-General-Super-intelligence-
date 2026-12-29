# Source representation: PICF-DAL anchor-enhanced methodology

- **Original path:** `Gemi/data/Data_Factory/PICF-DAL/picf_dal_methodology.md`
- **Source branch:** `main`
- **Source blob SHA:** `a72531c34d5a0facc7eb71de451eaa47f60bbbda`
- **Type:** methodology specification.

## Declared mechanisms
The note describes feedback localized to the nearest Anchor Post, contextual pinning, bidirectional validation across progression and regression, tokenized reduction between anchors, high-fidelity retention for anchors and their immediate 208-space derivatives, and expansion of reduced tokens when an anchor is referenced. It also proposes mapping anchors to spectral keys.

## Implementation assessment
These are requirements and conceptual mechanisms. The note does not specify concrete data structures, token codec, compression ratio, reconstruction fidelity, anchor-selection algorithm, spectral-key mapping, persistence contract or tests. The inspected `FeedbackEngine` implements scalar path-weight feedback and an append-only JSONL ledger, but the inspected code does not establish the full anchor/token expansion mechanism described here.

## Open validation questions
- What exactly constitutes an anchor and how is it selected?
- What is the bidirectional progression/regression update rule?
- How are tokenized grains encoded and reconstructed?
- What metric verifies that reconstruction preserves the reasoning/recall path?
- Where is this methodology called by NNAD or a runtime?
