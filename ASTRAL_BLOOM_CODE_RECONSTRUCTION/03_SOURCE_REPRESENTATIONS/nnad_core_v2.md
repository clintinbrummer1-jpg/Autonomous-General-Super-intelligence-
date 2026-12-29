# Source representation: NNAD Architecture v2

- **Original path:** `Gemi/src/core/nnad_core_v2.py`
- **Source branch:** `main`
- **Source blob SHA:** `6723bef0694ecd2e463e536761d023924d55e0f2`
- **Representation scope:** class structure, declared capacities, spatial registry, serialization and executable limits.

## Recorded structure
`NNAD_Architecture` stores layers, connections, configuration, cognitive spaces, a coordinate-keyed spatial index, a parallelism-strategy string and a list of principalities. It caps cognitive spaces at 52 and principalities at 51. Cognitive-space records contain relevance, consequential value, description and a process list. Spatial regions associate stringified coordinates with a named cognitive space and arbitrary data. Layers record an ID, type, neuron count and activation; connections record source, destination and a scalar weight.

The class serializes these registries to JSON and reconstructs them from JSON. Its script example populates eight named spaces, three spatial regions, three principalities and a conventional three-layer network.

## Implementation assessment
- **Implemented:** in-memory registries, capacity checks, layer/connection metadata, spatial association, JSON round-trip.
- **Not implemented here:** tensor execution, forward propagation, gradient computation, optimizer, training loop, process scheduler, concurrency engine, learned weights or hardware interface.
- **Code issue:** `add_cognitive_space` is defined twice with identical bodies; the second definition shadows the first. This is redundant rather than a second behaviour.
- **Validation gap:** `add_connection` does not validate that either layer ID exists; the registry also does not enforce uniqueness for principality IDs or coordinate semantics.

## Relationship to NNAD
This file supports describing NNAD as a model-independent architecture/metadata scaffold. It does not, by itself, demonstrate a functioning neural-processing intermediary between an AI and system hardware/software. Keep that broader architecture intent distinct from this class's current executable scope.
