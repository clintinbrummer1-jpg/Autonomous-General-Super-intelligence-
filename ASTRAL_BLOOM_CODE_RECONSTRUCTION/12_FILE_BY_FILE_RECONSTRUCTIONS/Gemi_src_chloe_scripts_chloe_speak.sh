"""Reconstruction record: Gemi/src/chloe/scripts/chloe_speak.sh."""
RECORD = {
 "source_path":"Gemi/src/chloe/scripts/chloe_speak.sh","source_blob_sha":"342ef9a0604bfc9ecf02d275f8230eba7921cbb0","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "runtime":"Termux sh script",
 "behaviour":"Takes joined command-line arguments or stdin as text; invokes termux-tts-speak; retries once after a one-second delay for nonzero exit codes other than 130.",
 "relationships":["Used by ChloeLLMEngine.speak and by other shell/Python bridge scripts.","SovereignBridge references a different path (Gemi/chloe_speak.sh), while this source is under Gemi/src/chloe/scripts/chloe_speak.sh."],
 "source_observations":["VOICE, PITCH and SPEED variables are declared but not passed to termux-tts-speak.","Retry repeats the entire text if the first invocation reports failure; it does not track partial speech progress.","No queue, cancellation protocol or duplicate suppression is implemented."],
 "unresolved_questions":["Is the root-level Gemi/chloe_speak.sh a separate script or a stale path reference?","Which Termux TTS voice configuration is intended?"],
 "purpose":"Capture the actual speech-output shell wrapper and its retry behaviour."
}