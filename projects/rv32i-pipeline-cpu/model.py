#!/usr/bin/env python3
"""Cycle-level teaching model for pipeline timing and hazards.

This model tracks instruction flow, not values. The sequential emulator remains
the architectural-state reference.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Instruction:
    name: str
    rd: int = 0
    rs1: int = 0
    rs2: int = 0
    writes_rd: bool = False
    is_load: bool = False
    is_branch: bool = False
    branch_taken: bool = False
    target: int | None = None

    @property
    def sources(self) -> set[int]:
        return {register for register in (self.rs1, self.rs2) if register != 0}


@dataclass
class PipelineResult:
    cycles: int
    retired: int
    stalls: int
    flushes: int
    forwarding_events: int
    trace: list[dict[str, str]]


def label(instruction: Instruction | None) -> str:
    return "." if instruction is None else instruction.name


def simulate(program: list[Instruction], max_cycles: int = 1000) -> PipelineResult:
    stages: list[Instruction | None] = [None] * 5  # IF, ID, EX, MEM, WB
    fetch_index = 0
    cycles = retired = stalls = flushes = forwards = 0
    trace: list[dict[str, str]] = []

    while (fetch_index < len(program) or any(stages)) and cycles < max_cycles:
        cycles += 1
        trace.append(
            {"cycle": str(cycles), **dict(zip(("IF", "ID", "EX", "MEM", "WB"), map(label, stages)))}
        )
        if stages[4] is not None:
            retired += 1

        decode, execute, memory = stages[1], stages[2], stages[3]
        branch_flush = bool(execute and execute.is_branch and execute.branch_taken)
        load_use = bool(
            decode
            and execute
            and execute.is_load
            and execute.writes_rd
            and execute.rd in decode.sources
        )

        if decode:
            for producer in (execute, memory):
                if (
                    producer
                    and producer.writes_rd
                    and producer.rd != 0
                    and producer.rd in decode.sources
                    and not (producer is execute and producer.is_load)
                ):
                    forwards += 1

        next_stages: list[Instruction | None] = [None] * 5
        next_stages[4] = stages[3]
        next_stages[3] = stages[2]

        if branch_flush:
            flushes += int(stages[0] is not None) + int(stages[1] is not None)
            if execute and execute.target is not None:
                fetch_index = execute.target
        elif load_use:
            stalls += 1
            next_stages[2] = None
            next_stages[1] = stages[1]
            next_stages[0] = stages[0]
        else:
            next_stages[2] = stages[1]
            next_stages[1] = stages[0]
            if fetch_index < len(program):
                next_stages[0] = program[fetch_index]
                fetch_index += 1

        stages = next_stages

    if cycles >= max_cycles:
        raise RuntimeError("pipeline did not drain")
    return PipelineResult(cycles, retired, stalls, flushes, forwards, trace)


def demo() -> None:
    program = [
        Instruction("lw x1,0(x2)", rd=1, rs1=2, writes_rd=True, is_load=True),
        Instruction("add x3,x1,x4", rd=3, rs1=1, rs2=4, writes_rd=True),
        Instruction("add x5,x3,x6", rd=5, rs1=3, rs2=6, writes_rd=True),
    ]
    result = simulate(program)
    for row in result.trace:
        print(" ".join(f"{key}={value}" for key, value in row.items()))
    print(
        f"cycles={result.cycles} retired={result.retired} stalls={result.stalls} "
        f"flushes={result.flushes} forwarding={result.forwarding_events}"
    )


if __name__ == "__main__":
    demo()

