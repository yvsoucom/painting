# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import json
import unittest
from pathlib import Path

from painting.layer2.psr import load_score
from painting.layer3.coordinator import MultiResourceCoordinator
from painting.layer3.registry import (
    CapabilityCompatibilityError,
    CapabilityNotFoundError,
    CapabilityRegistry,
    CapabilityRegistryError,
)
from painting.layer3.scene_graph import SceneGraphInterpreter
from painting.layer3.svg import SvgInterpreter

ROOT = Path(__file__).resolve().parents[1]


class NarrowInterpreter:
    capability_id = "painting.test.narrow"

    def describe_capability(self):
        return {
            "capability_id": self.capability_id,
            "version": "0.1.0",
            "input_notation": "PSR",
            "input_versions": ["0.1"],
            "output_media_type": "image/svg+xml",
            "deterministic": True,
            "supported_primitives": ["ellipse"],
            "limitations": [],
        }

    def interpret(self, score):
        raise RuntimeError("simulated implementation fault")


class FaultyInterpreter(NarrowInterpreter):
    def describe_capability(self):
        contract = super().describe_capability()
        contract["output_media_type"] = "application/x-test-failure"
        contract["supported_primitives"] = ["polyline", "polygon", "ellipse", "rect"]
        return contract


class CapabilityRegistryTests(unittest.TestCase):
    def test_register_and_discover_two_capabilities(self):
        registry = CapabilityRegistry([SvgInterpreter(), SceneGraphInterpreter()])
        self.assertEqual(
            {item["capability_id"] for item in registry.describe()},
            {"painting.svg.reference", "painting.scene_graph.reference"},
        )

    def test_duplicate_capability_is_rejected(self):
        registry = CapabilityRegistry([SvgInterpreter()])
        with self.assertRaises(CapabilityRegistryError):
            registry.register(SvgInterpreter())

    def test_missing_output_capability_is_reported(self):
        registry = CapabilityRegistry([SvgInterpreter()])
        with self.assertRaises(CapabilityNotFoundError):
            registry.select(
                notation="PSR", notation_version="0.1",
                output_media_type="image/png", required_primitives={"polygon"},
            )

    def test_notation_version_mismatch_is_reported(self):
        registry = CapabilityRegistry([SvgInterpreter()])
        with self.assertRaises(CapabilityNotFoundError):
            registry.select(
                notation="PSR", notation_version="9.9",
                output_media_type="image/svg+xml", required_primitives={"polygon"},
            )

    def test_incompatible_primitive_set_is_reported(self):
        registry = CapabilityRegistry([NarrowInterpreter()])
        with self.assertRaises(CapabilityCompatibilityError):
            registry.select(
                notation="PSR", notation_version="0.1",
                output_media_type="image/svg+xml", required_primitives={"polygon"},
            )


class MultiResourceCoordinatorTests(unittest.TestCase):
    def setUp(self):
        self.score = load_score(ROOT / "examples" / "first-misty-landscape.psr.json")
        self.registry = CapabilityRegistry([SvgInterpreter(), SceneGraphInterpreter()])
        self.coordinator = MultiResourceCoordinator(self.registry)

    def test_one_score_is_executed_by_two_resources(self):
        result = self.coordinator.execute(self.score, [
            {"name": "visual", "output_media_type": "image/svg+xml"},
            {"name": "structure", "output_media_type": "application/json"},
        ])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(len(result["results"]), 2)
        self.assertEqual(result["results"][0]["capability_id"], "painting.svg.reference")
        self.assertEqual(result["results"][1]["capability_id"], "painting.scene_graph.reference")
        self.assertEqual(result["score_operation_count"], len(self.score["operations"]))
        self.assertEqual(json.loads(result["results"][1]["output"])["title"], self.score["title"])

    def test_partial_failure_preserves_successful_output_and_error(self):
        registry = CapabilityRegistry([SvgInterpreter(), FaultyInterpreter()])
        result = MultiResourceCoordinator(registry).execute(self.score, [
            {"name": "visual", "output_media_type": "image/svg+xml"},
            {"name": "broken", "output_media_type": "application/x-test-failure"},
        ])
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["results"][0]["status"], "completed")
        self.assertEqual(result["results"][1]["status"], "failed")
        self.assertIn("simulated implementation fault", result["results"][1]["error"]["message"])

    def test_all_missing_capabilities_yield_failed_status(self):
        result = self.coordinator.execute(self.score, [
            {"name": "raster", "output_media_type": "image/png"},
        ])
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["results"][0]["error"]["type"], "CapabilityNotFoundError")

    def test_empty_requirements_are_rejected(self):
        with self.assertRaises(ValueError):
            self.coordinator.execute(self.score, [])


if __name__ == "__main__":
    unittest.main()
