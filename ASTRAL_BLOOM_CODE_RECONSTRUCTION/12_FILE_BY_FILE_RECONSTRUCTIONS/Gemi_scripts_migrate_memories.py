"""Reconstruction record: Gemi/scripts/migrate_memories.py."""
RECORD = {
 "source_path":"Gemi/scripts/migrate_memories.py","source_blob_sha":"4226141d6bffb9b60355663a4206f4598e27e252","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "function":"migrate_memories",
 "behaviour":"Checks vault and memories table; deletes all existing memories rows; walks data/memories recursively; reads UTF-8 files and inserts each as a memory with space_context=0; commits every 1000 records and at end.",
 "dependencies":["sqlite3","os","sys"],
 "relationships":["Populates the memories table created by init_vault.py and queried by chloe_cli.py."],
 "source_observations":["The script unconditionally deletes all existing memories before import; rerunning it replaces the current contents rather than performing an incremental migration.","It reads every file under data/memories, including nested directories, and attempts UTF-8 decoding.","Binary or non-UTF-8 files are skipped; other exceptions are counted and printed.","Every imported record receives space_context=0; no actual mapping to a 416- or 464-space ID is performed."],
 "operational_risk":"Destructive migration step: existing memories rows are deleted before import. This script should not be run against a live vault without backup and explicit approval.",
 "purpose":"Document the memory migration process and its destructive replacement semantics."
}