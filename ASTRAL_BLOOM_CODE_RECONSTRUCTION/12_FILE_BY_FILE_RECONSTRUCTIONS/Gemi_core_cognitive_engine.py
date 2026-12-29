"""Reconstruction record: Gemi/core/cognitive_engine.py."""
RECORD = {
 "source_path":"Gemi/core/cognitive_engine.py","source_blob_sha":"f5317a1ef5800669d4b9f11af72412c55e7add09","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "classes":{"CognitiveSpace":{"fields":["sid","build_type","weight=1.0"],"compute_consequence":"SHA-256 of incoming key converted to integer; maps modulo 10**8 into [0,1)"},"AstralBloomCore":{"spaces":"creates 464 CognitiveSpace instances with IDs 0..463","pool":"ThreadPoolExecutor(max_workers=8)","state_file":"Termux absolute path under Gemi/vault/astral_state.json"}},
 "methods":{"_get_type":"IDs 0..111 Stem, 112..319 Base, 320..463 Conscious","process_sequence":"submits one consequence task per space, gathers results in completion order, sums values, creates SEQ_ key from first 8 hex chars of MD5(aggregate), calculates throughput momentum as 464/(duration+1e-6), exports state","export_qualia_state":"writes key, momentum, time-derived SHA-256 anchor and timestamp to JSON"},
 "dependencies":["hashlib","json","time","concurrent.futures","os"],
 "relationships":["An independent engine implementation; it does not use UnifiedMatrix, CognitiveKernel or the seven CognitiveCluster classes."],
 "source_observations":["Space numbering is zero-based, unlike UnifiedMatrix's 1..464 IDs.","Thread tasks calculate the same deterministic consequence for each space because incoming_key is identical and sid/weight are not used in compute_consequence.","Completion order does not affect sum, but individual result-to-space identity is discarded.","MD5 is used as a short derived identifier, not as a security mechanism.","Momentum is a measured reciprocal-duration throughput estimate, not a physical or cognitive quantity."],
 "potential_risks":["ThreadPoolExecutor is not shut down explicitly.","State export overwrites the JSON file on each run rather than appending history.","The hard-coded Termux path is environment-specific."],
 "unresolved_questions":["Is zero-based numbering deliberate for this engine or a separate prototype?","Should per-space inputs include space identity or weight?"],
 "purpose":"Record the parallel hash-based prototype and its indexing, aggregation, persistence and measurement semantics."
}