"""Encoding helpers used by tests and small teaching programs."""

from __future__ import annotations


def r_type(funct7: int, rs2: int, rs1: int, funct3: int, rd: int, opcode: int = 0x33) -> int:
    return (
        (funct7 & 0x7F) << 25
        | (rs2 & 0x1F) << 20
        | (rs1 & 0x1F) << 15
        | (funct3 & 0x7) << 12
        | (rd & 0x1F) << 7
        | opcode
    )


def i_type(imm: int, rs1: int, funct3: int, rd: int, opcode: int = 0x13) -> int:
    return (
        (imm & 0xFFF) << 20
        | (rs1 & 0x1F) << 15
        | (funct3 & 0x7) << 12
        | (rd & 0x1F) << 7
        | opcode
    )


def s_type(imm: int, rs2: int, rs1: int, funct3: int = 2, opcode: int = 0x23) -> int:
    return (
        ((imm >> 5) & 0x7F) << 25
        | (rs2 & 0x1F) << 20
        | (rs1 & 0x1F) << 15
        | (funct3 & 0x7) << 12
        | (imm & 0x1F) << 7
        | opcode
    )


def b_type(imm: int, rs2: int, rs1: int, funct3: int = 0, opcode: int = 0x63) -> int:
    if imm & 1:
        raise ValueError("branch offset must be even")
    return (
        ((imm >> 12) & 1) << 31
        | ((imm >> 5) & 0x3F) << 25
        | (rs2 & 0x1F) << 20
        | (rs1 & 0x1F) << 15
        | (funct3 & 0x7) << 12
        | ((imm >> 1) & 0xF) << 8
        | ((imm >> 11) & 1) << 7
        | opcode
    )


def u_type(imm: int, rd: int, opcode: int = 0x37) -> int:
    return (imm & 0xFFFFF000) | (rd & 0x1F) << 7 | opcode


def j_type(imm: int, rd: int, opcode: int = 0x6F) -> int:
    if imm & 1:
        raise ValueError("jump offset must be even")
    return (
        ((imm >> 20) & 1) << 31
        | ((imm >> 1) & 0x3FF) << 21
        | ((imm >> 11) & 1) << 20
        | ((imm >> 12) & 0xFF) << 12
        | (rd & 0x1F) << 7
        | opcode
    )


def add(rd: int, rs1: int, rs2: int) -> int:
    return r_type(0, rs2, rs1, 0, rd)


def sub(rd: int, rs1: int, rs2: int) -> int:
    return r_type(0x20, rs2, rs1, 0, rd)


def addi(rd: int, rs1: int, imm: int) -> int:
    return i_type(imm, rs1, 0, rd)


def lw(rd: int, rs1: int, imm: int) -> int:
    return i_type(imm, rs1, 2, rd, 0x03)


def sw(rs2: int, rs1: int, imm: int) -> int:
    return s_type(imm, rs2, rs1)


def beq(rs1: int, rs2: int, imm: int) -> int:
    return b_type(imm, rs2, rs1, 0)


def bne(rs1: int, rs2: int, imm: int) -> int:
    return b_type(imm, rs2, rs1, 1)


def jal(rd: int, imm: int) -> int:
    return j_type(imm, rd)


def jalr(rd: int, rs1: int, imm: int) -> int:
    return i_type(imm, rs1, 0, rd, 0x67)


EBREAK = 0x00100073

