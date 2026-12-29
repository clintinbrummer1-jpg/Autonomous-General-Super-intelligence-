# Source representation: architectural_base_types.md

- Source path: Gemi/core/architecture/base_types.py
- Source revision: main
- Source blob SHA: a4949ac88d95be744b0314168071e35f4fab60f0
- Representation type: faithful_translation / behavioural audit
- Status: verified_from_source

## Observed behaviour

QuantumGate.validate_key accepts a key with the target-specific key_{space_id}_ prefix OR any key containing weighted. It does not consult is_open. SubSpace stores name/function and a gate reference. CognitiveSpace stores ID/name/temporal flag/subspaces/gate/process-cluster name list. ProcessCluster stores name, range and active_keys only; it has no dispatch or execution method. The gate predicate is a permissive string check, not authentication, schema validation, target binding or integrity verification.

## Interpretation boundary

This record describes only the inspected source revision. Comments, names and state labels are treated as intent rather than proof of runtime capability. No source code was changed by this representation.
