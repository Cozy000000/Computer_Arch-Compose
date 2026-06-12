#!/usr/bin/env python3
"""Compile and run reproducible microbenchmarks for this course."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LABS = {
    "cache": ("cache-archaeology", []),
    "ooo": ("ooo-core", []),
    "numa": ("numa", []),
    "false-sharing": ("false-sharing", ["-pthread"]),
    "roofline": ("roofline", []),
}
PERF_EVENTS = "cycles:u,instructions:u,branches:u,branch-misses:u,cache-references:u,cache-misses:u"


def run(command: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, text=True, capture_output=True, check=check)


def compile_lab(lab: str) -> Path:
    directory, extra = LABS[lab]
    source = ROOT / "labs" / "machine-labs" / directory / "benchmark.c"
    binary = source.with_suffix(".bin")
    command = ["gcc", "-O3", "-g", "-Wall", "-Wextra", "-march=native", str(source), "-o", str(binary)]
    command.extend(extra)
    result = run(command, check=False)
    if result.returncode:
        raise SystemExit(f"Compilation failed:\n{result.stderr}")
    return binary


def parse_perf(stderr: str) -> dict[str, int | float | str]:
    metrics: dict[str, int | float | str] = {}
    for line in stderr.splitlines():
        fields = line.split(",")
        if len(fields) < 3:
            continue
        raw, _, event = fields[:3]
        try:
            metrics[event] = int(raw.replace(",", ""))
        except ValueError:
            metrics[event] = raw
    return metrics


def command_for(lab: str, binary: Path, numa_case: tuple[int, int] | None = None) -> list[str]:
    if lab == "numa" and numa_case:
        cpu_node, memory_node = numa_case
        return [
            "numactl",
            f"--cpunodebind={cpu_node}",
            f"--membind={memory_node}",
            str(binary),
        ]
    if lab == "false-sharing":
        return ["taskset", "-c", "0-15", str(binary)]
    return ["taskset", "-c", "0", str(binary)]


def execute_once(lab: str, binary: Path, numa_case: tuple[int, int] | None = None) -> dict:
    command = command_for(lab, binary, numa_case)
    perf_command = ["perf", "stat", "-x,", "-e", PERF_EVENTS, "--", *command]
    result = run(perf_command, check=False)
    # Some managed environments reject NUMA memory policy. Fall back but record it.
    fallback = False
    if result.returncode and lab == "numa":
        command = ["taskset", "-c", "0" if numa_case == (0, 0) else "32", str(binary)]
        result = run(["perf", "stat", "-x,", "-e", PERF_EVENTS, "--", *command], check=False)
        fallback = True
    if result.returncode:
        raise SystemExit(f"Benchmark failed ({' '.join(command)}):\n{result.stderr}")
    return {
        "command": command,
        "numa_policy_fallback": fallback,
        "stdout": result.stdout,
        "perf": parse_perf(result.stderr),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lab", choices=LABS, required=True)
    parser.add_argument("--repetitions", type=int, default=3)
    args = parser.parse_args()
    if args.repetitions < 1:
        raise SystemExit("--repetitions must be positive")

    binary = compile_lab(args.lab)
    cases: list[tuple[int, int] | None] = [None]
    if args.lab == "numa":
        cases = [(0, 0), (0, 1), (1, 1), (1, 0)]

    records = []
    for case in cases:
        for repetition in range(args.repetitions):
            record = execute_once(args.lab, binary, case)
            record["repetition"] = repetition
            record["numa_case"] = case
            records.append(record)
            print(record["stdout"], end="")

    timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    output_dir = ROOT / "reports"
    output_dir.mkdir(exist_ok=True)
    base = output_dir / f"benchmark-{args.lab}-{timestamp}"
    metadata = {
        "lab": args.lab,
        "timestamp": timestamp,
        "host": platform.node(),
        "kernel": platform.release(),
        "cpu_count": os.cpu_count(),
        "compiler": run(["gcc", "--version"]).stdout.splitlines()[0],
        "loadavg": os.getloadavg(),
        "records": records,
    }
    base.with_suffix(".json").write_text(json.dumps(metadata, indent=2) + "\n")
    with base.with_suffix(".csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["repetition", "numa_case", "benchmark_output"])
        for record in records:
            for line in record["stdout"].strip().splitlines():
                writer.writerow([record["repetition"], record["numa_case"], line])
    print(f"\nSaved {base.with_suffix('.json')} and {base.with_suffix('.csv')}")

    try:
        binary.unlink()
    except OSError:
        pass


if __name__ == "__main__":
    main()
