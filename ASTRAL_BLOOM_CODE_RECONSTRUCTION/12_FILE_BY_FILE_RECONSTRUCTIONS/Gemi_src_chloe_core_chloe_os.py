"""Reconstruction record: Gemi/src/chloe/core/chloe_os.py."""
RECORD = {
 "source_path":"Gemi/src/chloe/core/chloe_os.py","source_blob_sha":"46d43bed6ca7fdce8ab322470abcd48fa200e9ee","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "functions":{"run_command":"runs argv with subprocess.run(check=True), returns stdout or None on CalledProcessError","get_battery_status":"parses termux-battery-status JSON","get_wifi_status":"parses termux-wifi-connectioninfo JSON","check_system_health":"collects battery and Wi-Fi; writes device state JSON; warns by speech below 20% unplugged; logs connectivity; runs perception and thread management"},
 "dependencies":["subprocess","json","time","os","datetime","chloe_perception.ChloePerception","chloe_threads.ChloeThreads"],
 "relationships":["Called by UnifiedAutonomyScheduler on every scheduler loop iteration.","Creates its own ChloePerception and ChloeThreads instances each time check_system_health runs."],
 "source_observations":["The scheduler invokes check_system_health every 2 seconds, so this function creates and runs fresh perception and thread manager objects at that frequency.","STATE_FILE and LOG_FILE are relative paths; behaviour depends on current working directory.","The imported ChloePerception module is also imported directly by scheduler, creating overlapping perception paths.","run_command catches CalledProcessError but JSON decoding errors in get_battery_status/get_wifi_status can still propagate."],
 "unresolved_questions":["What is the intended thread management policy and how frequently should it run?","Should system health sampling and perception be separated into independently scheduled cadences?"],
 "purpose":"Document Termux hardware polling, state persistence, and its coupling to perception and thread management."
}