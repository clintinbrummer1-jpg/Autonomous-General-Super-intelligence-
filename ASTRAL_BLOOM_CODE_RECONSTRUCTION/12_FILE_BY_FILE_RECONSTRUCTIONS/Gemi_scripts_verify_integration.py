"""Reconstruction record: Gemi/scripts/verify_integration.py."""
RECORD = {
 "source_path":"Gemi/scripts/verify_integration.py","source_blob_sha":"f5b591d858f0b9140dcd7265f890934ce1707f3b","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "functions":{"test_hardware_integration":"calls termux-battery-status and reports percentage","test_matrix_processing":"generates momentum, sends a dictionary through AstralKernel cluster pipeline, saves the result as a qualia record"},
 "dependencies":["core.astral_kernel.ASTRAL_ENGINE","subprocess","json","datetime"],
 "relationships":["Imports the global AstralKernel instance and invokes its seven-cluster pass-through pipeline.","Uses chloe_speak.sh to announce success."],
 "source_observations":["test_matrix_processing returns True after the pipeline call without asserting that any space was individually activated or that context changed.","Given the inspected cluster implementations, final_context equals initial_context.","The spoken success statement claims active 464-space matrix processing and hardware linkage even though the test only checks battery command availability and calls a pass-through pipeline."],
 "purpose":"Document the existing integration check and distinguish its successful function return from a rigorous end-to-end integration test."
}