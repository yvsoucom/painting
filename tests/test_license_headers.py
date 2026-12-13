# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class LicenseHeaderTests(unittest.TestCase):
    def test_all_python_files_have_mit_and_copyright_headers(self):
        excluded = {".git", ".venv", "venv", "__pycache__"}
        python_files = [
            path for path in ROOT.rglob("*.py")
            if not any(part in excluded for part in path.parts)
        ]
        self.assertTrue(python_files, "No Python files found")
        expected = (
            "# SPDX-License-Identifier: MIT\n"
            "# Copyright (c) 2025-2026 Lican Huang\n"
        )
        missing = [
            str(path.relative_to(ROOT))
            for path in python_files
            if not path.read_text(encoding="utf-8").startswith(expected)
        ]
        self.assertEqual([], missing, f"Missing MIT headers: {missing}")


if __name__ == "__main__":
    unittest.main()
