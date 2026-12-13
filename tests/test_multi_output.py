# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import unittest
from pathlib import Path

from painting.layer1.agent import RuleBasedLandscapeAgent
from painting.layer1.multi_output import run_multi_output

ROOT = Path(__file__).resolve().parents[1]


class Layer1MultiOutputTests(unittest.TestCase):
    def setUp(self):
        self.task = {
            "task_version": "0.1",
            "title": "Misty Landscape",
            "canvas": {"width": 640, "height": 480, "background": "#F4F1E8"},
            "layout": "mountains_over_water",
            "elements": ["mountain", "water", "tree", "sun"],
            "output_format": "svg",
        }

    def test_layer1_authors_one_score_and_coordinates_both_outputs(self):
        result = run_multi_output(RuleBasedLandscapeAgent(), self.task)
        self.assertEqual(result["coordination"]["status"], "completed")
        self.assertEqual(result["notation_system"], "PSR 0.1")
        self.assertEqual(len(result["coordination"]["results"]), 2)
        self.assertEqual(
            result["coordination"]["score_operation_count"],
            len(result["score"]["operations"]),
        )

    def test_layer1_can_request_one_output(self):
        result = run_multi_output(
            RuleBasedLandscapeAgent(), self.task, ("scene_graph_json",)
        )
        self.assertEqual(result["coordination"]["status"], "completed")
        self.assertEqual(len(result["coordination"]["results"]), 1)
        self.assertEqual(
            result["coordination"]["results"][0]["capability_id"],
            "painting.scene_graph.reference",
        )

    def test_unknown_output_is_rejected_before_execution(self):
        with self.assertRaises(ValueError):
            run_multi_output(RuleBasedLandscapeAgent(), self.task, ("image/png",))


if __name__ == "__main__":
    unittest.main()
