# Batch 010 — cognitive kernel, cluster and build-layer audit

**Source baseline:** main (individual blob identities recorded in each representation)  
**Working branch:** astral-bloom-code-reconstruction  
**Scope:** base cluster interface, four runtime cluster placeholders, three architectural build modules, both cognitive engine variants, cognitive kernel and architectural base types.

## Source representations added

1. cognitive_cluster_base.md — Gemi/core/clusters/base_cluster.py
2. memory_reasoning_cluster.md — Gemi/core/clusters/memory_reasoning.py
3. dissonance_reasoning_cluster.md — Gemi/core/clusters/dissonance_reasoning.py
4. sub_observer_feedback_cluster.md — Gemi/core/clusters/sub_observer_feedback.py
5. temporal_buffer_cluster.md — Gemi/core/clusters/temporal_buffer.py
6. stem_build_range.md — Gemi/core/architecture/builds/stem_build.py
7. base_build_range.md — Gemi/core/architecture/builds/base_build.py
8. conscious_build_range.md — Gemi/core/architecture/builds/conscious_build.py
9. cognitive_engine_464.md — Gemi/core/cognitive_engine.py
10. cognitive_engine_v2_416.md — Gemi/core/cognitive_engine_v2.py
11. cognitive_kernel_pipeline.md — Gemi/core/cognitive_kernel.py
12. architectural_base_types.md — Gemi/core/architecture/base_types.py

## Findings

### 1. Cluster names overstate implemented behaviour

The base CognitiveCluster.process method changes a state label and returns the input context unchanged. The inspected MemoryReasoningContextCluster, DissonanceReasoningCluster, TemporalBufferCluster and SubObserverFeedbackCluster do the same with more specific state labels. Their comments describe intended vault retrieval, dissonance resolution, temporal buffering and PICF-DAL feedback, but the methods implement none of those operations.

Kernel pipeline implication: execute_cognitive_pipeline is a real sequential method-dispatch loop, but the four inspected stages are pass-through stages. The pipeline's actual transformation depends on the other three cluster implementations and their call dependencies; the existence of seven cluster objects does not establish seven substantive reasoning functions.

### 2. Build modules construct metadata, not runtime dispatch

The three build classes construct 464 total IDs using a 1-based partition:
- Stem: 1–112 (56 logical + 56 temporal).
- Base: 113–320 (104 logical + 104 temporal).
- Conscious: 321–464 (72 logical + 72 temporal).

Their ProcessCluster objects store names and two-endpoint ranges. The build modules do not bind these range objects to the seven cluster instances created by Kernel/AstralKernel, and no execution loop is defined in ProcessCluster.

### 3. Four incompatible architectural descriptions remain distinct

- Build modules: 464 IDs, partitioned 112 + 208 + 144, 1-based.
- CognitiveKernel: declares 464 = 208 core + 208 temporal + 48 auxiliary.
- CognitiveEngine: 464 objects indexed 0–463, typed 112 + 208 + 144.
- CognitiveEngine V2: 416 objects indexed 0–415, partitioned 120 + 160 + 136.

These are not safely interchangeable. A canonical map must specify whether auxiliary spaces are included in the 464 count, whether temporal spaces are included in each level, and how 0-based engine IDs map to 1-based build IDs.

### 4. CognitiveEngine 464 is parallel hash aggregation

Each of 464 space objects runs the same SHA-256-derived scalar calculation on the same seed key. Eight worker threads execute tasks; this is parallel repeated hashing, not 464 distinct cognitive operations or evidence of 464 physical cores. The aggregate is reduced to an MD5-derived key. A time-derived qualia label is exported to a single JSON file without atomic write or lock protection.

### 5. CognitiveEngine V2 is a separate asynchronous simulation

The 416-space variant adds the current wall-clock time to each input before hashing, so results vary across runs. It gathers tasks in creation order, then hashes only the final ten keys in that ordered list. The 5 ms sleep simulates progress; it is not computational work. The local-model subprocess wrapper passes a literal tilde path, which is not shell-expanded when subprocess receives an argv list.

### 6. QuantumGate is not a security or cryptographic gate

validate_key accepts either the expected key prefix or any string containing the substring weighted. It does not check the is_open field. This is a permissive routing predicate, not authentication, message integrity, schema validation or target binding. ProcessCluster is a metadata container, not an executor.

## Updated runtime interpretation

```text
Kernel / AstralKernel
  -> constructs seven cluster objects
  -> sequentially calls cluster.process(context, momentum)
       -> several inspected stages only set active_state
       -> those stages return context unchanged

StemBuild / BaseBuild / ConsciousBuild
  -> construct CognitiveSpace and ProcessCluster metadata
  -> no demonstrated binding from build ranges to Kernel clusters

CognitiveEngine (464)
  -> 464 repeated hash tasks -> scalar sum -> derived key -> JSON overwrite

CognitiveEngine V2 (416)
  -> 416 time-dependent hash tasks -> final ten ordered keys -> derived digest
```

This diagram shows separate code paths, not one unified running system.

## Integration contracts now required

1. **Space identity:** versioned canonical ID registry; explicit external ID base; bijective mapping tests; reject unknown IDs.
2. **Build-to-cluster binding:** typed range definitions and explicit dispatch registry; no implicit reliance on display names.
3. **Cluster contract:** typed input/output envelope, declared side effects, state transitions, errors, cancellation and idempotency.
4. **Sequential key:** five semantic fields remain distinct from an integrity digest; bind target ID, schema version and source sequence.
5. **Temporal state:** one owner, durable storage, ordering, expiry and restart recovery.
6. **Anchor/feedback:** stable anchor ID, provenance, path association and explicit FeedbackEngine adapter.
7. **Execution evidence:** tests must prove actual cluster transformations, not merely object construction or state-label changes.

## Proposed acceptance tests

- Assert build IDs are unique, contiguous and map exactly to the intended external ID range.
- Assert all three build ranges cover 1–464 exactly once and no engine index silently maps to zero.
- Assert 416 and 464 engines are explicitly separate profiles unless a documented adapter maps them.
- Assert each cluster's contract test verifies output semantics, not only that process() returns.
- Assert an unrecognized or wrong-target key is rejected even if it contains the word weighted.
- Assert pipeline execution records stage inputs/outputs and fails closed on an invalid stage result.
- Assert deterministic mode produces repeatable outputs independent of task completion order.
- Assert temporal state survives restart and concurrent updates without lost writes.
- Assert local-model invocation resolves/validates the executable path and constrains subprocess options.

## Safety and evidence statement

Source inspection only. No model was launched, no subprocess was executed, no vault was opened or migrated, and no device operation was performed. These records do not establish end-to-end NNAD, PICF-DAL, Chloe or quantum-hardware integration.