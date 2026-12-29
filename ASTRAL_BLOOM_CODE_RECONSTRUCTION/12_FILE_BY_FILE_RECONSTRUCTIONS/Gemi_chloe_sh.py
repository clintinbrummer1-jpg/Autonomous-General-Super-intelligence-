"""Reconstruction record: Gemi/chloe.sh."""
RECORD = {
 "source_path":"Gemi/chloe.sh","source_blob_sha":"44cfd5c53b399b717709146e9d3bdc43152d5912","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "role":"Termux host bootstrap script.",
 "steps":["Sets Termux PATH and changes to hard-coded Gemi directory","marks ./chloe_speak.sh executable and creates logs/vault/tmp/conversation directories","starts a non-blocking voice confirmation","imports core.astral_kernel in a Python one-liner, triggering global kernel initialization","checks for chloe_bridge.py at the Gemi root and reports its presence","prints ready message and exits"],
 "relationships":["Bootstraps AstralKernel but does not start the Chloe CLI or UnifiedAutonomyScheduler; comments say Gemini CLI handles the loop.","Checks for chloe_bridge.py in the root even though the inspected bridge file is under core/chloe_bridge.py.","References ./chloe_speak.sh at the Gemi root, while the discovered speech script is under src/chloe/scripts/."],
 "source_observations":["The path and executable checks appear inconsistent with the inspected repository layout unless duplicate root-level files exist.","The Python import triggers AstralKernel's database and filesystem initialization as a side effect.","The script exits after initialization; it is not itself a persistent orchestrator."],
 "unresolved_questions":["Are there additional root-level copies omitted from the inspected paths?","Which script is the canonical bootstrap entry point?"],
 "purpose":"Represent the host bootstrap and flag path mismatches and the distinction between initialization and runtime launch."
}