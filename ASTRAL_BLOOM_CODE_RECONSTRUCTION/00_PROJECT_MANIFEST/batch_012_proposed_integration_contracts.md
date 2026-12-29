# Batch 012 — proposed canonical interfaces and acceptance gates

**Type:** design proposal derived from source audits; not an implementation  
**Working branch:** astral-bloom-code-reconstruction

## Deliverables

- canonical_integration_contracts_proposal.md
- integration_acceptance_test_matrix_proposal.md

## Why this batch exists

Batches 001–011 established repeated architectural variants and missing integration boundaries. Before changing runtime code, the reconstruction needs explicit contracts that can be implemented and tested without silently erasing those differences.

## Contract domains

The proposed interface set covers:
1. Architecture profile and space identity, including explicit ID base and profile version.
2. Five-layer sequential packet, keeping the semantic layers distinct from a digest.
3. Temporal state ownership, revisions, persistence and recovery.
4. Anchor Post identity, provenance, lineage and superseding revisions.
5. PICF-DAL feedback events and a typed adapter to the existing scalar path-weight FeedbackEngine.
6. Atomic dispatch queue, acknowledgement, idempotency and bounded retries.
7. Typed cluster input/output, declared side effects and execution evidence.
8. Security boundaries for gates, files and device operations.

## Non-negotiable unresolved design choice

The contract does not select one canonical architecture count. The 464-space build partition, the 208+208+48 kernel declaration and the separate 416-space engine remain distinct profiles. A versioned mapping must be proposed and tested before any adapter converts between them.

## Implementation sequence proposed

1. Implement profile registry and ID mapping tests.
2. Implement typed sequential packet and canonical digest.
3. Implement temporal state owner and durable store.
4. Implement anchor registry and provenance.
5. Implement FeedbackEngine adapter with idempotency.
6. Implement dispatch queue and typed cluster runner.
7. Replace pass-through cluster placeholders one at a time, with operation-specific tests.
8. Add orchestrator lifecycle, security gates and end-to-end integration tests.

## Status and safety

These are proposed schemas and acceptance conditions, not existing repository behaviour. No source runtime was modified; no model, subprocess, device action, database migration or training process was executed.