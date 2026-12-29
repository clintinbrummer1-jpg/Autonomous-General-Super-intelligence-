"""Reconstruction record: Gemi/core/sovereign_bridge.py."""
RECORD = {
 "source_path":"Gemi/core/sovereign_bridge.py","source_blob_sha":"9b6158a4890e961852b7694a32a173732186f632","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "class":"SovereignBridge","global_instance":"SOVEREIGN_BRIDGE",
 "methods":{"execute_protocol":"async method parses JSON action and dispatches selected Termux hardware/system operations; writes a short result packet into its temporal engine","vocalize":"starts chloe_speak.sh through subprocess.Popen after stripping quote characters"},
 "actions":["vitals: termux-battery-status","camera: termux-camera-photo","vibrate: termux-vibrate","read_memory: reads a named file under Gemi/data/memories","sms: termux-sms-list","read_file: reads a supplied filesystem path"],
 "dependencies":["os","json","subprocess","asyncio","typing","core.temporal.reconstruction_engine.TemporalReconstructionEngine"],
 "relationships":["Second discovered caller of TemporalReconstructionEngine.carry_contextual_value.","Constructor accepts optional kernel_ref for logging; global instance is created without one.","Uses a separate temporal engine instance from ChloeBridge and the orchestrator unless explicitly shared by external wiring."],
 "source_observations":["No authorization, caller identity, action allowlist policy by caller, or confirmation gate is implemented inside execute_protocol.","read_file accepts an arbitrary path supplied in params; callers must constrain this at a higher trust boundary.","read_memory joins a caller-supplied file value to the memory directory without checking that the resolved path remains inside that directory.","Subprocess calls for camera and vibrate do not request check=True or inspect return codes, yet success strings are returned regardless.","The temporal context packet is marked SUCCESS for any recognized branch even when a subprocess may have failed or a requested file is missing.","The method is async but uses synchronous subprocess and file I/O.","The global bridge is instantiated at import."],
 "security_review_required":True,
 "unresolved_questions":["Which trusted component is allowed to call execute_protocol?","Are paths and action parameters validated by an upstream policy layer?","Should each action have explicit success/failure verification and user consent?"],
 "purpose":"Record the hardware/system bridge and flag its privileged operations and input-validation requirements for security review."
}