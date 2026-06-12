"""Executable specification for a compact RV32I teaching subset."""

from __future__ import annotations

from dataclasses import dataclass


class RV32IError(RuntimeError):
    pass


def u32(value: int) -> int:
    return value & 0xFFFFFFFF


def signed(value: int) -> int:
    value = u32(value)
    return value if value < 0x80000000 else value - 0x100000000


def sext(value: int, bits: int) -> int:
    sign = 1 << (bits - 1)
    return (value & (sign - 1)) - (value & sign)


@dataclass(frozen=True)
class Trace:
    pc: int
    instruction: int
    operation: str
    register_write: tuple[int, int] | None = None
    memory_write: tuple[int, int] | None = None


class Machine:
    def __init__(self, memory_size: int = 64 * 1024) -> None:
        self.registers = [0] * 32
        self.memory = bytearray(memory_size)
        self.pc = 0
        self.halted = False
        self.trace: list[Trace] = []

    def _check_word_address(self, address: int) -> None:
        if address & 3:
            raise RV32IError(f"unaligned word address: 0x{address:08x}")
        if address < 0 or address + 4 > len(self.memory):
            raise RV32IError(f"memory address out of bounds: 0x{address:08x}")

    def read_u32(self, address: int) -> int:
        self._check_word_address(address)
        return int.from_bytes(self.memory[address : address + 4], "little")

    def write_u32(self, address: int, value: int) -> None:
        self._check_word_address(address)
        self.memory[address : address + 4] = u32(value).to_bytes(4, "little")

    def load_program(self, words: list[int], base: int = 0) -> None:
        for index, word in enumerate(words):
            self.write_u32(base + index * 4, word)
        self.pc = base

    def _write_register(self, rd: int, value: int) -> tuple[int, int] | None:
        if rd == 0:
            return None
        value = u32(value)
        self.registers[rd] = value
        return rd, value

    def step(self) -> Trace:
        if self.halted:
            raise RV32IError("machine is halted")
        pc = self.pc
        instruction = self.read_u32(pc)
        opcode = instruction & 0x7F
        rd = (instruction >> 7) & 0x1F
        funct3 = (instruction >> 12) & 0x7
        rs1 = (instruction >> 15) & 0x1F
        rs2 = (instruction >> 20) & 0x1F
        funct7 = (instruction >> 25) & 0x7F
        a, b = self.registers[rs1], self.registers[rs2]
        next_pc = u32(pc + 4)
        operation = ""
        register_write = None
        memory_write = None

        if instruction == 0x00100073:
            operation = "ebreak"
            self.halted = True
            next_pc = pc
        elif opcode == 0x33:
            key = (funct7, funct3)
            operations = {
                (0x00, 0x0): ("add", a + b),
                (0x20, 0x0): ("sub", a - b),
                (0x00, 0x7): ("and", a & b),
                (0x00, 0x6): ("or", a | b),
                (0x00, 0x4): ("xor", a ^ b),
                (0x00, 0x2): ("slt", int(signed(a) < signed(b))),
            }
            if key not in operations:
                raise RV32IError(f"illegal R instruction: 0x{instruction:08x}")
            operation, result = operations[key]
            register_write = self._write_register(rd, result)
        elif opcode == 0x13:
            imm = sext(instruction >> 20, 12)
            operations = {
                0x0: ("addi", a + imm),
                0x7: ("andi", a & imm),
                0x6: ("ori", a | imm),
                0x4: ("xori", a ^ imm),
            }
            if funct3 not in operations:
                raise RV32IError(f"illegal I instruction: 0x{instruction:08x}")
            operation, result = operations[funct3]
            register_write = self._write_register(rd, result)
        elif opcode == 0x03 and funct3 == 0x2:
            operation = "lw"
            imm = sext(instruction >> 20, 12)
            register_write = self._write_register(rd, self.read_u32(u32(a + imm)))
        elif opcode == 0x23 and funct3 == 0x2:
            operation = "sw"
            imm = sext(((instruction >> 25) << 5) | ((instruction >> 7) & 0x1F), 12)
            address = u32(a + imm)
            self.write_u32(address, b)
            memory_write = address, b
        elif opcode == 0x63 and funct3 in (0x0, 0x1):
            operation = "beq" if funct3 == 0 else "bne"
            imm = (
                ((instruction >> 31) & 1) << 12
                | ((instruction >> 7) & 1) << 11
                | ((instruction >> 25) & 0x3F) << 5
                | ((instruction >> 8) & 0xF) << 1
            )
            condition = (a == b) if funct3 == 0 else (a != b)
            if condition:
                next_pc = u32(pc + sext(imm, 13))
        elif opcode == 0x6F:
            operation = "jal"
            imm = (
                ((instruction >> 31) & 1) << 20
                | ((instruction >> 12) & 0xFF) << 12
                | ((instruction >> 20) & 1) << 11
                | ((instruction >> 21) & 0x3FF) << 1
            )
            register_write = self._write_register(rd, pc + 4)
            next_pc = u32(pc + sext(imm, 21))
        elif opcode == 0x67 and funct3 == 0:
            operation = "jalr"
            imm = sext(instruction >> 20, 12)
            register_write = self._write_register(rd, pc + 4)
            next_pc = u32(a + imm) & ~1
        elif opcode == 0x37:
            operation = "lui"
            register_write = self._write_register(rd, instruction & 0xFFFFF000)
        else:
            raise RV32IError(f"illegal instruction at 0x{pc:08x}: 0x{instruction:08x}")

        self.registers[0] = 0
        self.pc = next_pc
        event = Trace(pc, instruction, operation, register_write, memory_write)
        self.trace.append(event)
        return event

    def run(self, max_steps: int = 10000) -> list[Trace]:
        for _ in range(max_steps):
            if self.halted:
                return self.trace
            self.step()
        raise RV32IError(f"program did not halt within {max_steps} steps")

