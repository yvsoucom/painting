# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import unittest
from copy import deepcopy

from painting.layer1.knowledge_notation import (
    KnowledgeNotationError,
    analyze_knowledge_coverage,
)


def entry(**overrides):
    value = {
        "knowledge_id": "pk-001",
        "topic": "composition_and_spatial_relations",
        "statement": "Synthetic test-only statement.",
        "knowledge_type": "human_task_instruction",
        "source": "synthetic test fixture",
        "provider": "test fixture",
        "date_recorded": "2026-12-14",
        "scope": "test only",
        "confidence": "unspecified",
        "limitations": "Not painting knowledge; test fixture only.",
        "intended_use": "exercise coverage mapping",
    }
    value.update(overrides)
    return value


class KnowledgeNotationCoverageTests(unittest.TestCase):
    def test_empty_knowledge_base_is_valid_and_reports_no_findings(self):
        report = analyze_knowledge_coverage({"knowledge_base_id": "empty", "entries": []})
        self.assertTrue(report["empty_knowledge_base"])
        self.assertEqual(report["knowledge_entry_count"], 0)
        self.assertEqual(report["summary"], {"partial": 0, "unsupported": 0, "unmapped": 0})
        self.assertEqual(report["candidate_requirements"], [])

    def test_known_topic_is_partial_and_preserves_provenance(self):
        report = analyze_knowledge_coverage({"entries": [entry()]})
        result = report["entry_results"][0]
        self.assertEqual(result["coverage"], "partial")
        self.assertEqual(result["provenance"]["source"], "synthetic test fixture")
        self.assertTrue(result["features"])
        self.assertIn("not full semantic", report["policy"]["coverage_semantics"])

    def test_unsupported_topic_produces_unapproved_requirement(self):
        report = analyze_knowledge_coverage({
            "entries": [entry(topic="paper_and_material_interaction")]
        })
        proposal = report["candidate_requirements"][0]
        self.assertEqual(proposal["status"], "candidate_requirement_notation_gap_unvalidated")
        self.assertFalse(proposal["schema_change_authorized"])
        self.assertEqual(proposal["knowledge_ids"], ["pk-001"])

    def test_unknown_topic_is_unmapped_not_assumed_unsupported(self):
        report = analyze_knowledge_coverage({"entries": [entry(topic="unlisted_topic")]})
        self.assertEqual(report["entry_results"][0]["coverage"], "unmapped")
        self.assertEqual(report["summary"]["unmapped"], 1)
        self.assertEqual(report["candidate_requirements"][0]["status"], "requires_layer1_analysis")

    def test_duplicate_knowledge_ids_are_rejected(self):
        with self.assertRaises(KnowledgeNotationError):
            analyze_knowledge_coverage({"entries": [entry(), entry()]})

    def test_missing_provenance_field_is_rejected(self):
        bad = deepcopy(entry())
        del bad["source"]
        with self.assertRaises(KnowledgeNotationError):
            analyze_knowledge_coverage({"entries": [bad]})

    def test_report_is_deterministic(self):
        resource = {"knowledge_base_id": "test", "entries": [entry()]}
        self.assertEqual(analyze_knowledge_coverage(resource), analyze_knowledge_coverage(resource))


if __name__ == "__main__":
    unittest.main()
