# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import json
import unittest
from pathlib import Path

from painting.layer2.psr import load_score
from painting.layer3.scene_graph import SceneGraphInterpreter

ROOT = Path(__file__).resolve().parents[1]


class SceneGraphInterpreterTests(unittest.TestCase):
    def test_scene_graph_projection_preserves_operation_order_and_roles(self):
        score = load_score(ROOT / "examples" / "first-misty-landscape.psr.json")
        result = SceneGraphInterpreter().interpret(score)
        graph = json.loads(result.output)
        self.assertEqual([item["id"] for item in graph["objects"]],
                         [item["id"] for item in score["operations"]])
        self.assertEqual(graph["objects"][3]["role"], "sun")
        self.assertEqual(len(result.trace), len(score["operations"]))
        self.assertEqual(result.capability_id, "painting.scene_graph.reference")


if __name__ == "__main__":
    unittest.main()
