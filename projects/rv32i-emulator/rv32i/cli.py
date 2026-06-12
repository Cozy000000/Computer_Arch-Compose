"""Command-line frontend for the RV32I teaching emulator."""

from __future__ import annotations

import argparse
from pathlib import Path

from .machine import Machine


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("program", type=Path, help="one 32-bit hex instruction per line")
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--max-steps", type=int, default=10000)
    args = parser.parse_args()
    words = [
        int(line.split("#", 1)[0].strip(), 16)
        for line in args.program.read_text().splitlines()
        if line.split("#", 1)[0].strip()
    ]
    machine = Machine()
    machine.load_program(words)
    for event in machine.run(args.max_steps):
        if args.trace:
            print(
                f"pc={event.pc:08x} insn={event.instruction:08x} {event.operation:5}"
                f" reg={event.register_write} mem={event.memory_write}"
            )
    nonzero = " ".join(
        f"x{index}={value:08x}"
        for index, value in enumerate(machine.registers)
        if value
    )
    print(f"halted after {len(machine.trace)} instructions; {nonzero or 'all registers zero'}")


if __name__ == "__main__":
    main()
