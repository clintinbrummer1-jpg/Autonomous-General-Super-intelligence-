"""Reconstruction record: Gemi/src/chloe/core/chloe_brain.py."""
RECORD = {
 "source_path":"Gemi/src/chloe/core/chloe_brain.py","source_blob_sha":"e4fb9bb0917d2be4db3dee964a23816e3325e516","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "role":"Simple keyword-based input router and notification/communications loop.",
 "methods":{"process_input":"routes text beginning with sms to, call, or calendar to chloe_comms; otherwise sends a generic notification","main_loop":"polls user_input.txt every two seconds, processes nonempty content, then clears file"},
 "dependencies":["time","os","subprocess","chloe_comms.py"],
 "relationships":["Shares the same user_input.txt path with UnifiedAutonomyScheduler and ChloeLLMEngine.run_loop.","Creates a separate consumer for that file; if multiple loops are launched together, they can race to read and clear the same input.","Dispatches device actions without a model but does not ask for confirmation."],
 "source_observations":["This file's simple router can trigger SMS and calls from plain text prefixes.","No locking, atomic rename, queue, or consumer ownership is implemented for the shared input file.","The loop has no graceful shutdown mechanism."],
 "security_review_required":True,
 "purpose":"Represent the lightweight command router and identify shared-input concurrency and device-action risks."
}