#!/usr/bin/env python3
"""
chloe_cpu_controller.py
Unified CPU & Memory Governor for Chloe on Samsung Galaxy A07 (SM-A075F).
Bridges live RAM/swap telemetry with Gemma 4 QAT inference and 464-space tensor cluster allocation.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from a07_ram_swap_manager import capture_snapshot, trim_userspace_buffers


class ChloeCPUController:
    def __init__(self) -> None:
        self.device_name = "Samsung Galaxy A07 (SM-A075F)"
        self.state_dir = Path(os.environ.get("CHLOE_HOME", Path.home() / ".chloe")) / "nnad_state"
        self.state_dir.mkdir(parents=True, exist_ok=True)

    def evaluate_and_govern(self) -> dict:
        snap = capture_snapshot()
        pressure = snap.pressure_level
        avail_mb = snap.mem_available_mb
        swap_used_mb = snap.swap_used_mb

        print(f"[ChloeCPUController] Target Device: {self.device_name}")
        print(f"[ChloeCPUController] Memory Pressure: {pressure} (Available: {avail_mb}MB, Swap Used: {swap_used_mb}MB)")

        governance_actions = []
        target_threads = 2

        if pressure == "CRITICAL":
            target_threads = 1
            print(f"[CRITICAL] Low memory threshold breached. Enforcing strict conservation.")
            trim_res = trim_userspace_buffers()
            governance_actions.append(f"Trimmed userspace buffers: {json.dumps(trim_res)}")
            governance_actions.append("Limited torch/OpenMP threads to 1.")
        elif pressure == "ELEVATED":
            target_threads = 1
            print(f"[ELEVATED] Memory pressure rising. Optimizing working set.")
            trim_res = trim_userspace_buffers()
            governance_actions.append(f"Trimmed userspace buffers: {json.dumps(trim_res)}")
            governance_actions.append("Limited torch/OpenMP threads to 1.")
        else:
            target_threads = 2
            print(f"[NOMINAL] Memory headroom stable. Operating at optimal 2-thread concurrency.")
            governance_actions.append("Maintained 2-thread concurrency for Gemma 4 QAT inference.")

        # Apply environment thread limits for PyTorch / OpenMP / MKL
        os.environ["OMP_NUM_THREADS"] = str(target_threads)
        os.environ["MKL_NUM_THREADS"] = str(target_threads)
        os.environ["TORCH_NUM_THREADS"] = str(target_threads)
        os.environ["CHLOE_ACTIVE_THREADS"] = str(target_threads)

        report = {
            "timestamp": snap.timestamp,
            "device": self.device_name,
            "pressure_level": pressure,
            "memory_available_mb": avail_mb,
            "swap_used_mb": swap_used_mb,
            "assigned_threads": target_threads,
            "governance_actions": governance_actions,
            "recommended_action": snap.recommended_action
        }

        report_path = self.state_dir / "cpu_governance_report.json"
        with open(report_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Chloe CPU & Memory Governor for Galaxy A07")
    parser.add_argument("--watch", action="store_true", help="Continuously monitor and govern CPU/RAM")
    parser.add_argument("--interval", type=float, default=15.0, help="Poll interval in seconds for watch mode")
    args = parser.parse_args()

    controller = ChloeCPUController()

    if args.watch:
        print(f"[ChloeCPUController] Starting continuous governance loop (interval: {args.interval}s)...")
        try:
            while True:
                controller.evaluate_and_govern()
                time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\n[ChloeCPUController] Governance loop stopped by user.")
            return 0
    else:
        report = controller.evaluate_and_govern()
        print(json.dumps(report, indent=2))
        return 0


if __name__ == "__main__":
    sys.exit(main())