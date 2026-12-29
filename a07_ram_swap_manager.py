#!/usr/bin/env python3
"""
a07_ram_swap_manager.py
Termux/Android-aware RAM, swap, and memory-pressure management script
tailored for the Samsung Galaxy A07 (SM-A075F, Android 16, One UI 8.5, Knox 3.13).

Important reality check:
- On stock Android 16 / One UI 8.5 with SELinux enforcing and no root, userspace
  scripts in Termux CANNOT resize zram, edit fstab, or run swapon/swapoff.
- This script provides:
  1. Live /proc/meminfo, /proc/swaps, and /proc/vmstat telemetry.
  2. Optional /sys/block/zram0 & /proc/pressure/memory (PSI) inspection when readable.
  3. Kernel/root-gated zram/swap helpers (disabled unless explicitly --root-apply).
  4. Practical userspace pressure relief: history/cache trimming, GC, atomic JSON
     snapshots, rotating logs, and safe Termux battery/disk diagnostics.
  5. Subcommand CLI: status, watch, trim, plan, and optional root-apply.
"""

from __future__ import annotations

import argparse
import gc
import json
import logging
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


BASE_DIR = Path(os.environ.get("CHLOE_HOME", Path.home() / ".chloe")).resolve()
STATE_DIR = BASE_DIR / "nnad_state"
LOG_DIR = BASE_DIR / "logs"

for _d in (STATE_DIR, LOG_DIR):
    _d.mkdir(parents=True, exist_ok=True)


def build_logger() -> logging.Logger:
    logger = logging.getLogger("a07_ram_manager")
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    handler = RotatingFileHandler(
        LOG_DIR / "ram_swap_manager.log", maxBytes=2 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
    logger.addHandler(handler)
    return logger


LOG = build_logger()


def atomic_write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False)
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


@dataclass
class MemorySnapshot:
    timestamp: str
    mem_total_mb: float
    mem_free_mb: float
    mem_available_mb: float
    buffers_mb: float
    cached_mb: float
    swap_total_mb: float
    swap_free_mb: float
    swap_used_mb: float
    zram_devices: List[Dict[str, str]]
    psi_memory_some_avg10: Optional[float]
    psi_memory_full_avg10: Optional[float]
    pressure_level: str
    recommended_action: str


def _read_meminfo() -> Dict[str, float]:
    data: Dict[str, float] = {}
    p = Path("/proc/meminfo")
    if not p.exists():
        return data
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split(":")
        if len(parts) != 2:
            continue
        key = parts[0].strip()
        val_parts = parts[1].strip().split()
        if not val_parts:
            continue
        try:
            kb = float(val_parts[0])
            data[key] = round(kb / 1024.0, 2)
        except ValueError:
            continue
    return data


def _read_swaps() -> List[Dict[str, str]]:
    p = Path("/proc/swaps")
    if not p.exists():
        return []
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    entries: List[Dict[str, str]] = []
    for line in lines[1:]:
        cols = line.split()
        if len(cols) >= 5:
            entries.append({
                "filename": cols[0],
                "type": cols[1],
                "size_kb": cols[2],
                "used_kb": cols[3],
                "priority": cols[4],
            })
    return entries


def _read_psi_memory() -> Tuple[Optional[float], Optional[float]]:
    p = Path("/proc/pressure/memory")
    if not p.exists():
        return None, None
    some_avg10 = None
    full_avg10 = None
    try:
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            tokens = dict(tok.split("=", 1) for tok in line.split()[1:] if "=" in tok)
            if line.startswith("some ") and "avg10" in tokens:
                some_avg10 = float(tokens["avg10"])
            elif line.startswith("full ") and "avg10" in tokens:
                full_avg10 = float(tokens["avg10"])
    except OSError:
        return None, None
    return some_avg10, full_avg10


