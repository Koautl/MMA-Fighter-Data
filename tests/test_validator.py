import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
VALIDATOR = ROOT / "tools" / "validate_dataset.py"


class DatasetValidatorTests(unittest.TestCase):
    def run_validator(self, path):
        return subprocess.run(
            [sys.executable, str(VALIDATOR), str(path)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_real_dataset_passes(self):
        result = self.run_validator(ROOT / "fighters.json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("records: 4407", result.stdout)
        self.assertIn("validation: passed", result.stdout)

    def test_optional_missing_values_are_warnings(self):
        result = self.run_validator(ROOT / "tests" / "fixtures" / "valid.json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("validation: passed", result.stdout)

    def test_invalid_fixture_fails(self):
        result = self.run_validator(ROOT / "tests" / "fixtures" / "invalid.json")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("validation: failed", result.stdout)
        self.assertIn("duplicate profileUrl", result.stdout)
        self.assertIn("must be str", result.stdout)
        self.assertIn("must be bool", result.stdout)


if __name__ == "__main__":
    unittest.main()
