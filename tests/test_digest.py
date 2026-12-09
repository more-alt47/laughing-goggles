import json
from pathlib import Path
import subprocess
import sys
import unittest


class ErrorDigestTest(unittest.TestCase):
    def test_ignores_successes_in_error_view(self):
        project = Path(__file__).resolve().parents[1]
        result = subprocess.check_output(
            [sys.executable, "app.py", "sample.json", "--errors-only"], cwd=project, text=True
        )
        self.assertEqual(json.loads(result), {
            "requests": 1, "methods": {"GET": 1}, "status_classes": {"4xx": 1},
        })