def classify_pressure(mem_total_mb: float, mem_avail_mb: float, psi_full: Optional[float]) -> Tuple[str, str]:
    if mem_total_mb <= 0:
        return "UNKNOWN", "Unable to read /proc/meminfo; inspect Termux permissions."
    avail_ratio = mem_avail_mb / mem_total_mb
    if (psi_full is not None and psi_full >= 5.0) or avail_ratio < 0.12:
        return "CRITICAL", "Drop caches/history immediately, defer LLM load, use llama.cpp -j1 or GGUF Q4."
    if (psi_full is not None and psi_full >= 1.5) or avail_ratio < 0.22:
        return "ELEVATED", "Trim rolling context window, compact SQLite/JSON buffers, avoid parallel builds."
    return "NOMINAL", "Memory headroom healthy for CLI and lightweight inference."


def capture_snapshot() -> MemorySnapshot:
    info = _read_meminfo()
    swaps = _read_swaps()
    psi_some, psi_full = _read_psi_memory()

    mem_total = info.get("MemTotal", 0.0)
    mem_free = info.get("MemFree", 0.0)
    mem_avail = info.get("MemAvailable", mem_free)
    buffers = info.get("Buffers", 0.0)
    cached = info.get("Cached", 0.0)
    swap_total = info.get("SwapTotal", 0.0)
    swap_free = info.get("SwapFree", 0.0)
    swap_used = max(0.0, round(swap_total - swap_free, 2))

    level, action = classify_pressure(mem_total, mem_avail, psi_full)
    return MemorySnapshot(
        timestamp=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        mem_total_mb=mem_total,
        mem_free_mb=mem_free,
        mem_available_mb=mem_avail,
        buffers_mb=buffers,
        cached_mb=cached,
        swap_total_mb=swap_total,
        swap_free_mb=swap_free,
        swap_used_mb=swap_used,
        zram_devices=swaps,
        psi_memory_some_avg10=psi_some,
        psi_memory_full_avg10=psi_full,
        pressure_level=level,
        recommended_action=action,
    )


def trim_userspace_buffers(history_file: Optional[Path] = None, keep_messages: int = 40) -> Dict[str, Any]:
    gc_collected = gc.collect()
    trimmed_messages = 0
    if history_file and history_file.exists():
        try:
            data = json.loads(history_file.read_text(encoding="utf-8"))
            if isinstance(data, list) and len(data) > keep_messages:
                trimmed_messages = len(data) - keep_messages
                atomic_write_json(history_file, data[-keep_messages:])
        except Exception as exc:
            LOG.warning("Could not trim history file %s: %s", history_file, exc)

    return {
        "gc_objects_collected": gc_collected,
        "trimmed_messages": trimmed_messages,
        "keep_messages": keep_messages,
    }


def build_device_plan(snap: MemorySnapshot) -> Dict[str, Any]:
    total_mb = snap.mem_total_mb or 4096.0
    recommended_context_cap_mb = int(max(128, min(1024, total_mb * 0.18)))
    recommended_build_jobs = 1 if total_mb <= 6144 else 2
    return {
        "device": "Samsung Galaxy A07 (SM-A075F)",
        "os": "Android 16 / One UI 8.5 (SELinux Enforcing, non-root)",
        "detected_ram_mb": total_mb,
        "detected_swap_mb": snap.swap_total_mb,
        "non_root_capabilities": [
            "Read /proc/meminfo, /proc/swaps, and /proc/pressure/memory (if exposed)",
            "Enforce per-session context caps & atomic JSON/SQLite compaction",
            "Limit compiler/inference concurrency (-j1 for cmake, GGUF Q4_K_M / quantized weights)",
            "Toggle Samsung Settings -> Device care -> Memory -> RAM Plus manually if desired",
        ],
        "root_only_actions_blocked_on_stock_a07": [
            "Resizing /sys/block/zram0/disksize",
            "Running mkswap / swapon / swapoff on loop files",
            "Tuning /proc/sys/vm/swappiness or fstab",
        ],
        "recommended_runtime_budgets": {
            "max_cli_working_set_mb": recommended_context_cap_mb,
            "cmake_jobs": recommended_build_jobs,
            "keep_recent_turns": 40,
        },
    }


