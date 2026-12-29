"""Source-grounded reconstruction record for Gemi/core/astral_kernel.py."""
RECORD = {
 "source_path":"Gemi/core/astral_kernel.py",
 "source_blob_sha":"369002ed538426b61f51c0617c09c217cda72027",
 "source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model",
 "evidence_status":"partially_verified",
 "executable":False,
 "class":"AstralKernel",
 "declared_architecture":{"spaces":464,"stem_spaces":112,"base_spaces":208,"conscious_spaces":144,"max_context":1000000,"response_reserve":2048,"context_window_maxlen":20},
 "subsystems":["SubstrateFoundation","seven cognitive cluster processors","SQLite qualia persistence","Markdown conversation logging","Termux battery monitoring","CHLOE.md identity-state update","conversation-summary tail synchronisation"],
 "persistence":{"database":"Gemi/vault/astral_bloom_state.db","table":"qualias(id,timestamp,role,content,state_key)","default_state_key":"464_STABLE"},
 "external_dependencies":["termux-battery-status command","SQLite","filesystem paths under /data/data/com.termux/files/home/Project-Astral-Bloom","core.substrate.logic_foundation","core.clusters.*"],
 "observed_methods":["_init_db","log","save_qualia","_log_to_markdown","get_context_summary","generate_sequential_momentum","calculate_token_budget","execute_cognitive_pipeline","check_system_state","_update_architecture_state","sync_conversation_summary"],
 "source_observations":[
  "Module-level ASTRAL_ENGINE = AstralKernel() causes construction and filesystem/database side effects on import.",
  "The context deque retains at most 20 entries; get_context_summary defaults to the latest 15.",
  "calculate_token_budget estimates input tokens as input_chars // 4 and floors available budget at 512; it is a heuristic, not tokenizer measurement.",
  "execute_cognitive_pipeline calls each cluster's process(context, momentum) sequentially in list order.",
  "check_system_state depends on Termux-specific battery command and logs exceptions rather than propagating them.",
  "The battery alert path writes SYSTEM_ALERT_FILE but does not ensure its parent directory exists at that point.",
  "_update_architecture_state rewrites lines containing 'Identity State:' only if CHLOE_MD exists.",
  "sync_conversation_summary builds a shell command with fixed paths and invokes subprocess.run(shell=True)."
 ],
 "potential_risks_or_gaps":[
  "The configured path constants are device-specific and may not exist outside the original Termux environment.",
  "The million-token context value is a configured ceiling, not evidence that a model supports that context length.",
  "The '7GB RAM Snapdragon' docstring is a stated target, not a benchmark.",
  "Broad exception handling can hide operational failures behind log messages.",
  "The import-time global engine may make tests and tooling perform unintended I/O."
 ],
 "relationships":["Imports SubstrateFoundation, AdaptiveState and SequentialKeyLayering from core.substrate.logic_foundation.","Imports seven processing clusters from core.clusters.","Uses CHLOE.md as a file updated by the hardware-state path; this is an implementation linkage, not proof that Chloe is an independent running AI."],
 "unresolved_questions":["Inspect all imported substrate and cluster implementations to establish their actual transformations.","Verify path availability, database schema migration behaviour and Termux command behaviour in a controlled environment.","Compare this kernel's declared 464-space constants with the separate numerical index and other architecture specifications."],
 "purpose":"Capture the kernel's implemented orchestration, persistence and system integration while flagging unverified runtime assumptions."
}
