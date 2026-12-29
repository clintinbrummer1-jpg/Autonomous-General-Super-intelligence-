# Gemma 4 Edge Deployment Manifesto: Solving the “Color,” “Score,” and Memory Jams

## Overview
Deploying **Gemma 4 (E2B/E4B)** and **Gemma 3 Nano** on edge hardware (specifically ARMv8/Android via Termux) reveals several systemic regressions not found in server-side testing. Below is the definitive ledger of errors and fixes submitted to the community.

### 1. The “Color” Bug (Tokenizer Placeholder Leak)
- **The Error:** Output becomes a “rainbow” of corrupted symbols or raw tags like `<|image|>` or `<|audio|>`.
- **The Fault:** The `Gemma4Tokenizer` was released without the `FORBIDDEN_TOKENS` tuple defined. The sampler accidentally “hallucinates” multimodal placeholders during text-only generation.
- **The Fix:** Manually inject `FORBIDDEN_TOKENS` to mask image/audio/thinking tags.
- **Repository:** `google-deepmind/gemma`

### 2. The “Score” Error (LiteRT Engine Crash)
- **The Error:** `litert_compiled_model_executor.cc:1925 - Failed to create engine`. Performance (Score) drops to 0.00 t/s.
- **The Fault:** Mobile NPU/GPU delegates fail to compile the new **iSWA (Interleaved Sparse-Dense Attention)** tensor shapes in Gemma 4.
- **The Fix:** Force the **XNNPACK CPU Delegate** as a mandatory fallback.
- **Repository:** `google-ai-edge/litert-lm`

### 3. The “Denture” Mismatch (PyTorch Weight Extraction)
- **The Error:** `AttributeError` or `KeyError` when loading Safetensors.
- **The Fault:** Gemma 4’s multimodal backbone nests text layers under a `language_model` namespace, which breaks standard text-only extraction scripts.
- **The Fix:** Implement a recursive state-dict mapper that prepends `language_model.` to keys during the load process.
- **Repository:** `google/gemma_pytorch`

### 4. The “Double BOS” Logic Failure (Ollama/Templates)
- **The Error:** The model becomes repetitive, “stupid,” or loops indefinitely on a single word.
- **The Fault:** Redundant tokens. Gemma 4 is hyper-sensitive to prompt structure; Ollama often adds a BOS while the GGUF template already has one.
- **The Fix:** Strip the BOS from the Modelfile template and force-set token IDs **48-51** (Agentic Delimiters) to CONTROL types.
- **Repository:** `ollama/ollama`

### 5. Hardware & Build “Jams” (cmake/Termux)
- **The “Killed” Error:** The process terminates mid-generation or mid-build due to Android’s Low Memory Killer.
- **The Fixes:**
  - **cmake:** Enforce `-j1` threading via Ninja to prevent RAM spikes during compilation.
  - **NEON:** Use `-DGGML_SME=OFF` to maintain compatibility with older ARMv8 kernels while keeping SIMD optimization.
  - **RAM Swapping:** Configure `vm.swappiness=100` and implement a **6GB physical swap file** in the Termux home directory to support the **464-space** architecture.

---

## Technical Formalization of the 208-Space Architecture

1. **The Global Manifold ($\mathcal{M}$) and Space Distribution**
   - Partitioned into $N = 208$ discrete functional subspaces $S_n$.
   - **Parallelism Through Consequence:** Governed by an algorithmic key $\kappa$ that acts as a pointer to the next process sequence without moving bulk data.

2. **Three-Tier Functional Hierarchy**
   - **Stem Build (Spaces 1–69):** Signal transduction and raw feature extraction.
   - **Base Build (Spaces 70–139):** Contextual mapping and Memory-Reasoning Cycle.
   - **Conscious Build (Spaces 140–208):** Self-observation and metadata surveillance.

**Clintin Brummer**  
*Google AI Trusted Tester | Google Cloud & Maps Innovator*  
*Project Astral Bloom / Syndicate 7*