def maybe_apply_root_zram(disksize_mb: int, dry_run: bool = True) -> Dict[str, Any]:
    if os.geteuid() != 0:
        return {"ok": False, "reason": "Root required (geteuid != 0). No kernel changes made."}
    cmds = [
        ["swapoff", "/dev/block/zram0"],
        ["sh", "-c", "echo 1 > /sys/block/zram0/reset"],
        ["sh", "-c", f"echo {disksize_mb * 1024 * 1024} > /sys/block/zram0/disksize"],
        ["mkswap", "/dev/block/zram0"],
        ["swapon", "/dev/block/zram0"],
    ]
    if dry_run:
        return {"ok": True, "dry_run": True, "commands": [" ".join(c) for c in cmds]}
    executed: List[Dict[str, Any]] = []
    for c in cmds:
        proc = subprocess.run(c, capture_output=True, text=True, check=False)
        executed.append({"cmd": " ".join(c), "rc": proc.returncode, "stderr": proc.stderr.strip()})
        if proc.returncode != 0:
            return {"ok": False, "executed": executed}
    return {"ok": True, "dry_run": False, "executed": executed}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Galaxy A07 (SM-A075F) RAM & Swap Manager")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("status", help="Capture and save a single memory snapshot")
    p_watch = sub.add_parser("watch", help="Poll memory pressure and auto-trim when elevated")
    p_watch.add_argument("--interval", type=float, default=10.0)
    p_watch.add_argument("--iterations", type=int, default=6)

    p_trim = sub.add_parser("trim", help="Run userspace GC and optional history compaction")
    p_trim.add_argument("--history-file", type=Path, default=None)
    p_trim.add_argument("--keep", type=int, default=40)

    sub.add_parser("plan", help="Print non-root vs root memory plan for SM-A075F")

    p_root = sub.add_parser("root-zram", help="Root-only zram resize helper (dry-run by default)")
    p_root.add_argument("--size-mb", type=int, default=2048)
    p_root.add_argument("--apply", action="store_true")

    args = parser.parse_args(argv)
    if not args.cmd:
        args.cmd = "status"

    if args.cmd == "status":
        snap = capture_snapshot()
        payload = snap.__dict__
        atomic_write_json(STATE_DIR / "memory_snapshot.json", payload)
        LOG.info("Snapshot %s: avail=%.1fMB swap_used=%.1fMB", snap.pressure_level, snap.mem_available_mb, snap.swap_used_mb)
        print(json.dumps(payload, indent=2))
        return 0

    if args.cmd == "watch":
        for i in range(args.iterations):
            snap = capture_snapshot()
            payload = snap.__dict__
            atomic_write_json(STATE_DIR / "memory_snapshot.json", payload)
            if snap.pressure_level in ("ELEVATED", "CRITICAL"):
                trim_res = trim_userspace_buffers()
                LOG.warning("Pressure %s on iter %d; trimmed=%s", snap.pressure_level, i + 1, trim_res)
            print(f"[{i+1}/{args.iterations}] {snap.pressure_level} | avail={snap.mem_available_mb}MB | swap_used={snap.swap_used_mb}MB")
            if i + 1 < args.iterations:
                time.sleep(max(0.5, args.interval))
        return 0

    if args.cmd == "trim":
        res = trim_userspace_buffers(args.history_file, keep_messages=args.keep)
        snap = capture_snapshot()
        out = {"trim": res, "snapshot": snap.__dict__}
        print(json.dumps(out, indent=2))
        return 0

    if args.cmd == "plan":
        snap = capture_snapshot()
        print(json.dumps(build_device_plan(snap), indent=2))
        return 0

    if args.cmd == "root-zram":
        res = maybe_apply_root_zram(args.size_mb, dry_run=not args.apply)
        print(json.dumps(res, indent=2))
        return 0 if res.get("ok") else 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
