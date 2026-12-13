# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import unittest
from copy import deepcopy

from painting.layer1.notation_engineering import (
    BRUSHWORK_GAP, ConstrainedNotationEngineer, NotationEngineeringError,
    identify_notation_gaps, propose_extension, validate_brush_stroke_operation,
    validate_extension_candidate,
)

EXAMPLE = {
    "id": "mist-brushstroke-01", "role": "other", "primitive": "brush_stroke",
    "geometry": {
        "points": [[0.12, 0.62], [0.28, 0.57], [0.46, 0.60], [0.67, 0.48], [0.88, 0.43]],
        "pressure": [0.2, 0.55, 0.9, 0.62, 0.25],
    },
    "style": {"stroke": "#4B514B", "stroke_width": 12, "fill": None, "opacity": 0.82},
}


class NotationGapTests(unittest.TestCase):
    def test_known_brushwork_gap_is_identified_with_evidence(self):
        report = identify_notation_gaps([BRUSHWORK_GAP])[0]
        self.assertEqual(report["status"], "identified")
        self.assertEqual(report["base_notation"], "PSR 0.1")
        self.assertTrue(report["evidence"])

    def test_unknown_gap_is_not_claimed_as_identified(self):
        report = identify_notation_gaps(["autonomous_perspective_reasoning"])[0]
        self.assertEqual(report["status"], "unclassified")

    def test_gap_inputs_are_type_checked(self):
        with self.assertRaises(NotationEngineeringError):
            identify_notation_gaps("not-an-array")


class NotationProposalTests(unittest.TestCase):
    def test_candidate_is_generated_for_identified_gap(self):
        gap = identify_notation_gaps([BRUSHWORK_GAP])[0]
        candidate = propose_extension(gap)
        candidate["validation_example"] = deepcopy(EXAMPLE)
        report = validate_extension_candidate(candidate)
        self.assertTrue(report["valid"])
        self.assertEqual(report["target_version"], "0.2")
        self.assertEqual(report["status"], "validated_candidate_not_registered")

    def test_candidate_rejects_modified_primitive_contract(self):
        gap = identify_notation_gaps([BRUSHWORK_GAP])[0]
        candidate = propose_extension(gap)
        candidate["validation_example"] = deepcopy(EXAMPLE)
        candidate["primitive"]["geometry_fields"] = ["points"]
        with self.assertRaises(NotationEngineeringError):
            validate_extension_candidate(candidate)

    def test_candidate_requires_traceable_gap_provenance(self):
        gap = identify_notation_gaps([BRUSHWORK_GAP])[0]
        candidate = propose_extension(gap)
        candidate["validation_example"] = deepcopy(EXAMPLE)
        candidate["source_gap_report"]["status"] = "unclassified"
        with self.assertRaises(NotationEngineeringError):
            validate_extension_candidate(candidate)

    def test_unknown_gap_cannot_be_proposed(self):
        gap = identify_notation_gaps(["unknown"])[0]
        with self.assertRaises(NotationEngineeringError):
            propose_extension(gap)

    def test_brush_stroke_requires_matching_pressure_samples(self):
        bad = deepcopy(EXAMPLE)
        bad["geometry"]["pressure"].pop()
        with self.assertRaises(NotationEngineeringError):
            validate_brush_stroke_operation(bad)

    def test_brush_stroke_rejects_out_of_range_coordinates(self):
        bad = deepcopy(EXAMPLE)
        bad["geometry"]["points"][0][0] = 1.2
        with self.assertRaises(NotationEngineeringError):
            validate_brush_stroke_operation(bad)

    def test_brush_stroke_rejects_invalid_pressure_and_fill(self):
        bad_pressure = deepcopy(EXAMPLE)
        bad_pressure["geometry"]["pressure"][0] = -0.1
        with self.assertRaises(NotationEngineeringError):
            validate_brush_stroke_operation(bad_pressure)
        bad_fill = deepcopy(EXAMPLE)
        bad_fill["style"]["fill"] = "#FFFFFF"
        with self.assertRaises(NotationEngineeringError):
            validate_brush_stroke_operation(bad_fill)

    def test_engineering_cycle_keeps_unknown_gap_unresolved(self):
        result = ConstrainedNotationEngineer().run([BRUSHWORK_GAP, "unknown_gap"], EXAMPLE)
        self.assertEqual(result["results"][0]["status"], "validated_candidate_not_registered")
        self.assertEqual(result["results"][1]["status"], "unresolved")


if __name__ == "__main__":
    unittest.main()
