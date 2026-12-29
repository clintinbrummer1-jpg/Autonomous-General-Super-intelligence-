"""Reconstruction record: Gemi/src/chloe/core/chloe_comms.py."""
RECORD = {
 "source_path":"Gemi/src/chloe/core/chloe_comms.py","source_blob_sha":"4dc37def26a67b923a88b13ed3e856f84a1a8ede","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "functions":["send_notification","send_sms","make_call","add_calendar_event","get_contacts","search_contact","open_app_settings"],
 "external_interfaces":["Termux notification","Termux SMS","Termux telephony call","Android calendar via ICS and termux-open","Termux contacts","package settings URI"],
 "dependencies":["subprocess","sys","urllib.parse (imported but unused)","json","os","datetime"],
 "relationships":["Called by ChloeLLMEngine.process_tools for SMS, CALL, CALENDAR and NOTIFY response commands.","Also called by ChloeBrain for keyword-routed user commands."],
 "source_observations":["SMS, phone calls and notifications are executed directly through Termux APIs.","The command-line interface checks only argument count; it does not validate recipient format, obtain confirmation or apply a recipient allowlist.","Calendar summary and description are inserted into ICS fields without escaping ICS control characters/newlines.","Subprocess return codes are not checked in send_notification, send_sms, make_call or calendar launch."],
 "security_review_required":True,
 "purpose":"Document the concrete communication/tool adapter and its privileged device actions."
}