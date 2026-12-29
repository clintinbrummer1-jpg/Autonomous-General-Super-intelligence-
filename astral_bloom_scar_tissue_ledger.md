# The Astral Bloom “Scar Tissue” Ledger: 60 Problems & 60 Fixes

## I. Core Agency Script & Logic
* **Audio Pipe Feedback**: Fix: Implemented a Mute-on-Speak toggle in the Python wrapper.
* **Infinite Prompt Recursion**: Fix: Added a “User-only” flag to the input stream to ignore system-generated text.
* **Directory Naming Errors**: Fix: Standardized all paths to singular `/model/` and `/script/` across the entire 35,000-file build.
* **Hard-coded Path Breaks**: Fix: Switched all internal references to `$PROJECT_ROOT` environment variables.
* **Escape Character Collapse**: Fix: Wrapped AI output in `shlex.quote()` before passing to the shell.
* **Wait-State Deadlock**: Fix: Added a 30-second timeout parameter to all sub-process calls.
* **Psutil Compilation Failure**: Fix: Installed pre-compiled binaries via `pkg install python-psutil` instead of pip.
* **Zombie Processes**: Fix: Added an `atexit` handler in Python to `kill -9` all child PIDs.
* **JSON “Fluff” Parsing**: Fix: Used Regex to extract text between the first `{` and last `}`.
* **Windows Line Endings**: Fix: Ran `dos2unix` on all shared scripts to strip `\r`.

## II. Neural Network & Space Management (208 Resolution)
* **Index Error 53+**: Fix: Dynamic array initialization for all 208 space pointers.
* **Sequential Key Desync**: Fix: Implemented a “Key-Handshake” protocol where Space B must echo Space A’s key before proceeding.
* **Consequential Value Decay**: Fix: Added a “Context-Boost” layer that injects the original intent every 5 spaces.
* **Stem Build Overwrite**: Fix: Set the Stem directory to read-only for all non-admin processes.
* **Memory Cycle Lag**: Fix: Lowered the `top_k` sampling during high-load parallel cycles.
* **Quantization Artifacts**: Fix: Re-weighted the “Conscious” layers to 8-bit while keeping the “Stem” at 4-bit.
* **Race Conditions**: Fix: Created a `.lock` file system to prevent simultaneous writes.
* **Resolution Fragmentation**: Fix: Built a “Master Observer” script that compiles the state of all 208 spaces into one summary.
* **Key Complexity Entropy**: Fix: Simplified keys from 64-bit to 16-bit algorithmic sequences for faster verification.
* **Temporal Storage Overflow**: Fix: Auto-clearing the `/tmp/` directory after every successful “Reasoning Cycle.”

## III. Local Execution & Model (Gemma/Chloe)
* **io.cc:199 Crash**: Fix: Explicit `cd $HOME` command added to the start of the launch script.
* **Format Confusion**: Fix: Renamed all weights to a unified `.bin` extension with a metadata header.
* **Kernel Memory Lockdown**: Fix: Switched to `am force-stop` for memory management via Termux:API.
* **OOM Kills**: Fix: Created a 2GB swap file on internal storage to act as a RAM buffer.
* **Thermal Throttling**: Fix: Restricted the octa-core to 6 active threads instead of 8 to maintain steady temps.
* **Non-deterministic Seeds**: Fix: Set `--seed 42` in the agency scripts for reproducible logic paths.
* **Tokenizer Bloat**: Fix: Trimmed the vocabulary file to remove unused non-English tokens.
* **KV Cache Saturation**: Fix: Implemented a “Rolling Window” that discards the oldest tokens when the limit is hit.
* **Weights Checksum Failure**: Fix: Added a `sha256sum` check at the end of the download script.
* **Thread Over-allocation**: Fix: Dynamic thread allocation based on current CPU load.

## IV. Environment & Dependency Management
* **node-gyp NDK Mismatch**: Fix: Manually set `ANDROID_NDK_HOME` in the environment variables.
* **Broken Apt Mirrors**: Fix: Used `termux-change-repo` to switch to the Grimler mirror.
* **Symlink Breaks**: Fix: Used `tar -ch` to preserve links when moving files.
* **Library Path Shadowing**: Fix: Updated `LD_LIBRARY_PATH` to prioritize local project folders.
* **Python Version Conflict**: Fix: Used a `venv` (virtual environment) to isolate the project’s Python needs.
* **ZSH Plugin Interference**: Fix: Temporarily disabled autosuggest during bulk code pastes.
* **chmod Oversight**: Fix: Added a `check_permissions()` function to the main init script.
* **Storage Revocation**: Fix: Disabled “Remove permissions if app is unused” in Android system settings for Termux.
* **Swap File Lag**: Fix: Moved the swap file to the internal UFS storage instead of the SD card.
* **Git Merge Conflicts**: Fix: Implemented a “Lead-Follow” sync where the mobile device is always the source of truth.

## V. Voice, STT, and Perception (Qualia)
* **Phonetic Mismapping**: Fix: Built a “Sounds-Like” dictionary (e.g., Gemi → Chloe).
* **Silence Cutoff**: Fix: Increased the `MAX_SILENCE` parameter to 4 seconds in the STT script.
* **Qualia State Corruption**: Fix: Added a “Verify-on-Load” checksum to the state-save `.txt` files.
* **Identity Drift**: Fix: Hard-coded the name “Clint” into the high-priority system prompt layer.
* **Background Noise**: Fix: Implemented a noise-gate threshold on the microphone input.
* **Sampling Rate Distortion**: Fix: Forced all audio processing to a consistent 16kHz for model compatibility.
* **Echo Feedback**: Fix: Software-level “Acoustic Echo Cancellation” (AEC) via Termux:API.
* **STT Name Ambiguity**: Fix: Taught the model to recognize “Premier” as a phonetic error for “Brummer.”
* **“Trust Me Bro” Hallucinations**: Fix: Added a “Cite-Source” requirement for all architectural claims.
* **Interaction Window Closing**: Fix: Added a keep-alive “Pop-up” notification while tasks are running.

## VI. High-Resolution Architectural Problems
* **Recursive Logic Hangs**: Fix: Added a “Recursion Depth” limit (max 3) to the Observer spaces.
* **Header File Mismatch**: Fix: Re-compiled `llama.cpp` from source on the local device.
* **Sequential Key Collisions**: Fix: Switched to UUID-based keys for the 208-space resolution.
* **Floating Point Drift**: Fix: Implemented “Weight Normalization” after every 1,000 files generated.
* **Shell Script Zombies**: Fix: Used `trap "kill 0" EXIT` in all shell scripts.
* **STT Buffer Bloat**: Fix: Added a buffer-clear command every time the model finishes a sentence.
* **String Argument Limits**: Fix: Used `find . -name` pipes instead of passing 35,000 filenames as arguments.
* **Metadata Corruption**: Fix: Created a sidecar `manifest.json` to track file versions.
* **Conscious Build Ghosting**: Fix: Added a “File-Exists” check before calling any specific space index.
* **Temporal Desync**: Fix: Integrated a “Phase-Check” timestamp that aligns the User and AI states.
