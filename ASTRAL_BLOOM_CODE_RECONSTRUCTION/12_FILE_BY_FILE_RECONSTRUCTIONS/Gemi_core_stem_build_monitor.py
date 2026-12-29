"""Reconstruction record: Gemi/core/stem_build_monitor.py."""
RECORD = {
 "source_path":"Gemi/core/stem_build_monitor.py","source_blob_sha":"e0318fcf75ba8680a2ed4330e3cea24a96e1dc38","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "functions":{"get_battery_status":"calls termux-battery-status and parses JSON","get_memory_usage":"parses free -m output","main":"prints battery and memory; if used memory >3800 MB, attempts to speak warning"},
 "dependencies":["subprocess","json","time (unused)","os"],
 "relationships":["Independent hardware monitor associated with Stem Build.","Speech warning path resolves four parent directories upward from core/stem_build_monitor.py and then expects chloe_speak.sh at the Gemi root."],
 "source_observations":["Despite the warning text, no zero-swap operation is performed.","The memory parser checks len(parts) >= 3 but reads parts[3], so a three-field line can cause IndexError outside the current exception handler.","The monitor runs once when invoked; it has no continuous polling loop."],
 "purpose":"Capture the hardware resource monitor and distinguish warning text from actual memory-management behaviour."
}