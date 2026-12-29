# Proposed canonical integration contracts — NNAD / Astral Bloom

**Document type:** proposed architecture contract; not an existing implementation  
**Evidence basis:** source audits in batches 001–011  
**Scope:** typed boundaries among key generation, space routing, temporal state, Anchor Posts, PICF-DAL feedback and cluster execution.

## 1. Design rules

1. Keep NNAD as the model-independent processing/integration layer; keep Chloe as the AI intelligence/orchestration layer. Do not merge their responsibilities.
2. Keep architectural intent, source-level implementation and validated runtime behaviour as separate evidence classes.
3. Do not infer a mapping between 416 and 464 profiles. Require a named, versioned architecture profile.
4. Keep the five semantic key layers as structured data. A digest is an identifier/integrity value, not a substitute for those fields.
5. Give temporal state and anchor records explicit owners and persistence semantics.
6. Make cluster dispatch typed and observable; state labels alone do not count as execution.
7. Reject invalid IDs, malformed packets and mismatched targets by default.

## 2. Architecture profile and space identity

Proposed type:

```text
ArchitectureProfile {
  profile_id: string
  schema_version: integer
  declared_space_count: integer
  external_id_base: 0 | 1
  valid_external_ids: [integer]
  mapping_version: string
}
SpaceAddress {
  profile_id: string
  external_space_id: integer
  internal_space_id: integer
  space_kind: logical | temporal | auxiliary
  build: stem | base | conscious | auxiliary
}
```

Rules:
- A profile must explicitly declare whether its external IDs are zero-based or one-based.
- A 464 profile may define external IDs 1–464; a 416 profile may define 0–415. These are separate profiles until a mapping is specified.
- A conversion must be an explicit adapter with a version and tests; never silently add or subtract one.
- Unknown IDs, profile mismatch, duplicate mappings and out-of-range IDs are hard errors.
- The existing 112/208/144, 208/208/48 and 120/160/136 declarations remain separate historical/source profiles. This proposal does not choose one as canonical.

## 3. Five-layer sequential packet

The five semantic layers are represented independently:

```text
SequentialPacket {
  schema_version: integer
  packet_id: string
  sequence_id: string
  profile_id: string
  target_space_id: integer
  data_value_transfer: LayerPayload
  progressional_state: LayerPayload
  formulation_path: LayerPayload
  contextual_rebuild: LayerPayload
  response: LayerPayload
  created_at: timestamp
  parent_packet_id: string | null
  integrity_digest: string
}
LayerPayload {
  value: structured_data
  provenance: Provenance
  revision: integer
}
```

Contract:
- Each layer has its own payload and provenance. Do not collapse all five semantic layers into one opaque SHA digest.
- The integrity digest is calculated over a canonical serialization of the complete packet excluding the digest field itself.
- Digest algorithm and canonical serialization version must be declared in schema metadata.
- The target space is bound to the architecture profile and validated before dispatch.
- Packet identity and sequence identity are distinct: packet ID identifies a record; sequence ID identifies its position/lineage.
- A packet is immutable after acceptance. A transformation emits a new packet with parent_packet_id set.

## 4. Temporal state contract

```text
TemporalState {
  state_id: string
  profile_id: string
  sequence_id: string
  current_packet_id: string
  prior_packet_ids: [string]
  state_revision: integer
  created_at: timestamp
  updated_at: timestamp
  expires_at: timestamp | null
  owner_id: string
}
```

Rules:
- One service/component owns writes for a given state_id.
- Updates use compare-and-swap or transactional revision checks to prevent lost updates.
- State transitions are append-auditable; a current-state view may be materialized from the event history.
- Restart recovery, retention, expiry and conflict behaviour must be specified.
- Temporal reconstruction must return a typed packet/state, not infer semantics from the number of dictionary fields.

## 5. Anchor Post contract

```text
AnchorRecord {
  anchor_id: string
  anchor_type: string
  profile_id: string
  source_packet_id: string
  sequence_id: string
  formulation_path_id: string
  anchor_value: structured_data
  provenance: Provenance
  confidence: number | null
  revision: integer
  created_at: timestamp
  supersedes_anchor_id: string | null
}
Provenance {
  source_component: string
  source_record_id: string
  source_timestamp: timestamp
  transformation_id: string | null
}
```

Rules:
- An anchor is a versioned, retrievable record, not merely a time-derived random-looking label.
- Anchors must retain provenance to the source packet and formulation path.
- Revisions supersede rather than silently overwrite earlier anchors.
- Anchor retrieval must support exact ID lookup and filtered lookup by sequence/path/profile.
- Anchor IDs used by PICF-DAL must resolve to an existing anchor or be rejected.

## 6. Feedback contract and PICF-DAL adapter

```text
FeedbackEvent {
  feedback_id: string
  anchor_id: string
  formulation_path_id: string
  source_packet_id: string
  score: number
  feedback_kind: positive | negative | corrective | neutral
  rationale: structured_data | null
  created_at: timestamp
  idempotency_key: string
}
FeedbackResult {
  feedback_id: string
  prior_weight: number
  applied_weight: number
  path_status: active | pruned
  ledger_revision: integer
}
```

Rules:
- The adapter validates that anchor, path and packet references exist and belong to the same profile/lineage.
- Score range and weight-update rule must be versioned. For the currently inspected FeedbackEngine, score is [-1,1] and scalar weight update is clamp(w + learning_rate × score, 0, 1); this changes a path weight, not model parameters.
- The adapter calls the FeedbackEngine explicitly and records its result. It must not use string replacement as a proxy for feedback.
- Duplicate idempotency keys must not apply the same feedback twice.
- Feedback events preserve history; pruning/reactivation is represented as state transitions.

## 7. Queue and dispatch contract

```text
DispatchEnvelope {
  dispatch_id: string
  idempotency_key: string
  packet_id: string
  profile_id: string
  target_space_id: integer
  attempt: integer
  created_at: timestamp
  deadline_at: timestamp | null
}
DispatchOutcome {
  dispatch_id: string
  status: accepted | completed | retryable_failure | permanent_failure
  output_packet_id: string | null
  error_code: string | null
  completed_at: timestamp | null
}
```

Required behaviour:
- Atomic enqueue and claim.
- Lease/visibility timeout for claimed work.
- Acknowledge only after durable outcome recording.
- Bounded retries with backoff and a dead-letter state.
- Idempotent handling of duplicate dispatch IDs.
- Explicit cancellation and shutdown semantics.
- No busy loop when the queue is empty or a dispatch remains pending.

## 8. Cluster interface

A cluster receives a validated DispatchEnvelope, SequentialPacket and declared dependencies. It returns a typed result packet and DispatchOutcome. Each cluster declares:
- input schema and output schema;
- side effects and required permissions;
- deterministic or nondeterministic behaviour;
- state transition model;
- retry safety/idempotency;
- timeout/cancellation behaviour;
- provenance fields written.

A cluster that intentionally performs no transformation must return an explicit pass-through status. It must not advertise that it has performed memory retrieval, reasoning, pruning or feedback unless the corresponding operation and evidence exist.

## 9. Security boundary

- Treat key digests as integrity checks, not authentication.
- Never authorize a key solely because it contains a substring such as weighted.
- Validate target/profile binding before dispatch.
- Keep hardware/file operations behind explicit capability allowlists, path containment and user confirmation.
- Do not place raw secrets in packets, logs, provenance or reconstruction records.

## 10. Implementation status

Everything in this document is a proposal. The inspected repository does not currently implement these complete contracts. The next step is to turn the acceptance matrix into isolated unit and integration tests, then implement adapters incrementally without changing the original main branch.