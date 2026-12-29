"""Source-grounded reconstruction record for Gemi/core/architecture/builds/conscious_build.py."""
RECORD = {
 "source_path":"Gemi/core/architecture/builds/conscious_build.py",
 "source_blob_sha":"ab8f8e3aedac399da58540fe3559b652ba87a6c6",
 "source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model",
 "evidence_status":"verified_from_source",
 "executable":False,
 "class":"ConsciousBuild",
 "logical_spaces":{"inclusive_range":[321,392],"count":72,"named_ids":{"321":"Analytical","330":"Reasoning","339":"Observe","348":"Comparative","357":"Identification","375":"Response Gen","392":"Recursive Gate"},"default_name_pattern":"Conscious_Logical_{id}"},
 "temporal_spaces":{"inclusive_range":[393,464],"count":72,"name_pattern":"Conscious_Temporal_{id}","is_temporal":True},
 "clusters":{"Internal_Observation":{"label":"Primary Internal Observation","space_range":[321,338]},"Memory_Reasoning":{"label":"Memory-Reasoning & Context","space_range":[339,356]},"Observer_Feedback":{"label":"Sub-Observer Feedback","space_range":[357,374]},"Temporal_Buffer":{"label":"Temporal Buffer","space_range":[375,392]}},
 "logical_subspaces":{"Critical":"High-fidelity logic review","Observer state":"The monitoring layer","Situation analytics":"Reverse order anchor points"},
 "dependencies":["core.architecture.base_types.CognitiveSpace","core.architecture.base_types.ProcessCluster"],
 "relationships":["ConsciousBuild contributes ids 321–464 to UnifiedMatrix","Cluster labels correspond conceptually to modules in Gemi/core/clusters; equivalence needs cross-file verification."],
 "source_observations":["Build constructs 72 logical and 72 temporal spaces, 144 total.","Cluster ranges cover 321–392, matching the logical range.","Cluster objects are stored separately and are not attached to spaces."],
 "unresolved_questions":["The code uses 'conscious' as a tier name; this alone does not establish consciousness or subjective experience."],
 "purpose":"Represent the Conscious tier's actual construction and distinguish labels from implemented mechanisms."
}
