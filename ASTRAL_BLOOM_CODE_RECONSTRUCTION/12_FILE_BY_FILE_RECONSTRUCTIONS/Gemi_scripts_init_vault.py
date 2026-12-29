"""Reconstruction record: Gemi/scripts/init_vault.py."""
RECORD = {
 "source_path":"Gemi/scripts/init_vault.py","source_blob_sha":"3963e165f524eb74685df80b065b7c06c1f9",
 "source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "function":"init_vault",
 "schema":{"state_vaults":["space_id INTEGER PRIMARY KEY","space_name TEXT","content TEXT","last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP"],"memories":["id INTEGER PRIMARY KEY AUTOINCREMENT","source_file TEXT","content TEXT","space_context INTEGER","timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP"]},
 "dependencies":["sqlite3","os (imported but unused)"],
 "relationships":["Creates memories table queried by chloe_cli.py.","Creates state_vaults table described as a 416-space state vault.","AstralKernel separately creates a qualias table in the same database file."],
 "source_observations":["Uses relative path vault/astral_bloom_state.db; correct location depends on current working directory.","Does not create the vault directory before connecting.","The schema supports memory retrieval from chloe_cli.py but the kernel's qualias table is a separate data model."],
 "unresolved_questions":["Is state_vaults populated by any writer?","Are the 416-space references historical while the active architecture uses 464?"],
 "purpose":"Capture the database initialization schema and its relation to the kernel's independent qualia table."
}