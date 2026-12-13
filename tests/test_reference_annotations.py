# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from painting.knowledge.annotations import AnnotationValidationError, validate_annotation_record
from scripts.acquire_met_references import download_reference_images

ROOT = Path(__file__).resolve().parents[1]


def metadata_only_record():
    return {
        "annotation_version": "0.1",
        "reference_id": "met-1986-267-62",
        "source": {
            "institution": "The Metropolitan Museum of Art",
            "object_page": "https://www.metmuseum.org/art/collection/search/36177",
            "image_uri": "https://collectionapi.metmuseum.org/api/collection/v1/iiif/36177/2206134/main-image",
            "rights": "Public Domain",
        },
        "review_status": "metadata_only",
        "evaluation_split": "unassigned",
        "curatorial_interpretations": [],
        "human_annotations": [],
        "model_inferences": [],
    }


class ReferenceAnnotationTests(unittest.TestCase):
    def test_annotation_schema_and_metadata_template_are_valid_json(self):
        schema = json.loads((ROOT / "schema" / "annotation-0.1.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["annotation_version"]["const"], "0.1")
        templates = sorted((ROOT / "examples" / "annotations").glob("*.annotation.json"))
        self.assertEqual(len(templates), 4)
        for path in templates:
            template = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(template["review_status"], "metadata_only")
            self.assertEqual(validate_annotation_record(template), template)

    def test_human_and_model_evidence_are_kept_in_separate_fields(self):
        record = metadata_only_record()
        record["review_status"] = "annotated"
        record["human_annotations"] = [{
            "annotation_id": "h1", "annotator_id": "reviewer-a", "rubric_version": "0.1",
            "created_at": "2026-12-13T00:00:00Z", "confidence": 0.8, "rationale": "Visible evidence only.",
            "observations": [{"dimension": "composition", "description": "A broad open area occupies the upper right."}],
            "regions": [{"region_id": "r1", "bbox_normalized": [0.4, 0.1, 0.5, 0.4], "description": "Open area"}],
        }]
        record["model_inferences"] = [{
            "inference_id": "m1", "model_name": "example-model", "model_version": "1",
            "method": "image-captioning", "created_at": "2026-12-13T00:00:00Z",
            "confidence": 0.4, "observations": ["Possible mountain forms"],
        }]
        self.assertIs(validate_annotation_record(record), record)

    def test_metadata_only_cannot_contain_inferred_or_human_labels(self):
        record = metadata_only_record()
        record["model_inferences"] = [{"inference_id": "x"}]
        with self.assertRaises(AnnotationValidationError):
            validate_annotation_record(record)

    def test_region_bounds_must_fit_canvas(self):
        record = metadata_only_record()
        record["review_status"] = "annotated"
        record["human_annotations"] = [{
            "annotation_id": "h1", "annotator_id": "a", "rubric_version": "0.1",
            "created_at": "2026-12-13T00:00:00Z", "confidence": 0.5, "rationale": "test",
            "observations": [], "regions": [{"region_id": "r", "bbox_normalized": [0.8, 0.8, 0.4, 0.4], "description": "bad"}],
        }]
        with self.assertRaises(AnnotationValidationError):
            validate_annotation_record(record)


class ReferenceAcquisitionTests(unittest.TestCase):
    def test_download_records_sha256_and_does_not_mutate_source_manifest(self):
        payload = b"\xff\xd8\xfffake-jpeg-payload"
        class Headers:
            def get(self, key, default=""):
                return "image/jpeg" if key == "Content-Type" else default
        class Response:
            headers = Headers()
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self, limit):
                return payload

        source = {
            "dataset_id": "test",
            "items": [{
                "id": "met-test-1",
                "image_uri": "https://collectionapi.metmuseum.org/api/collection/v1/iiif/1/2/main-image",
                "image_downloaded": False,
                "annotation_status": "metadata_only",
                "evaluation_split": "unassigned",
            }],
        }
        with tempfile.TemporaryDirectory() as directory:
            result = download_reference_images(source, Path(directory), opener=lambda *a, **k: Response())
            saved = Path(directory) / "met-test-1.jpg"
            self.assertEqual(saved.read_bytes(), payload)
            self.assertEqual(result["items"][0]["sha256"], "8b09f90a51520ada8deb12395bfae67a822a4eb104ebda65a15f6aa36efaeaec")
            self.assertFalse(source["items"][0]["image_downloaded"])
            self.assertTrue(result["items"][0]["image_downloaded"])


    def test_acquired_reference_images_match_committed_sha256_manifest(self):
        manifest = json.loads((ROOT / "knowledge" / "reference-set-v0.1.acquired.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["acquisition"]["images_downloaded"], 4)
        self.assertEqual(len(manifest["items"]), 4)
        for item in manifest["items"]:
            image_path = ROOT / item["local_path"]
            self.assertTrue(image_path.is_file(), item["id"])
            data = image_path.read_bytes()
            self.assertEqual(len(data), item["byte_size"], item["id"])
            self.assertEqual(hashlib.sha256(data).hexdigest(), item["sha256"], item["id"])
            self.assertEqual(item["annotation_status"], "metadata_only")
            self.assertEqual(item["evaluation_split"], "unassigned")


    def test_visual_ratings_follow_versioned_ordinal_rubric(self):
        record = metadata_only_record()
        record["review_status"] = "annotated"
        record["human_annotations"] = [{
            "annotation_id": "h1", "annotator_id": "reviewer-a", "rubric_version": "0.1",
            "created_at": "2026-12-13T00:00:00Z", "confidence": 0.8, "rationale": "Visible evidence only.",
            "observations": [], "regions": [],
            "ratings": [{"dimension": "composition_coherence", "score": 4, "rationale": "Major masses form a readable hierarchy."}],
        }]
        self.assertIs(validate_annotation_record(record), record)

    def test_visual_rating_rejects_out_of_range_and_duplicate_dimensions(self):
        record = metadata_only_record()
        record["review_status"] = "annotated"
        base = {"dimension": "composition_coherence", "score": 4, "rationale": "Evidence."}
        record["human_annotations"] = [{
            "annotation_id": "h1", "annotator_id": "reviewer-a", "rubric_version": "0.1",
            "created_at": "2026-12-13T00:00:00Z", "confidence": 0.8, "rationale": "Visible evidence only.",
            "observations": [], "regions": [],
            "ratings": [dict(base, score=6)],
        }]
        with self.assertRaises(AnnotationValidationError):
            validate_annotation_record(record)
        record["human_annotations"][0]["ratings"] = [base, dict(base)]
        with self.assertRaises(AnnotationValidationError):
            validate_annotation_record(record)

    def test_non_met_host_is_rejected(self):
        source = {"items": [{"id": "safe-id", "image_uri": "https://example.com/image.jpg"}]}
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                download_reference_images(source, Path(directory), opener=lambda *a, **k: None)


if __name__ == "__main__":
    unittest.main()
