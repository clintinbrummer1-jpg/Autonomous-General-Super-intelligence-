"""Reconstruction record: Gemi/src/chloe/core/chloe_threads.py."""
RECORD = {
 "source_path":"Gemi/src/chloe/core/chloe_threads.py","source_blob_sha":"892a689d91c467ec5e82fffb295a73eaa467d70f","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "class":"ChloeThreads","methods":["load_pins","set_pin","save_pins","log_scheduler_event","run_scheduler_check","run"],
 "persistence":{"pins":"logs/chloe_active_pins.json","scheduler_log":"logs/chloe_scheduler.log"},
 "relationships":["Instantiated and run by ChloeOS.check_system_health.","Also started independently by the archived chloe.sh launcher."],
 "source_observations":["run_scheduler_check only appends the fixed message '464-Space Concurrency Check: Synchronized.'; it does not inspect or coordinate threads.","Pins are JSON metadata records, not live process/thread handles.","save_pins assumes the logs directory already exists.","The archived launcher starts this script as a background process, while chloe_os also constructs a new instance and runs it during health checks."],
 "purpose":"Document pin metadata and distinguish its scheduler label from actual concurrency management."
}