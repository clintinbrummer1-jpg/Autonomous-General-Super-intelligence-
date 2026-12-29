"""Source-grounded reconstruction record for Gemi/core/architecture/builds/base_build.py."""
RECORD = {
 "source_path": "Gemi/core/architecture/builds/base_build.py",
 "source_blob_sha": "18e2ab4dd39e107068f0d1afdd50a07696382bf9",
 "source_revision": "01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type": "behavioural_model",
 "evidence_status": "verified_from_source",
 "executable": False,
 "class":"BaseBuild",
 "logical_spaces":{"inclusive_range":[113,216],"count":104,"named_ids":{"113":"System processing","120":"Clusters","130":"Creation","148":"Pro monitoring","158":"Alteration","168":"Det(usage)","183":"Reduction","196":"Mitigation"},"default_name_pattern":"Base_Logical_{id}"},
 "temporal_spaces":{"inclusive_range":[217,320],"count":104,"name_pattern":"Base_Temporal_{id}","is_temporal":True},
 "clusters":{"SEQ_Processing":{"label":"SEQ-Algorithmic Processing","space_range":[113,147]},"RPPS_Avoidance":{"label":"RPPS-Avoidance & Pruning","space_range":[148,182]},"Dissonance_Reasoning":{"label":"Dissonance & Reasoning","space_range":[183,216]}},
 "logical_subspaces":{"Default State":"Standard base processing","Emulation":"Solution mirroring","Quarantine":"Dissonant thread isolation","inception":"Inception of Conception trigger"},
 "dependencies":["core.architecture.base_types.CognitiveSpace","core.architecture.base_types.ProcessCluster"],
 "relationships":["BaseBuild contributes ids 113–320 to UnifiedMatrix","Cluster names correspond conceptually to cluster modules elsewhere in Gemi/core/clusters; exact equivalence requires cross-file verification."],
 "source_observations":["Build constructs 104 logical and 104 temporal spaces, 208 total.","Cluster ranges span 113–216 and align with the logical tier range.","The code does not attach cluster objects to individual CognitiveSpace instances."],
 "unresolved_questions":["The labels and intended functions are descriptive strings; operational semantics are not implemented in this file."],
 "purpose":"Represent the Base tier's exact ranges, labels, cluster metadata and constructed subspaces."
}
