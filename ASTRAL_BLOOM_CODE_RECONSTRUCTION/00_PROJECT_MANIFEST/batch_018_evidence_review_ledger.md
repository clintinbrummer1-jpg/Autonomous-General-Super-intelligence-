# Batch 018 — Evidence review ledger

Adds an isolated append-only SQLite ledger for recording assessments of candidate claims, including verdict, rationale, assessor type and evidence references. Supported verdicts require evidence references; idempotency keys prevent conflicting duplicate submissions. The ledger records assessments but does not decide truth or train model parameters. Its combined CI run completed successfully on Python 3.11; see run 52553111563.
