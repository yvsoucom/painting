# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import unittest

from scripts.analyze_reviewer_submissions import (
    DIMENSIONS, ReviewSubmissionError, analyze_submissions, validate_submission,
)

IMAGE_IDS = {"painting-001", "painting-002", "painting-003", "painting-004"}

def submission(reviewer_id, offset=0):
    rows = []
    for index, image_id in enumerate(sorted(IMAGE_IDS)):
        ratings = []
        for dimension_index, dimension in enumerate(sorted(DIMENSIONS)):
            score = ((index + dimension_index + offset) % 5) + 1
            ratings.append({"dimension": dimension, "score": score, "rationale": "Synthetic fixture only."})
        rows.append({"image_id": image_id, "ratings": ratings, "overall_notes": "", "missing_dimensions": []})
    return {
        "submission_version": "0.1",
        "reviewer_id": reviewer_id,
        "rubric_version": "0.1",
        "completed_at": "2026-12-13T12:00:00Z",
        "independent_review_confirmed": True,
        "images": rows,
    }


class ReviewerSubmissionAnalysisTests(unittest.TestCase):
    def test_two_submissions_produce_pairwise_ordinal_statistics(self):
        result = analyze_submissions([submission("reviewer-a"), submission("reviewer-b", 1)], IMAGE_IDS)
        self.assertEqual(result["reviewer_count"], 2)
        self.assertEqual(result["image_count"], 4)
        self.assertEqual(len(result["pairwise_agreement"]), 5)
        for item in result["pairwise_agreement"]:
            self.assertEqual(item["paired_ratings"], 4)
            self.assertIsInstance(item["raw_agreement"], float)
            self.assertIsInstance(item["quadratic_weighted_cohen_kappa"], float)
        self.assertIn("too few", result["interpretation_warning"])

    def test_missing_dimension_is_explicit_and_reported(self):
        record = submission("reviewer-a")
        for row in record["images"]:
            row["ratings"] = [rating for rating in row["ratings"] if rating["dimension"] != "spatial_legibility"]
            row["missing_dimensions"] = ["spatial_legibility"]
        validated = validate_submission(record, IMAGE_IDS)
        self.assertEqual(validated["images"]["painting-001"]["missing_dimensions"], ["spatial_legibility"])
        result = analyze_submissions([record, submission("reviewer-b")], IMAGE_IDS)
        self.assertEqual(result["missingness_by_reviewer"]["reviewer-a"]["spatial_legibility"]["missing"], 4)

    def test_incomplete_or_unconfirmed_submission_is_rejected(self):
        record = submission("reviewer-a")
        record["images"][0]["ratings"].pop()
        with self.assertRaises(ReviewSubmissionError):
            validate_submission(record, IMAGE_IDS)
        record = submission("reviewer-a")
        record["independent_review_confirmed"] = False
        with self.assertRaises(ReviewSubmissionError):
            validate_submission(record, IMAGE_IDS)

    def test_duplicate_reviewers_and_unknown_images_are_rejected(self):
        with self.assertRaises(ReviewSubmissionError):
            analyze_submissions([submission("same"), submission("same", 1)], IMAGE_IDS)
        record = submission("reviewer-a")
        record["images"][0]["image_id"] = "unknown"
        with self.assertRaises(ReviewSubmissionError):
            validate_submission(record, IMAGE_IDS)

    def test_perfect_constant_agreement_reports_undefined_kappa(self):
        record_a = submission("reviewer-a")
        record_b = submission("reviewer-b")
        for record in (record_a, record_b):
            for row in record["images"]:
                row["ratings"] = [{"dimension": dimension, "score": 3, "rationale": "Synthetic fixture."} for dimension in sorted(DIMENSIONS)]
        result = analyze_submissions([record_a, record_b], IMAGE_IDS)
        self.assertTrue(all(item["raw_agreement"] == 1.0 for item in result["pairwise_agreement"]))
        self.assertTrue(all(item["quadratic_weighted_cohen_kappa"] is None for item in result["pairwise_agreement"]))


if __name__ == "__main__":
    unittest.main()
