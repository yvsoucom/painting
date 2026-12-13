# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import json
import tempfile
import unittest
from pathlib import Path

from painting.cli_v0_2 import main
from painting.layer3.svg_v0_2 import BrushStrokeSvgInterpreter

ROOT = Path(__file__).resolve().parents[1]
SCORE = ROOT / "examples" / "first-misty-landscape-v0.2.psr.json"


class PSR02CLITests(unittest.TestCase):
    def test_validate_landscape_score(self):
        self.assertEqual(main(["validate", str(SCORE)]), 0)

    def test_render_landscape_score(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "nested" / "landscape.svg"
            self.assertEqual(main(["render", str(SCORE), "--output", str(target)]), 0)
            svg = target.read_text(encoding="utf-8")
            self.assertIn("<svg", svg)
            self.assertIn('data-id="central-ridge-ink"', svg)
            self.assertIn('data-id="shore-tree-trunk"', svg)
            self.assertEqual(svg.count("<polygon"), 14)

    def test_landscape_render_is_deterministic_and_trace_is_complete(self):
        score = json.loads(SCORE.read_text(encoding="utf-8"))
        interpreter = BrushStrokeSvgInterpreter()
        first = interpreter.interpret(score)
        second = interpreter.interpret(score)
        self.assertEqual(first.output, second.output)
        self.assertEqual(len(first.trace), len(score["operations"]))
        self.assertEqual(
            [item["operation_id"] for item in first.trace],
            [item["id"] for item in score["operations"]],
        )
        self.assertTrue(all(item["status"] == "rendered" for item in first.trace))

    def test_analyze_landscape_score(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "analysis.json"
            self.assertEqual(main(["analyze", str(SCORE), "--output", str(target)]), 0)
            report = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(report["operation_count"], 15)
            self.assertEqual(report["brushwork"]["stroke_count"], 10)
            self.assertIn("No aesthetic quality", " ".join(report["interpretation_limits"]))

    def test_cli_rejects_psr_01_score(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "v01.json"
            score = json.loads((ROOT / "examples" / "first-misty-landscape.psr.json").read_text(encoding="utf-8"))
            path.write_text(json.dumps(score), encoding="utf-8")
            self.assertEqual(main(["validate", str(path)]), 2)


if __name__ == "__main__":
    unittest.main()
