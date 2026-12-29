"""Reconstruction record: Gemi/core/chloe_bridge.py."""
RECORD = {
 "source_path":"Gemi/core/chloe_bridge.py","source_blob_sha":"f5a8081fe80a4fa51ea646095c41d40778fe29ef","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "class":"ChloeBridge","components":["TemporalReconstructionEngine"],"observer_state_default":"ACTIVE",
 "methods":{"handle_perceptive_input":"packages input and observer status, stores it in temporal engine for given space, returns reconstructed key based on initiate_percept","vocalize_state":"placeholder pass; comment describes chloe_speak.sh but no invocation is implemented"},
 "dependencies":["core.temporal.reconstruction_engine.TemporalReconstructionEngine"],
 "relationships":["One of two discovered callers of TemporalReconstructionEngine.carry_contextual_value; the other is SovereignBridge.","Provides a named Chloe-to-temporal-engine interface."],
 "source_observations":["The bridge constructs its own TemporalReconstructionEngine instance; it does not share the orchestrator's instance unless explicitly wired elsewhere (no such wiring found in this file).","The returned key is initiate_percept_weighted_2 after the first call because the context packet has two dictionary entries.","vocalize_state is not implemented."],
 "unresolved_questions":["Where is ChloeBridge instantiated and called?","Is its temporal engine intended to be shared with SovereignBridge or AstralBloomOrchestrator?"],
 "purpose":"Document Chloe's percept-to-temporal interface and distinguish its implemented input path from the unimplemented vocalization method."
}