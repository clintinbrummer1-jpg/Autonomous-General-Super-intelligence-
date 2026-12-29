"""Reconstruction record: Gemi/core/temporal/reconstruction_engine.py."""
RECORD = {
 "source_path":"Gemi/core/temporal/reconstruction_engine.py","source_blob_sha":"014a260d1e6cf5b864a4b88d86dda7f425903162","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "classes":{"TemporalSpace":{"fields":["space_id","explanatory_data={}","reconstructed_keys=[]"]},"TemporalReconstructionEngine":{"temporal_vault":"dict mapping IDs to TemporalSpace"}},
 "methods":{"carry_contextual_value":"creates TemporalSpace if absent and updates explanatory_data dictionary","reconstruct_sequential_key":"if stored temporal space exists, appends '_weighted_{number_of_explanatory_data_entries}' to seed; otherwise returns seed unchanged"},
 "dependencies":["typing.Dict","typing.Any","core.substrate.logic_foundation.SequentialKeyLayering (imported but unused)"],
 "relationships":["Used by AstralBloomOrchestrator when a selected UnifiedMatrix space is temporal."],
 "source_observations":["The reconstruction method does not call SequentialKeyLayering despite importing it.","The 'weight' is the count of dictionary entries, not a numerical weighted-value calculation.","reconstructed_keys is initialized but never appended to in this file.","The temporal vault is in-memory only; no persistence is implemented."],
 "unresolved_questions":["What should explanatory data contain and how should its values influence reconstruction?","Should reconstructed keys be retained in reconstructed_keys?"],
 "purpose":"Record temporal context storage and the actual key reconstruction rule."
}