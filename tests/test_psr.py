# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import copy
import json
import unittest
from pathlib import Path

from painting.psr import PSRValidationError, load_score, render_svg, validate_score

ROOT = Path(__file__).resolve().parents[1]


class PSRTests(unittest.TestCase):
    def setUp(self):
        self.score = load_score(ROOT / "examples" / "first-misty-landscape.psr.json")

    def test_example_is_valid(self):
        self.assertIs(validate_score(self.score), self.score)

    def test_renderer_emits_one_svg_element_per_operation(self):
        svg = render_svg(self.score)
        self.assertEqual(svg.count("<polygon "), 2)
        self.assertEqual(svg.count("<polyline "), 2)
        self.assertEqual(svg.count("<ellipse "), 1)
        self.assertTrue(svg.endswith("</svg>\n"))

    def test_operation_order_is_preserved(self):
        svg = render_svg(self.score)
        self.assertLess(svg.index('data-id="far-mountain"'), svg.index('data-id="water"'))
        self.assertLess(svg.index('data-id="water"'), svg.index('data-id="near-ridge"'))

    def test_score_change_changes_interpreted_output(self):
        changed = copy.deepcopy(self.score)
        changed["operations"][0]["geometry"]["points"][0][0] = 0.10
        self.assertNotEqual(render_svg(self.score), render_svg(changed))

    def test_duplicate_ids_are_rejected(self):
        invalid = copy.deepcopy(self.score)
        invalid["operations"][1]["id"] = invalid["operations"][0]["id"]
        with self.assertRaisesRegex(PSRValidationError, "duplicate"):
            validate_score(invalid)

    def test_out_of_bounds_coordinates_are_rejected(self):
        invalid = copy.deepcopy(self.score)
        invalid["operations"][0]["geometry"]["points"][0][0] = 1.2
        with self.assertRaises(PSRValidationError):
            validate_score(invalid)

    def test_non_string_role_is_rejected_cleanly(self):
        invalid = copy.deepcopy(self.score)
        invalid["operations"][0]["role"] = []
        with self.assertRaises(PSRValidationError):
            validate_score(invalid)

    def test_non_string_primitive_is_rejected_cleanly(self):
        invalid = copy.deepcopy(self.score)
        invalid["operations"][0]["primitive"] = []
        with self.assertRaises(PSRValidationError):
            validate_score(invalid)

    def test_polyline_cannot_have_fill(self):
        invalid = copy.deepcopy(self.score)
        invalid["operations"][2]["style"]["fill"] = "#FFFFFF"
        with self.assertRaisesRegex(PSRValidationError, "fill must be null"):
            validate_score(invalid)


if __name__ == "__main__":
    unittest.main()
