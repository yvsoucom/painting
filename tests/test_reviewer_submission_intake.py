# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_reviewer_submissions import DIMENSIONS
from scripts.intake_reviewer_submissions import intake_submissions

IMAGE_IDS = {"painting-001", "painting-002", "painting-003", "painting-004"}

def valid_submission(reviewer_id):
    return {
        "submission_version": "0.1",
        "reviewer_id": reviewer_id,
        "rubric_version": "0.1",
        "completed_at": "2026-12-13T12:00:00Z",
        "independent_review_confirmed": True,
        "images": [{
            "image_id": image_id,
            "ratings": [{"dimension": dimension, "score": 3, "rationale": "Synthetic intake fixture."} for dimension in sorted(DIMENSIONS)],
            "overall_notes": "",
            "missing_dimensions": [],
        } for image_id in sorted(IMAGE_IDS)],
    }


class ReviewerSubmissionIntakeTests(unittest.TestCase):
    def test_intake_preserves_original_bytes_and_records_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "incoming.json"
            raw = (json.dumps(valid_submission("reviewer_a"), indent=2) + "\n").encode("utf-8")
            source.write_bytes(raw)
            manifest = root / "private" / "intake-manifest.json"
            output = root / "private" / "raw"
            result = intake_submissions([source], manifest, output, IMAGE_IDS)
            stored = output / "reviewer_a.json"
            self.assertEqual(stored.read_bytes(), raw)
            self.assertEqual(result["accepted"], 1)
            data = json.loads(manifest.read_text(encoding="utf-8"))
            self.assertEqual(data["submissions"][0]["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(data["submissions"][0]["byte_size"], len(raw))

    def test_duplicate_reviewer_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "incoming.json"
            source.write_text(json.dumps(valid_submission("reviewer_a")), encoding="utf-8")
            manifest = root / "private" / "intake-manifest.json"
            output = root / "private" / "raw"
            intake_submissions([source], manifest, output, IMAGE_IDS)
            with self.assertRaisesRegex(ValueError, "already been received"):
                intake_submissions([source], manifest, output, IMAGE_IDS)

    def test_intake_supports_expanded_ten_image_review_manifest(self):
        image_ids = {f"painting-{index:03d}" for index in range(1, 11)}
        record = valid_submission("reviewer_ten")
        record["images"] = [{
            "image_id": image_id,
            "ratings": [{"dimension": dimension, "score": 4, "rationale": "Synthetic intake fixture."} for dimension in sorted(DIMENSIONS)],
            "overall_notes": "",
            "missing_dimensions": [],
        } for image_id in sorted(image_ids)]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "ten-image.json"
            source.write_text(json.dumps(record), encoding="utf-8")
            result = intake_submissions([source], root / "private" / "manifest.json", root / "private" / "raw", image_ids)
            self.assertEqual(result["accepted"], 1)

    def test_invalid_reviewer_id_is_rejected_before_any_file_is_written(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, second = root / "first.json", root / "second.json"
            first.write_text(json.dumps(valid_submission("reviewer_ok")), encoding="utf-8")
            second.write_text(json.dumps(valid_submission("../escape")), encoding="utf-8")
            output = root / "private" / "raw"
            with self.assertRaisesRegex(ValueError, "reviewer_id"):
                intake_submissions([first, second], root / "private" / "manifest.json", output, IMAGE_IDS)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
