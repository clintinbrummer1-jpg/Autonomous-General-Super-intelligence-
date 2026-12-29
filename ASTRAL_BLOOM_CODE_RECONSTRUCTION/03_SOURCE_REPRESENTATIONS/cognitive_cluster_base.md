# Source representation: cognitive_cluster_base.md

- Source path: Gemi/core/clusters/base_cluster.py
- Source revision: main
- Source blob SHA: 4811c0cd66168923df3d562b5dfafe1368dcc590
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

The constructor stores a name and initializes active_state to IDLE. process(context, momentum) sets PROCESSING and returns the original context unchanged. This is an interface scaffold, not a processing engine: it does not validate context, consume momentum, record outputs, or define lifecycle/error semantics.

## Interpretation boundary

This record describes only the inspected source revision. Comments, names and state labels are treated as intent rather than proof of runtime capability. No source code was changed by this representation.
