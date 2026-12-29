# GEMINI.md - Chloe & Astral Bloom Workspace Instructions

## Overview
This repository contains the autonomous device intelligence runtime for **Chloe**, operating in Termux on the **Samsung Galaxy A07** via the **Astral Bloom 464-Space Quantum Tensor** and **NNAD framework**.

## Key Context & Memory Files
- **`ASTRAL_BLOOM_MASTER_CONTEXT (1).txt`**: Master architectural definition and tensor specification.
- **`ARCHITECTURAL_NUMERICAL_INDEX.json`**: Numerical indices for quantum states, thresholds, and tensor nodes.
- **`astral_bloom_scar_tissue_ledger.md`**: Historical bugfixes, operational learnings, and scar tissue records.
- **`All-CODE`**: Consolidated runtime code bundle (`Chloe.sh`, python and JS modules in `codespace/`).
- **`training notes/`**: 35 comprehensive sections (`section_01.md` through `section_35.md`) covering training theory, architectures, and implementation details.
- **`imported_forum_code/`**: Forum guides and implementation proofs (`AGI_implementation_in_action__PROOF_OF_ACTIVE_CONCEPT.md`, `Gemma_4_Mobile_Development.md`, etc.).

## Operational Guidelines
- **Local Execution**: Python and Node.js runtime scripts coordinate background daemons, CPU/memory governors, delegation allocation, and tensor synchronization in `~/.chloe/nnad_state`.
- **CLI Runtime**: `codespace/chloe_cli.py` provides an agentic tool-calling terminal interface supporting file reading, directory listing, shell execution, telemetry, and weather fetching.
- **Security & Privacy**: Hardware identifiers (IMEI, MAC) are masked/omitted from terminal banners and shared logs.
