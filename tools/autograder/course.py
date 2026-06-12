#!/usr/bin/env python3
"""Small course navigator and self-grader."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CALENDAR = ROOT / "course" / "45-day-calendar.md"


def day_section(day: int) -> str:
    text = CALENDAR.read_text()
    match = re.search(
        rf"^### Day {day}:.*?(?=^### Day {day + 1}:|^## |\Z)",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not match:
        raise SystemExit(f"Day {day} is not present in {CALENDAR}")
    return match.group(0).strip()


def lesson(day: int) -> None:
    print(day_section(day))


def check(day: int) -> None:
    section = day_section(day)
    print(f"Day {day} completion check")
    checks = re.findall(r"^- \[ \] (.+)$", section, flags=re.MULTILINE)
    if not checks:
        print("  No explicit checks found.")
    for item in checks:
        print(f"  [ ] {item}")
    print("\nDo not mark the day complete until you can explain the result without notes.")


def grade() -> None:
    print("Self-grade evidence checklist")
    for path in [
        "reports/learning-log.md",
        "reports/assignment-1.md",
        "reports/assignment-2.md",
        "reports/cache-archaeology.md",
        "reports/numa.md",
        "projects/architecture-dossier/REPORT.md",
    ]:
        exists = (ROOT / path).exists()
        print(f"  [{'x' if exists else ' '}] {path}")
    print("\nUse course/grading-rubric.md to score quality; file existence is not mastery.")


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("lesson", "check"):
        command = sub.add_parser(name)
        command.add_argument("--day", type=int, choices=range(1, 46), required=True)
    sub.add_parser("grade")
    args = parser.parse_args()
    if args.command == "lesson":
        lesson(args.day)
    elif args.command == "check":
        check(args.day)
    else:
        grade()


if __name__ == "__main__":
    main()

