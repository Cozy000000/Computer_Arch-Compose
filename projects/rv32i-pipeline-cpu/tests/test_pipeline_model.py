#!/usr/bin/env python3
import importlib.util
import sys
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "model.py"
SPEC = importlib.util.spec_from_file_location("pipeline_model", MODULE_PATH)
assert SPEC and SPEC.loader
MODEL = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODEL
SPEC.loader.exec_module(MODEL)
Instruction = MODEL.Instruction
simulate = MODEL.simulate


class PipelineTests(unittest.TestCase):
    def test_two_independent_instructions(self):
        result = simulate([
            Instruction("a", rd=1, writes_rd=True),
            Instruction("b", rd=2, writes_rd=True),
        ])
        self.assertEqual(result.cycles, 7)
        self.assertEqual(result.retired, 2)
        self.assertEqual(result.stalls, 0)

    def test_alu_dependency_forwards_without_stall(self):
        result = simulate([
            Instruction("producer", rd=1, writes_rd=True),
            Instruction("consumer", rd=2, rs1=1, writes_rd=True),
        ])
        self.assertEqual(result.stalls, 0)
        self.assertGreaterEqual(result.forwarding_events, 1)

    def test_load_use_stalls_once(self):
        result = simulate([
            Instruction("load", rd=1, writes_rd=True, is_load=True),
            Instruction("consumer", rd=2, rs1=1, writes_rd=True),
        ])
        self.assertEqual(result.stalls, 1)
        self.assertEqual(result.retired, 2)

    def test_taken_branch_flushes_wrong_path(self):
        result = simulate([
            Instruction("branch", is_branch=True, branch_taken=True, target=3),
            Instruction("wrong1", rd=1, writes_rd=True),
            Instruction("wrong2", rd=2, writes_rd=True),
            Instruction("target", rd=3, writes_rd=True),
        ])
        self.assertEqual(result.retired, 2)
        self.assertEqual(result.flushes, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
