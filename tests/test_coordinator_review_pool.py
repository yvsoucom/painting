# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import unittest

from scripts.reconstruct_review_pool_v0_2 import (
    EXPECTED_BASELINE_IDS,
    EXPECTED_CANDIDATE_IDS,
    combine_review_manifests,
)


class CoordinatorReviewPoolTests(unittest.TestCase):
    def test_combines_in_exact_ten_image_order(self):
        baseline = {"items": [{"id": item} for item in EXPECTED_BASELINE_IDS]}
        candidates = {"items": [{"id": item} for item in EXPECTED_CANDIDATE_IDS]}
        merged = combine_review_manifests(baseline, candidates)
        self.assertEqual(
            [item["id"] for item in merged["items"]],
            EXPECTED_BASELINE_IDS + EXPECTED_CANDIDATE_IDS,
        )
        self.assertEqual(merged["version"], "review-pool-0.2")

    def test_rejects_reordered_baseline(self):
        baseline = {"items": [{"id": item} for item in reversed(EXPECTED_BASELINE_IDS)]}
        candidates = {"items": [{"id": item} for item in EXPECTED_CANDIDATE_IDS]}
        with self.assertRaisesRegex(ValueError, "baseline order/IDs"):
            combine_review_manifests(baseline, candidates)

    def test_rejects_duplicate_or_missing_candidate_order(self):
        baseline = {"items": [{"id": item} for item in EXPECTED_BASELINE_IDS]}
        candidates = {"items": [{"id": item} for item in EXPECTED_CANDIDATE_IDS[:-1]]}
        with self.assertRaisesRegex(ValueError, "candidate order/IDs"):
            combine_review_manifests(baseline, candidates)


if __name__ == "__main__":
    unittest.main()
