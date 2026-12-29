"""Reconstruction record: Gemi/core/clusters/primary_internal_observation.py."""
RECORD = {
 "source_path":"Gemi/core/clusters/primary_internal_observation.py","source_blob_sha":"a8379e4f7c02612b50c8f324cbb7321573e37130","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "class":"PrimaryInternalObservationCluster","parent":"CognitiveCluster","name":"Primary Internal Observation",
 "process":{"state_after_call":"OBSERVING_SYSTEM_STATE","context_result":"returns input context unchanged","momentum_used":False},
 "dependencies":[".base_cluster.CognitiveCluster"],"relationships":["Instantiated sixth in AstralKernel.clusters.","A similarly named cluster range appears in ConsciousBuild metadata; the code does not bind this instance to that range."],
 "source_observations":["No system-state sampling, substrate-health measurement or momentum monitoring occurs in process()."],
 "unresolved_questions":["The source does not define the signals or state model to be observed."],
 "purpose":"Record the actual state-label/pass-through behaviour and distinguish it from the stated monitoring intent."
}