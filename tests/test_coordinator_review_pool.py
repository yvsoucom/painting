# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import hashlib
import io
import json
import shutil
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
    reconstruct,
)


ROOT = Path(__file__).resolve().parents[1]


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


    def test_reconstructs_manifest_key_and_reviewer_zip_end_to_end(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "knowledge").mkdir()
            (root / "experiments").mkdir()
            (root / "data/reference_images").mkdir(parents=True)
            shutil.copy2(
                ROOT / "knowledge/annotation-rubric-v0.1.json",
                root / "knowledge/annotation-rubric-v0.1.json",
            )
            shutil.copy2(
                ROOT / "experiments/human-annotation-rubric-v0.1.md",
                root / "experiments/human-annotation-rubric-v0.1.md",
            )

            baseline_items = []
            for reference_id in EXPECTED_BASELINE_IDS:
                payload = ("baseline-image-" + reference_id).encode()
                filename = reference_id + ".jpg"
                (root / "data/reference_images" / filename).write_bytes(payload)
                baseline_items.append({
                    "id": reference_id,
                    "local_path": "data/reference_images/" + filename,
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "byte_size": len(payload),
                })
            baseline_path = root / "knowledge/reference-set-v0.1.acquired.json"
            baseline_path.write_text(json.dumps({"items": baseline_items}), encoding="utf-8")

            candidate_items = []
            nested_buffer = io.BytesIO()
            candidate_payloads = {}
            for reference_id in EXPECTED_CANDIDATE_IDS:
                payload = ("candidate-image-" + reference_id).encode()
                filename = reference_id + ".jpg"
                relative = "data/reference_images_v0.2/" + filename
                candidate_payloads[relative] = payload
                candidate_items.append({
                    "id": reference_id,
                    "local_path": relative,
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "byte_size": len(payload),
                })
            with zipfile.ZipFile(nested_buffer, "w") as nested:
                nested.writestr(CANDIDATE_MANIFEST, json.dumps({"items": candidate_items}))
                for name, payload in candidate_payloads.items():
                    nested.writestr(name, payload)
            artifact_path = root / "acquisition-artifact.zip"
            with zipfile.ZipFile(artifact_path, "w") as outer:
                outer.writestr(NESTED_ARCHIVE, nested_buffer.getvalue())

            result = reconstruct(
                root,
                baseline_path,
                artifact_path,
                root / "private/coordinator-review-v0.2",
                expected_artifact_sha256=hashlib.sha256(artifact_path.read_bytes()).hexdigest(),
            )
            self.assertEqual(result["image_count"], 10)
            self.assertTrue(Path(result["manifest_path"]).is_file())
            self.assertTrue(Path(result["identity_key_path"]).is_file())
            self.assertTrue(Path(result["reviewer_pack_path"]).is_file())
            key = json.loads(Path(result["identity_key_path"]).read_text(encoding="utf-8"))
            self.assertEqual(
                [row["image_id"] for row in key["aliases"]],
                [f"painting-{index:03d}" for index in range(1, 11)],
            )


if __name__ == "__main__":
    unittest.main()
