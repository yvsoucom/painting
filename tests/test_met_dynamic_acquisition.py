# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.acquire_met_references import download_reference_images


class FakeResponse:
    def __init__(self, body: bytes, content_type: str = "application/json"):
        self.body = body
        self.headers = {"Content-Type": content_type}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, limit: int = -1):
        return self.body[:limit]


class MetDynamicAcquisitionTests(unittest.TestCase):
    image_bytes = b"\xff\xd8\xff" + b"test-jpeg-content"

    def _opener(self, is_public_domain: bool = True):
        calls = []

        def opener(request, timeout=30):
            calls.append(request.full_url)
            if "/public/collection/v1/objects/" in request.full_url:
                payload = {
                    "objectID": 12345,
                    "isPublicDomain": is_public_domain,
                    "primaryImage": "https://images.metmuseum.org/CRDImages/as/original/DP-test.jpg",
                    "objectURL": "https://www.metmuseum.org/art/collection/search/12345",
                }
                return FakeResponse(json.dumps(payload).encode("utf-8"))
            return FakeResponse(self.image_bytes, "image/jpeg")

        return opener, calls

    def _manifest(self):
        return {
            "dataset_id": "test",
            "items": [{
                "id": "met-test-12345",
                "met_object_id": 12345,
                "source_page": "https://www.metmuseum.org/art/collection/search/12345",
                "image_downloaded": False,
                "annotation_status": "metadata_only",
                "evaluation_split": "unassigned",
            }],
        }

    def test_resolves_image_only_after_met_api_confirms_public_domain(self):
        with tempfile.TemporaryDirectory() as temp:
            opener, calls = self._opener(True)
            acquired = download_reference_images(self._manifest(), Path(temp), opener)
            item = acquired["items"][0]
            self.assertEqual(len(calls), 2)
            self.assertIn("/public/collection/v1/objects/12345", calls[0])
            self.assertIn("/CRDImages/as/original/DP-test.jpg", calls[1])
            self.assertTrue(item["image_downloaded"])
            self.assertTrue(item["met_api_verified"]["is_public_domain"])
            self.assertEqual(item["sha256"], hashlib.sha256(self.image_bytes).hexdigest())
            self.assertTrue((Path(temp) / "met-test-12345.jpg").is_file())

    def test_refuses_non_public_domain_object_before_image_download(self):
        with tempfile.TemporaryDirectory() as temp:
            opener, calls = self._opener(False)
            with self.assertRaisesRegex(ValueError, "does not confirm public-domain"):
                download_reference_images(self._manifest(), Path(temp), opener)
            self.assertEqual(len(calls), 1)
            self.assertFalse(list(Path(temp).glob("*.jpg")))

    def test_rejects_object_url_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            opener, calls = self._opener(True)

            def mismatched(request, timeout=30):
                response = opener(request, timeout)
                if "/public/collection/v1/objects/" in request.full_url:
                    payload = json.loads(response.body)
                    payload["objectURL"] = "https://www.metmuseum.org/art/collection/search/99999"
                    return FakeResponse(json.dumps(payload).encode("utf-8"))
                return response

            with self.assertRaisesRegex(ValueError, "does not match curated source_page"):
                download_reference_images(self._manifest(), Path(temp), mismatched)
            self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()
