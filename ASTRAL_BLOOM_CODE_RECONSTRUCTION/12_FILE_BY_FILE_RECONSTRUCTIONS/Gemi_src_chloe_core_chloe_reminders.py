"""Reconstruction record: Gemi/src/chloe/core/chloe_reminders.py."""
RECORD = {
 "source_path":"Gemi/src/chloe/core/chloe_reminders.py","source_blob_sha":"92d09fbe44aef336366a3bf18f7522e996c7bf3f","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "functions":["load_reminders","save_reminders","add_reminder","list_reminders","trigger_notification","check_and_trigger"],
 "storage":"JSON file at relative path data/memories/reminders.json",
 "relationships":["check_and_trigger is called by UnifiedAutonomyScheduler every five 2-second ticks (nominally about 10 seconds)."],
 "source_observations":["Reminder date/time comparison uses local datetime strings and lexical time comparison; expected time format is not validated.","A reminder is marked completed after trigger_notification returns, even if notification or speech failed because trigger_notification catches exceptions internally.","Speech uses relative path chloe_speak.sh, which does not match the inspected canonical script path under src/chloe/scripts.","Storage path depends on process working directory.","No locking protects concurrent reminder file updates."],
 "purpose":"Record JSON reminder scheduling and its notification/speech dispatch behaviour."
}