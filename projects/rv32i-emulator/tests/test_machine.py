import unittest

from rv32i.encoding import EBREAK, add, addi, beq, bne, jal, jalr, lw, r_type, s_type, sw, u_type
from rv32i.machine import Machine, RV32IError


class MachineTests(unittest.TestCase):
    def run_program(self, words):
        machine = Machine()
        machine.load_program([*words, EBREAK])
        machine.run()
        return machine

    def test_arithmetic_and_x0(self):
        machine = self.run_program([
            addi(1, 0, -1),
            addi(2, 0, 2),
            add(3, 1, 2),
            addi(0, 0, 99),
            r_type(0x20, 2, 3, 0, 4),
        ])
        self.assertEqual(machine.registers[0], 0)
        self.assertEqual(machine.registers[3], 1)
        self.assertEqual(machine.registers[4], 0xFFFFFFFF)

    def test_logic_and_slt(self):
        machine = self.run_program([
            addi(1, 0, -1),
            addi(2, 0, 1),
            r_type(0, 2, 1, 7, 3),
            r_type(0, 2, 1, 6, 4),
            r_type(0, 2, 1, 4, 5),
            r_type(0, 2, 1, 2, 6),
        ])
        self.assertEqual(machine.registers[3], 1)
        self.assertEqual(machine.registers[4], 0xFFFFFFFF)
        self.assertEqual(machine.registers[5], 0xFFFFFFFE)
        self.assertEqual(machine.registers[6], 1)

    def test_load_store_little_endian(self):
        machine = self.run_program([
            addi(1, 0, 128),
            addi(2, 0, 42),
            sw(2, 1, 0),
            lw(3, 1, 0),
        ])
        self.assertEqual(machine.memory[128:132], b"\x2a\x00\x00\x00")
        self.assertEqual(machine.registers[3], 42)

    def test_taken_and_not_taken_branches(self):
        machine = self.run_program([
            addi(1, 0, 1),
            beq(1, 1, 8),
            addi(2, 0, 99),
            bne(1, 1, 8),
            addi(2, 0, 7),
        ])
        self.assertEqual(machine.registers[2], 7)

    def test_jump_and_link(self):
        machine = self.run_program([
            jal(1, 8),
            addi(2, 0, 99),
            addi(2, 0, 7),
            jalr(3, 1, 16),
            addi(2, 0, 88),
        ])
        self.assertEqual(machine.registers[1], 4)
        self.assertEqual(machine.registers[3], 16)
        self.assertEqual(machine.registers[2], 7)

    def test_lui(self):
        machine = self.run_program([u_type(0x12345000, 5)])
        self.assertEqual(machine.registers[5], 0x12345000)

    def test_unaligned_word_fails(self):
        machine = Machine()
        with self.assertRaises(RV32IError):
            machine.read_u32(1)


if __name__ == "__main__":
    unittest.main()
