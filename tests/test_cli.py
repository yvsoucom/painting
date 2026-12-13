# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

import tempfile
import unittest
from pathlib import Path

from painting.cli import main

ROOT = Path(__file__).resolve().parents[1]


class PSRCLITests(unittest.TestCase):
    def test_validate_command(self):
        self.assertEqual(main(["validate", str(ROOT / "examples" / "first-misty-landscape.psr.json")]), 0)

    def test_render_command_writes_svg(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "nested" / "landscape.svg"
            self.assertEqual(main(["render", str(ROOT / "examples" / "first-misty-landscape.psr.json"), "--output", str(target)]), 0)
            self.assertTrue(target.is_file())
            self.assertIn("<svg", target.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
