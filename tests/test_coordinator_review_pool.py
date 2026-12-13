# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.reconstruct_review_pool_v0_2 import (
    EXPECTED_BASELINE_IDS,
    EXPECTED_CANDIDATE_IDS,
    CANDIDATE_MANIFEST,
    NESTED_ARCHIVE,
    combine_review_manifests,
    load_candidate_artifact,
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


    def test_loads_nested_acquisition_artifact_in_manifest_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest_items = []
            image_entries = {}
            for reference_id in EXPECTED_CANDIDATE_IDS:
                filename = reference_id + ".jpg"
                relative = "data/reference_images_v0.2/" + filename
                manifest_items.append({"id": reference_id, "local_path": relative})
                image_entries[relative] = ("image-bytes-" + reference_id).encode()
            manifest = {"items": manifest_items}
            nested_buffer = io.BytesIO()
            with zipfile.ZipFile(nested_buffer, "w") as nested:
                nested.writestr(CANDIDATE_MANIFEST, json.dumps(manifest))
                for name, payload in image_entries.items():
                    nested.writestr(name, payload)
            outer_path = root / "artifact.zip"
            with zipfile.ZipFile(outer_path, "w") as outer:
                outer.writestr(NESTED_ARCHIVE, nested_buffer.getvalue())
            digest = hashlib.sha256(outer_path.read_bytes()).hexdigest()
            extracted = load_candidate_artifact(
                outer_path, root / "candidate-images", expected_sha256=digest
            )
            self.assertEqual(
                [item["id"] for item in extracted["items"]], EXPECTED_CANDIDATE_IDS
            )
            for item in extracted["items"]:
                self.assertTrue(Path(item["local_path"]).is_file())

    def test_rejects_wrong_artifact_digest(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "artifact.zip"
            artifact.write_bytes(b"not-the-approved-artifact")
            with self.assertRaisesRegex(ValueError, "artifact SHA-256 mismatch"):
                load_candidate_artifact(artifact, Path(directory) / "images")


if __name__ == "__main__":
    unittest.main()
