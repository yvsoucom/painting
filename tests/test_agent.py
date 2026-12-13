import json
import tempfile
import unittest
from pathlib import Path

from painting.layer1.agent import NotationGapError, RuleBasedLandscapeAgent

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

    def test_unsupported_element_produces_notation_gap_proposal(self):
        task = dict(self.task)
        task["elements"] = list(self.task["elements"]) + ["bird"]
        with self.assertRaises(NotationGapError) as caught:
            self.agent.run(task)
        self.assertEqual(caught.exception.proposals[0]["element"], "bird")
        self.assertEqual(caught.exception.proposals[0]["status"], "proposed_not_validated")


if __name__ == "__main__":
    unittest.main()
