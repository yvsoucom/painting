# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import json
import tempfile
import unittest
from pathlib import Path

from painting.layer1.agent import NotationGapError, RuleBasedLandscapeAgent
from painting.layer1.cli import main as agent_cli_main

ROOT = Path(__file__).resolve().parents[1]


class Layer1BaselineTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((ROOT / "examples" / "tasks" / "misty-landscape.task.json").read_text(encoding="utf-8"))
        self.agent = RuleBasedLandscapeAgent()

    def test_agent_authors_valid_score_and_executes_it(self):
        result = self.agent.run(self.task)
        self.assertEqual(result.notation_system, "PSR 0.1")
        self.assertEqual(result.score["title"], self.task["title"])
        self.assertEqual(len(result.score["operations"]), 5)
        self.assertEqual(len(result.interpretation.trace), 5)
        self.assertEqual(result.interpretation.capability_id, "painting.svg.reference")

    def test_agent_is_deterministic_for_same_task(self):
        first = self.agent.run(self.task)
        second = self.agent.run(self.task)
        self.assertEqual(first.score, second.score)
        self.assertEqual(first.interpretation.output, second.interpretation.output)

    def test_agent_selects_scene_graph_interpreter_when_requested(self):
        task = dict(self.task)
        task["output_format"] = "scene_graph_json"
        result = self.agent.run(task)
        graph = json.loads(result.interpretation.output)
        self.assertEqual(result.interpretation.capability_id, "painting.scene_graph.reference")
        self.assertEqual(graph["scene_graph_version"], "0.1")
        self.assertEqual(len(graph["objects"]), len(result.score["operations"]))

    def test_agent_cli_can_write_scene_graph_json(self):
        with tempfile.TemporaryDirectory() as directory:
            task = dict(self.task)
            task["output_format"] = "scene_graph_json"
            task_path = Path(directory) / "task.json"
            task_path.write_text(json.dumps(task), encoding="utf-8")
            score_path = Path(directory) / "score.json"
            output_path = Path(directory) / "scene-graph.json"
            self.assertEqual(agent_cli_main(["run", str(task_path), "--score-output", str(score_path), "--output", str(output_path)]), 0)
            self.assertEqual(json.loads(output_path.read_text(encoding="utf-8"))["scene_graph_version"], "0.1")

    def test_unsupported_element_produces_notation_gap_proposal(self):
        task = dict(self.task)
        task["elements"] = list(self.task["elements"]) + ["bird"]
        with self.assertRaises(NotationGapError) as caught:
            self.agent.run(task)
        self.assertEqual(caught.exception.proposals[0]["element"], "bird")
        self.assertEqual(caught.exception.proposals[0]["status"], "proposed_not_validated")


if __name__ == "__main__":
    unittest.main()
