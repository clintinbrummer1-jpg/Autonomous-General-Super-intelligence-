"""Reconstruction record: Gemi/src/chloe/core/unified_scheduler.py."""
RECORD = {
 "source_path":"Gemi/src/chloe/core/unified_scheduler.py","source_blob_sha":"d36660cf495f6a76ee00daaf0fc0bcdc891dae9b","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "class":"UnifiedAutonomyScheduler","components":["ChloeLLMEngine","ChloePerception","UnifiedMatrix","chloe_os.check_system_health","chloe_reminders.check_and_trigger"],
 "loop":{"sleep_seconds":2,"system_health":"each loop iteration","reminders":"every 5 ticks (~10s)","perception":"every 30 ticks (~60s)"},
 "input_flow":"Reads data/memories/user_input.txt; compares to last_input; generates response; processes tool commands; speaks and logs interaction; clears input file.",
 "dependencies":["src.chloe.core.chloe_os","src.chloe.core.chloe_perception","src.chloe.core.chloe_llm_engine","src.chloe.core.chloe_reminders","core.architecture.unified_matrix"],
 "relationships":["Separate runtime path from src/chloe/core/chloe_cli.py, which calls AstralBloomCore and a localhost llama.cpp-compatible HTTP endpoint.","ChloeLLMEngine loads LiteRT or Transformers models directly.","check_system_health itself calls ChloePerception.run; scheduler also calls perception.run on the 60-second tick."],
 "source_observations":["Perception is therefore run from check_system_health on every 2-second scheduler tick, plus the explicit 60-second call; the comments' intended frequency does not match actual call graph.","The scheduler does not use UnifiedMatrix after constructing it in the shown code.","The input-file last_input comparison prevents repeat processing of identical consecutive input but does not provide a message queue or durable acknowledgement.","Broad exception handling logs input errors and continues; reminder exceptions are silently discarded.","No shutdown signal beyond KeyboardInterrupt is implemented."],
 "unresolved_questions":["Is this scheduler intended to replace chloe_cli.py or run alongside it?","Which component owns the input file and prevents two consumers from reading it?"],
 "purpose":"Document the autonomous polling runtime and identify duplicated perception work and competing inference entry points."
}