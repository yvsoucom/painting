# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import unittest
from pathlib import Path

from painting.psr import SvgInterpreter, load_score, render_svg

ROOT = Path(__file__).resolve().parents[1]


class LayerBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.score = load_score(ROOT / "examples" / "first-misty-landscape.psr.json")
        self.interpreter = SvgInterpreter()

    def test_layer3_declares_psr_capability(self):
        capability = self.interpreter.describe_capability()
        self.assertEqual(capability["input_notation"], "PSR")
        self.assertEqual(capability["input_versions"], ["0.1"])
        self.assertTrue(capability["deterministic"])
        self.assertIn("polygon", capability["supported_primitives"])

    def test_interpretation_trace_covers_every_operation(self):
        result = self.interpreter.interpret(self.score)
        self.assertEqual(len(result.trace), len(self.score["operations"]))
        self.assertEqual([item["operation_id"] for item in result.trace],
                         [item["id"] for item in self.score["operations"]])
        self.assertTrue(all(item["status"] == "rendered" for item in result.trace))

    def test_public_helper_matches_interpreter_output(self):
        result = self.interpreter.interpret(self.score)
        self.assertEqual(render_svg(self.score), result.output)


if __name__ == "__main__":
    unittest.main()
