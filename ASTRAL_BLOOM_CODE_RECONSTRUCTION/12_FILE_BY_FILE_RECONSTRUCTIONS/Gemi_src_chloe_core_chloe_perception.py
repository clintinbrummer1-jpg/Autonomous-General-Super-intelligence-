"""Reconstruction record: Gemi/src/chloe/core/chloe_perception.py."""
RECORD = {
 "source_path":"Gemi/src/chloe/core/chloe_perception.py","source_blob_sha":"5d578366ab1c8765b756c7359ad15d6f08731608","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "class":"ChloePerception","methods":["capture_vision","update_context_cluster","process_sensory_data","save_perceptive_state","capture_sensory_sweep","run"],
 "inputs":["psutil CPU and memory metrics","git status","recent file search","battery/Wi-Fi JSON","Termux location","notifications","accelerometer and light sensor samples","optional LiteRT vision model"],
 "dependencies":["json","os","psutil","subprocess","datetime","chloe_litert_wrapper.LiteRTInference"],
 "relationships":["Called by ChloeOS.check_system_health and separately by UnifiedAutonomyScheduler on its nominal 60-second tick.","Writes logs/chloe_perceptive_state.json."],
 "source_observations":["capture_vision exists but run() does not call it.","capture_sensory_sweep calls location, notification and sensor Termux APIs; exceptions in individual sensor sampling are silently ignored.","The optional vision engine is loaded if a vision TFLite model is present, but no actual image inference is implemented.","The stated environmental_stability value is a fixed placeholder 'High'.","update_context_cluster runs git status and find against root_dir; the git command's working directory is not set to root_dir.","save_perceptive_state catches file errors and prints them."],
 "security_review_required":True,
 "unresolved_questions":["What consent and retention policy governs location, notification and sensor collection?","Which working directory is expected for git status?","Should sensory sweep cadence be slower than the current scheduler call frequency?"],
 "purpose":"Record Chloe's environmental/device-state perception implementation and identify placeholder vision and privacy-sensitive sensor collection."
}