# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.build_blinded_review_pack import build_blinded_review_pack

ROOT = Path(__file__).resolve().parents[1]


class BlindedReviewPackTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / "knowledge" / "reference-set-v0.1.acquired.json").read_text(encoding="utf-8"))

    def build(self, directory, manifest=None):
        return build_blinded_review_pack(
            manifest or self.manifest,
            ROOT / "knowledge" / "annotation-rubric-v0.1.json",
            ROOT / "experiments" / "human-annotation-rubric-v0.1.md",
            ROOT,
            Path(directory) / "review-pack.zip",
            Path(directory) / "private" / "identity-key.json",
        )

    def test_pack_is_blinded_and_identity_key_is_separate(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.build(directory)
            pack = Path(result["output_zip"])
            key = Path(result["identity_key_path"])
            self.assertTrue(pack.is_file())
            self.assertTrue(key.is_file())
            with zipfile.ZipFile(pack) as archive:
                names = archive.namelist()
                self.assertEqual(len([name for name in names if name.startswith("images/")]), 4)
                self.assertIn("rubric.json", names)
                self.assertIn("review-template.json", names)
                contents = "\n".join(archive.read(name).decode("utf-8") for name in names if name.endswith(".json") or name.endswith(".md"))
                for sensitive in ("Wu Tao", "Wu Xizai", "Ming dynasty", "1986.267.62", "51552", "curatorial_note"):
                    self.assertNotIn(sensitive, contents)
                template = json.loads(archive.read("review-template.json"))
                self.assertEqual([row["image_id"] for row in template["images"]], ["painting-001", "painting-002", "painting-003", "painting-004"])
                self.assertTrue(all(not row["ratings"] for row in template["images"]))
            key_data = json.loads(key.read_text(encoding="utf-8"))
            self.assertEqual(len(key_data["aliases"]), 4)
            self.assertIn("Wu Tao", json.dumps(key_data, ensure_ascii=False))

    def test_pack_rejects_checksum_mismatch(self):
        manifest = json.loads(json.dumps(self.manifest))
        manifest["items"][0]["sha256"] = "0" * 64
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                self.build(directory, manifest)


if __name__ == "__main__":
    unittest.main()
