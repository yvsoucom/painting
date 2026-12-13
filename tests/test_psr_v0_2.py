# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import json
import unittest
from pathlib import Path

from painting.layer2.psr import PSRValidationError, validate_score
from painting.layer2.psr_v0_2 import validate_score_v0_2
from painting.layer3.svg_v0_2 import BrushStrokeSvgInterpreter

ROOT = Path(__file__).resolve().parents[1]


def make_score():
    return {
        "psr_version": "0.2",
        "title": "Pressure Study",
        "canvas": {"width": 640, "height": 480, "background": "#F4F1E8"},
        "operations": [{
            "id": "brush-mark",
            "role": "other",
            "primitive": "brush_stroke",
            "geometry": {
                "points": [[0.1, 0.5], [0.3, 0.45], [0.6, 0.55], [0.9, 0.3]],
                "pressure": [0.15, 0.5, 0.95, 0.25],
            },
            "style": {"stroke": "#303830", "stroke_width": 16, "fill": None, "opacity": 0.9},
        }],
    }


class PSR02ValidationTests(unittest.TestCase):
    def test_psr_02_accepts_brush_stroke_score(self):
        score = make_score()
        self.assertIs(validate_score_v0_2(score), score)

    def test_psr_01_validator_remains_strict(self):
        with self.assertRaises(PSRValidationError):
            validate_score(make_score())

    def test_psr_02_rejects_non_finite_pressure(self):
        score = make_score()
        score["operations"][0]["geometry"]["pressure"][1] = float("nan")
        with self.assertRaises(PSRValidationError):
            validate_score_v0_2(score)

    def test_psr_02_rejects_duplicate_consecutive_points(self):
        score = make_score()
        score["operations"][0]["geometry"]["points"][1] = score["operations"][0]["geometry"]["points"][0]
        with self.assertRaises(PSRValidationError):
            validate_score_v0_2(score)

    def test_psr_02_schema_is_valid_json_and_declares_brush_stroke(self):
        schema = json.loads((ROOT / "schema" / "psr-0.2.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["psr_version"]["const"], "0.2")
        self.assertEqual(schema["$defs"]["brushStroke"]["allOf"][1]["properties"]["primitive"]["const"], "brush_stroke")


class BrushStrokeSvgTests(unittest.TestCase):
    def test_interpreter_renders_variable_pressure_brush_outline(self):
        result = BrushStrokeSvgInterpreter().interpret(make_score())
        self.assertEqual(result.capability_id, "painting.svg.brush-stroke")
        self.assertIn('<polygon data-id="brush-mark"', result.output)
        self.assertIn('fill="#303830"', result.output)
        self.assertEqual(result.trace[0]["primitive"], "brush_stroke")
        self.assertEqual(result.trace[0]["status"], "rendered")

    def test_pressure_samples_control_local_stroke_width(self):
        outline = BrushStrokeSvgInterpreter._brush_outline(
            [[0.2, 0.5], [0.8, 0.5]], [0.25, 0.75], 100, 100, 20
        )
        points = [tuple(float(axis) for axis in item.split(",")) for item in outline.split()]
        self.assertEqual(len(points), 4)
        self.assertAlmostEqual(points[0][1] - points[3][1], 5.0)
        self.assertAlmostEqual(points[1][1] - points[2][1], 15.0)

    def test_interpreter_declares_psr_02_capability(self):
        capability = BrushStrokeSvgInterpreter().describe_capability()
        self.assertEqual(capability["input_versions"], ["0.2"])
        self.assertIn("brush_stroke", capability["supported_primitives"])

    def test_interpreter_handles_mixed_legacy_and_brush_operations(self):
        score = make_score()
        score["operations"].insert(0, {
            "id": "ridge", "role": "mountain", "primitive": "polyline",
            "geometry": {"points": [[0.0, 0.4], [0.4, 0.2], [0.8, 0.4]]},
            "style": {"stroke": "#555555", "stroke_width": 2, "fill": None, "opacity": 1},
        })
        result = BrushStrokeSvgInterpreter().interpret(score)
        self.assertEqual(len(result.trace), 2)
        self.assertIn("<polyline", result.output)
        self.assertIn('<polygon data-id="brush-mark"', result.output)


if __name__ == "__main__":
    unittest.main()
