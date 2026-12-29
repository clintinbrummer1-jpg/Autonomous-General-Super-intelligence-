# Proposed integration acceptance matrix — Astral Bloom / NNAD

**Status:** proposed tests only. No tests in this document are claimed to have been executed.

| ID | Boundary | Acceptance condition | Failure that must be rejected |
|---|---|---|---|
| ID-01 | Architecture profile | Every profile declares count, ID base and version | Missing or ambiguous ID base |
| ID-02 | Space mapping | IDs map bijectively within the declared profile | Duplicate, missing or out-of-range mapping |
| ID-03 | 416/464 separation | Profile mismatch requires an explicit adapter | Silent zero/one-based conversion |
| KEY-01 | Five-layer packet | All five semantic payloads round-trip independently | Missing layer or opaque digest substituted for layer values |
| KEY-02 | Integrity | Canonical digest verifies after serialization round-trip | Tampered field or unsupported digest version |
| KEY-03 | Target binding | Packet target belongs to the declared profile | Target/profile mismatch |
| TMP-01 | Temporal owner | One owner serializes updates for a state ID | Concurrent lost update |
| TMP-02 | Temporal durability | State survives restart and reconstructs event order | Missing event, revision rollback or corrupted state |
| TMP-03 | Temporal expiry | Expiry/retention rules are deterministic and tested | Expired state silently re-enters active context |
| ANC-01 | Anchor provenance | Every anchor resolves to source packet and path | Orphan anchor or cross-lineage reference |
| ANC-02 | Anchor revision | Superseding anchor preserves prior revision | Silent overwrite or duplicate revision |
| FB-01 | Feedback adapter | Valid event reaches FeedbackEngine and returns persisted result | Text-only replacement treated as applied feedback |
| FB-02 | Feedback idempotency | Replayed idempotency key applies once | Duplicate weight update |
| FB-03 | Feedback range | Score and weight remain within declared bounds | NaN, infinity or out-of-range score |
| QUE-01 | Queue claim | Concurrent workers cannot claim same dispatch simultaneously | Duplicate active claim |
| QUE-02 | Queue acknowledgement | Work acknowledged only after durable outcome | Lost work after early acknowledgement |
| QUE-03 | Queue retry | Retries are bounded, delayed and observable | Infinite retry or busy loop |
| CL-01 | Cluster semantics | Each cluster has an operation-specific test asserting output | State label changes but output is falsely reported as transformed |
| CL-02 | Cluster provenance | Output identifies input packet and transformation version | Untraceable output |
| CL-03 | Cluster cancellation | Timeout/cancel produces a terminal, auditable outcome | Orphan worker or unbounded execution |
| GATE-01 | Gate validation | Target-specific typed packet passes schema and integrity checks | Arbitrary substring such as weighted bypasses validation |
| ORCH-01 | Startup | Explicit entry point starts exactly one orchestrator lifecycle | Worker silently never starts or starts twice |
| ORCH-02 | Shutdown | Workers stop within deadline and release resources | Daemon thread continues processing after shutdown |
| SEC-01 | File access | Canonical resolved path remains inside allowed root | Traversal, symlink escape or arbitrary path |
| SEC-02 | Device action | Sensitive operation requires allowlist and explicit confirmation | Unconfirmed SMS/call/settings/file mutation |
| DET-01 | Determinism | Deterministic profile yields same result across process runs | Python hash randomization changes routing |
| OBS-01 | Evidence | Logs distinguish attempted, accepted, completed and failed work | Method invocation logged as successful execution |

## Minimum release gates

A proposed integration should not be considered ready until:
1. ID-01 through ID-03 pass for every supported architecture profile.
2. KEY-01 through KEY-03 and GATE-01 pass.
3. TMP-01 and TMP-02 pass under concurrent update and restart tests.
4. ANC-01, FB-01 and FB-02 pass with persisted records.
5. QUE-01 through QUE-03 and CL-01 pass.
6. SEC-01 and SEC-02 pass before any hardware or file-control feature is enabled.
7. Tests record the exact code revision and profile/schema versions.

## Evidence discipline

A passing unit test establishes only the tested function's behaviour in its test environment. End-to-end claims require integration tests over the actual connected components and a recorded runtime environment. A test fixture or mock does not establish hardware integration, model training, quantum computation or production deployment.