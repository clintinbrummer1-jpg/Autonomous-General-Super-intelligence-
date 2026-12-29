"""Source-grounded reconstruction record for Gemi/core/architecture/base_types.py."""
RECORD = {
 "source_path": "Gemi/core/architecture/base_types.py",
 "source_blob_sha": "a4949ac88d95be744b0314168071e35f4fab60f0",
 "source_revision": "01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type": "behavioural_model",
 "evidence_status": "verified_from_source",
 "executable": False,
 "classes": {
  "QuantumGate": ["stores space_id", "initializes is_open=False", "validate_key accepts keys prefixed key_{space_id}_ OR any key containing weighted"],
  "SubSpace": ["stores name and function", "gate initially None; assigned by CognitiveSpace.add_sub_space"],
  "CognitiveSpace": ["stores id/name/temporal flag", "owns sub_spaces dict, one QuantumGate, process_clusters list", "add_sub_space attaches the same gate object to each SubSpace and overwrites duplicate names"],
  "ProcessCluster": ["stores name, space_range list, and initially empty active_keys list"]
 },
 "dependencies": ["typing.Dict", "typing.List", "typing.Any", "typing.Optional", "hashlib (imported but unused in this file)"],
 "relationships": ["StemBuild, BaseBuild and ConsciousBuild instantiate CognitiveSpace and ProcessCluster", "UnifiedMatrix aggregates spaces created by those builds"],
 "source_observations": [
  "QuantumGate.validate_key is a simple string predicate; it does not perform cryptographic or cryptographic-hash validation.",
  "is_open is initialized but not read or changed by the methods in this file.",
  "process_clusters and active_keys are initialized containers; no management methods are defined here."
 ],
 "uncertainties": ["The intended semantics of the term QuantumGate are not established by this implementation.", "The imported hashlib and several typing names are unused."],
 "purpose": "Capture the concrete data model and its actual validation semantics without claiming a quantum implementation."
}
