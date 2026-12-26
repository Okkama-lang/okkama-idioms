import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import guide


class GuideTest(unittest.TestCase):
    def test_only_allowlisted_routes(self):
        for route in ([], ["--help"], ["idioms", "OI-013", "--accepted"],
                      ["evaluate", "D-08"], ["evaluate", "4.1-4.2"],
                      ["layout", "PL-01"], ["language", "--index"]):
            guide.check_route(route)
        for route in (["init"], ["evaluate", "../../etc"], ["std", "http;sh"],
                      ["idioms", "OI-013", "--force"], ["style", "--", "1"]):
            with self.assertRaises(ValueError):
                guide.check_route(route)

    def test_trace_of_actual_execution_path_and_digest_pinning(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            binary = root / "okkama"
            binary.write_bytes(b"fixture")
            trace = root / "routes.jsonl"
            digest = hashlib.sha256(b"fixture").hexdigest()
            with patch.object(guide.subprocess, "run") as run:
                with self.assertRaises(ValueError):
                    guide.lookup(binary, "wrong", trace, "job1", ["evaluate", "D-08"])
                self.assertFalse(trace.exists())
                run.assert_not_called()
                run.return_value = subprocess.CompletedProcess([], 0, b"guide output", b"")
                self.assertEqual(guide.lookup(binary, digest, trace, "job1", ["evaluate", "D-08"]),
                                 (0, b"guide output", b""))
                run.assert_called_once_with([str(binary), "agents", "evaluate", "D-08"],
                                            capture_output=True, timeout=10, check=False)
                run.side_effect = subprocess.TimeoutExpired([], 10, output=b"partial")
                self.assertEqual(guide.lookup(binary, digest, trace, "job2", ["idioms"])[0], 124)
            first, second = map(json.loads, trace.read_text().splitlines())
            self.assertEqual(first["command"], ["okkama", "agents", "evaluate", "D-08"])
            self.assertEqual(first["stdout_sha256"], hashlib.sha256(b"guide output").hexdigest())
            self.assertEqual(first["exit_code"], 0)
            self.assertTrue(second["timed_out"])
            self.assertIsNone(second["exit_code"])
