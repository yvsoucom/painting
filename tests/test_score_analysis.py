# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import unittest
from painting.layer3.score_analysis import analyze_score_v0_2


def sample_score():
    return {
        "psr_version": "0.2", "title": "Analysis fixture",
        "canvas": {"width": 100, "height": 100, "background": "#FFFFFF"},
        "operations": [
            {"id": "mountain", "role": "mountain", "primitive": "polygon",
             "geometry": {"points": [[0.1,0.2],[0.5,0.1],[0.8,0.4],[0.1,0.2]]},
             "style": {"stroke":"#000000","stroke_width":1,"fill":"#777777","opacity":0.5}},
            {"id": "ink-line", "role": "tree", "primitive": "brush_stroke",
             "geometry": {"points": [[0.1,0.5],[0.4,0.5],[0.4,0.9]], "pressure":[0.2,0.6,1.0]},
             "style": {"stroke":"#000000","stroke_width":10,"fill":None,"opacity":0.8}},
        ],
    }


class ScoreAnalysisTests(unittest.TestCase):
    def test_counts_bounds_and_order(self):
        result = analyze_score_v0_2(sample_score())
        self.assertEqual(result["operation_count"], 2)
        self.assertEqual(result["role_counts"], {"mountain": 1, "tree": 1})
        self.assertEqual(result["primitive_counts"], {"brush_stroke": 1, "polygon": 1})
        self.assertEqual(result["role_spatial_bounds"]["mountain"]["bbox_normalized"], [0.1,0.1,0.8,0.4])
        self.assertEqual(result["role_spatial_bounds"]["tree"]["operation_sequences"], [1])

    def test_pressure_length_and_ink_proxy(self):
        result = analyze_score_v0_2(sample_score())["brushwork"]
        self.assertEqual(result["stroke_count"], 1)
        self.assertEqual(result["sample_count"], 3)
        self.assertEqual(result["mean_pressure"], 0.6)
        self.assertAlmostEqual(result["centerline_length_px"], 70.0)
        self.assertAlmostEqual(result["estimated_ink_footprint_px2_proxy"], 352.0)

    def test_polygon_area_proxy_and_limits(self):
        result = analyze_score_v0_2(sample_score())
        self.assertAlmostEqual(result["filled_polygon_area_px2_proxy"], 375.0)
        self.assertTrue(any("No aesthetic quality" in item for item in result["interpretation_limits"]))

    def test_invalid_score_is_rejected(self):
        score = sample_score()
        score["operations"][0]["geometry"]["points"][0][0] = -0.1
        with self.assertRaises(ValueError):
            analyze_score_v0_2(score)


if __name__ == "__main__":
    unittest.main()
