"""Reconstruction record: Gemi/core/picf_dal/feedback_engine.py."""
RECORD = {
 "source_path":"Gemi/core/picf_dal/feedback_engine.py","source_blob_sha":"be04fc08e76df86e7c9e45ab528c7eb7fa825d1d","source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model","evidence_status":"verified_from_source","executable":False,
 "classes":{"PathRecord":"path identity, anchor, original intent, candidate, scalar weight, status, feedback count and timestamps","FeedbackEvent":"append-only event record with score, rationale, source and before/after weights","FeedbackEngine":"JSONL-backed in-memory path state with replay"},
 "update_rule":"w_next = clamp(w_current + learning_rate * score, 0, 1), score in [-1,1]",
 "methods":["register_path","apply_feedback","get_path","list_paths","_append","_replay"],
 "dependencies":["dataclasses","datetime","json","os","pathlib","threading","typing"],
 "relationships":["Added in the 2026-12-28 PICF-DAL feedback-foundation change.","Independent of existing NNAD_Architecture and CognitiveCluster classes; no adapter or runtime call site was found in the inspected source."],
 "source_observations":["Registration and feedback are appended to JSONL and fsync is called after each event.","The RLock is process-local; the implementation contract explicitly states it is not a multi-process database.","Pruning changes status but does not delete the path; later positive feedback can reactivate it.","The score changes a scalar path weight only; it does not update model parameters or candidate reasoning content.","Replay accepts repeated path_registered events by overwriting the same in-memory path ID rather than rejecting duplicate registrations in the ledger.","There is no file lock or transaction protocol across multiple FeedbackEngine processes."],
 "tests":"Seven standard-library unit tests cover registration, positive/negative feedback, reactivation, replay, invalid score/anchor and duplicate path registration in a single instance.",
 "unresolved_questions":["How is an evidence-based regression score produced?","How are path IDs mapped into NNAD spaces and connections?","What protects the ledger from concurrent writers or partial/corrupt writes?"],
 "purpose":"Record the first executable PICF-DAL feedback primitive and its exact bounded scalar update semantics."
}