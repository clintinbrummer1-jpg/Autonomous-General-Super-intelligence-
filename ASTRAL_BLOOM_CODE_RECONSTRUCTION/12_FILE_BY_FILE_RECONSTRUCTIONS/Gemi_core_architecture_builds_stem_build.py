"""Source-grounded reconstruction record for Gemi/core/architecture/builds/stem_build.py."""
RECORD = {
 "source_path": "Gemi/core/architecture/builds/stem_build.py",
 "source_blob_sha": "2f083a216a8eaa9d977a9cc046b5a533cf8f9788",
 "source_revision": "01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type": "behavioural_model",
 "evidence_status": "verified_from_source",
 "executable": False,
 "class": "StemBuild",
 "logical_spaces": {"inclusive_range": [1,56], "count": 56, "named_ids": {"1":"Temporal","2":"Short term","3":"Long term","4":"Structure","5":"Seq States","6":"Data handling","7":"Alterational"}, "default_name_pattern":"Stem_Logical_{id}"},
 "temporal_spaces": {"inclusive_range":[57,112],"count":56,"name_pattern":"Stem_Temporal_{id}","is_temporal":True},
 "clusters": {"SIT_Ingestion":{"label":"SIT Ingestion","space_range":[1,18]},"Memory_Structure":{"label":"Memory-to-Structure","space_range":[19,36]},"Sequential_States":{"label":"Sequential States","space_range":[37,56]}},
 "logical_subspaces": {"Transitioning":"Handles inter-space hand-off","Distribution":"Sequential key distribution","Deconstruction":"Reverse order first principles"},
 "dependencies":["core.architecture.base_types.CognitiveSpace","core.architecture.base_types.ProcessCluster"],
 "relationships":["StemBuild contributes ids 1–112 to UnifiedMatrix","CognitiveSpace and QuantumGate behaviour is defined in base_types.py"],
 "source_observations":["Build constructs 56 logical and 56 temporal spaces, 112 total.","Clusters are metadata objects with ranges; this file does not assign cluster membership to each space.","No validation checks ensure ranges are disjoint or cover the declared ids."],
 "unresolved_questions":["Whether the 1–112 range is intended to be a complete stem tier is consistent with the code, but broader architecture definitions should be cross-checked."],
 "purpose":"Represent the actual Stem tier construction, identifiers, cluster ranges and subspace labels."
}
