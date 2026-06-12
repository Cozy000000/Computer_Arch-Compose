#!/usr/bin/env python3
"""Report capabilities relevant to this course without changing the machine."""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
from pathlib import Path


REQUIRED = ["python3", "gcc", "make", "gdb", "objdump", "perf", "taskset", "numactl", "lstopo"]
OPTIONAL = ["valgrind", "iverilog", "verilator", "gtkwave", "riscv64-unknown-elf-gcc"]


def command_output(command: list[str]) -> str:
    try:
        return subprocess.check_output(command, text=True, stderr=subprocess.STDOUT).strip()
    except (OSError, subprocess.CalledProcessError) as exc:
        return f"unavailable: {exc}"


def main() -> int:
    missing = []
    print("Course machine doctor")
    print(f"  host: {platform.node()}")
    print(f"  kernel: {platform.release()}")
    print(f"  python: {platform.python_version()}")
    print(f"  cpu count: {os.cpu_count()}")
    for name in REQUIRED:
        path = shutil.which(name)
        print(f"  required {name:24} {path or 'MISSING'}")
        if not path:
            missing.append(name)
    for name in OPTIONAL:
        print(f"  optional {name:24} {shutil.which(name) or 'not installed'}")

    profile = {
        "host": platform.node(),
        "kernel": platform.release(),
        "cpu_count": os.cpu_count(),
        "lscpu": command_output(["lscpu"]),
        "numa": command_output(["numactl", "--hardware"]),
        "perf_event_paranoid": Path("/proc/sys/kernel/perf_event_paranoid").read_text().strip(),
    }
    output = Path("reports/machine-profile.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(profile, indent=2) + "\n")
    print(f"\nWrote reproducible profile to {output}")
    if missing:
        print(f"Missing required tools: {', '.join(missing)}")
        return 1
    print("Required course tools are available.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

