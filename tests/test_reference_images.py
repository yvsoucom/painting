# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

from __future__ import annotations
import hashlib
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from painting.layer3.reference_images import analyze_reference_image, verify_reference_manifest


class ReferenceImageTests(unittest.TestCase):
    def _fixture(self, root: Path, name: str = "sample.png") -> tuple[Path, dict]:
        path = root / name
        image = Image.new("L", (32, 24), 255)
        for y in range(6, 18):
            for x in range(8, 24):
                image.putpixel((x, y), 0)
        image.save(path, format="PNG")
        data = path.read_bytes()
        item = {
            "id": "sample-1", "image_downloaded": True,
            "local_path": name, "sha256": hashlib.sha256(data).hexdigest(),
            "byte_size": len(data), "media_type": "image/png",
        }
        return path, {"dataset_id": "test", "version": "0.1", "items": [item]}

    def test_empty_manifest_is_rejected(self):
        with self.assertRaises(ValueError):
            verify_reference_manifest({"items": []})

    def test_manifest_integrity_reports_dimensions_and_digest(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            _, manifest = self._fixture(root)
            report = verify_reference_manifest(manifest, root)
            self.assertTrue(report["valid"])
            self.assertEqual(report["verified_count"], 1)
            self.assertEqual(report["items"][0]["width"], 32)
            self.assertEqual(report["items"][0]["height"], 24)

    def test_manifest_detects_checksum_and_size_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            _, manifest = self._fixture(root)
            manifest["items"][0]["sha256"] = "0" * 64
            manifest["items"][0]["byte_size"] += 1
            report = verify_reference_manifest(manifest, root)
            self.assertFalse(report["valid"])
            self.assertTrue(any("SHA-256 mismatch" in e for e in report["errors"]))
            self.assertTrue(any("byte_size mismatch" in e for e in report["errors"]))

    def test_manifest_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            _, manifest = self._fixture(Path(temp))
            manifest["items"][0]["local_path"] = "../outside.png"
            report = verify_reference_manifest(manifest, Path(temp))
            self.assertFalse(report["valid"])
            self.assertTrue(any("must stay within" in e for e in report["errors"]))

    def test_pixel_features_are_deterministic_and_bounded(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path, _ = self._fixture(root)
            first = analyze_reference_image(path, "sample-1")
            second = analyze_reference_image(path, "sample-1")
            self.assertEqual(first, second)
            self.assertEqual(first["image"]["width"], 32)
            self.assertGreater(first["thresholded_dark_occupancy"]["ratio"], 0)
            self.assertLess(first["thresholded_dark_occupancy"]["ratio"], 1)
            self.assertEqual(len(first["coarse_dark_occupancy_grid"]["values"]), 4)
            self.assertEqual(len(first["coarse_dark_occupancy_grid"]["values"][0]), 4)
            self.assertGreaterEqual(first["edge_density"]["ratio"], 0)
            self.assertLessEqual(first["edge_density"]["ratio"], 1)

    def test_grid_size_is_bounded(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path, _ = self._fixture(root)
            with self.assertRaises(ValueError):
                analyze_reference_image(path, "sample-1", grid_size=17)


if __name__ == "__main__":
    unittest.main()
