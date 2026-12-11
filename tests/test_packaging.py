import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class PackagingTests(unittest.TestCase):
    def test_console_script_points_at_cli_main(self):
        text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIsNotNone(re.search(r'(?m)^uai\s*=\s*"uai\.cli:main"$', text))


if __name__ == "__main__":
    unittest.main()
