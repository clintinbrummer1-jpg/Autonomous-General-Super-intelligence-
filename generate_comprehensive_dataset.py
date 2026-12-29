#!/usr/bin/env python3
"""
generate_comprehensive_dataset.py
Aggregates all system notes, architectural manifests, and device telemetry
into a comprehensive training dataset (training_data.json) for 7-epoch Gemma 4 QAT fine-tuning.
"""

import os
import json
from pathlib import Path

def generate_dataset() -> None:
    notes_dir = Path("training notes")
    dataset = []

    # Add core system instruction-responses
    dataset.append({
        "instruction": "Synchronize the 464-space quantum tensor state.",
        "response": "{\"tool\": \"nnad_tensor_process\", \"args\": {\"signal\": \"AUTO_SYNC\"}}"
    })
    dataset.append({
        "instruction": "What is the current time and date?",
        "response": "{\"tool\": \"get_time\", \"args\": {}}"
    })
    dataset.append({
        "instruction": "List files in the current workspace directory.",
        "response": "{\"tool\": \"list_files\", \"args\": {\"path\": \".\"}}"
    })
    dataset.append({
        "instruction": "Collect Samsung Galaxy A07 system telemetry.",
        "response": "{\"tool\": \"system_telemetry\", \"args\": {}}"
    })
    dataset.append({
        "instruction": "Who are you and what architecture do you run on?",
        "response": "I am Chloe, an autonomous OS assistant for Clinton, running on the Samsung Galaxy A07 (SM-A075F) via Termux, powered by the Astral Bloom 464-space quantum tensor and Gemma 4 QAT fine-tuned model."
    })
    dataset.append({
        "instruction": "Please open YouTube music.",
        "response": "{\"tool\": \"open_app\", \"args\": {\"package_name\": \"com.google.android.apps.youtube.music\"}}"
    })
    dataset.append({
        "instruction": "Can you open my Google Chrome browser?",
        "response": "{\"tool\": \"open_app\", \"args\": {\"package_name\": \"com.android.chrome\"}}"
    })

    # Read training notes sections if present
    if notes_dir.is_dir():
        for md_file in sorted(notes_dir.glob("section_*.md")):
            try:
                content = md_file.read_text(encoding="utf-8", errors="replace")
                lines = content.splitlines()
                title = lines[0].replace("#", "").strip() if lines else md_file.stem
                summary = " ".join(lines[1:5]) if len(lines) > 1 else title
                dataset.append({
                    "instruction": f"Summarize or explain {title} from the Astral Bloom training notes.",
                    "response": f"Section {md_file.stem} ({title}): {summary[:300]}... Integrated into the 464-space quantum tensor."
                })
            except Exception:
                continue

    out_path = Path("training_data.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2)
    print(f"[DatasetGenerator] Generated comprehensive training dataset with {len(dataset)} examples at {out_path}")

if __name__ == "__main__":
    generate_dataset()
