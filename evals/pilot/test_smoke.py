import json
from pathlib import Path
import sys
import tempfile
import unittest

import smoke


STUB = """
import json, sys
from pathlib import Path
profile, model, effort, route = sys.argv[1:]
assert effort == "high"
assert "greenhouse" in sys.stdin.read()
Path(route).write_text(json.dumps({
    "job": profile, "source": "local_process", "binary_sha256": "0"*64,
    "command": ["okkama", "agents", "evaluate", "D-08"], "exit_code": 0,
    "stdout_bytes": 10, "stdout_sha256": "a"*64}) + "\\n")
answer = json.dumps({"score": 8, "file": "src/watering.ok", "line": 5, "evidence": "Fixture"})
if profile in ("opus", "sonnet"):
    print(json.dumps({"type": "assistant", "message": {"model": model}}))
    print(json.dumps({"type": "result", "subtype": "success", "result": answer, "usage": {"input_tokens": 2}}))
else:
    print(json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": answer}}))
    print(json.dumps({"type": "turn.completed", "usage": {"input_tokens": 2}}))
"""


class Smoke(unittest.TestCase):
    def test_skip_and_persistent_attempt_boundary(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            exe = root / "fixture"
            exe.write_text("#!" + sys.executable + "\n" + STUB)
            exe.chmod(0o700)
            smoke.run_attempt(root, "opus", exe, None, 10)
            self.assertEqual(smoke.report(root)["started"], 0)
            for profile, (_, model) in smoke.MODELS.items():
                token = root / (profile + ".json")
                token.write_text(json.dumps({"profile": profile, "model": model, "effort": "high",
                    "billing": "included_only", "supplemental_usd": "0",
                    "isolation": "guide_only_verified", "guide_commit": smoke.GUIDE_COMMIT,
                    "guide_sha256": "0"*64, "transport_sha256": smoke.file_hash(exe),
                    "verified_at": smoke.stamp(), "run_directory": str(root.resolve())}))
                token.chmod(0o600)
                smoke.run_attempt(root, profile, exe, token, 10)
            other = root / "other-series"
            other.mkdir()
            smoke.run_attempt(other, "sol", exe, token, 10)
            self.assertEqual(smoke.report(other)["started"], 0)
            snapshot = smoke.report(root)
            self.assertEqual(snapshot["started"], 4)
            self.assertEqual(snapshot["successful"], 4)
            self.assertEqual(snapshot["profiles"]["astra"]["observed_models"], [])
            self.assertIsNone(snapshot["profiles"]["sonnet"]["additional_subscription_cost_usd"])
            for profile in smoke.MODELS:
                smoke.run_attempt(root, profile, exe, None, 10)
            self.assertEqual(smoke.report(root), snapshot)
            record = root / "sol" / "state.json"
            original = smoke.load(record)
            missing_stream = {**original, "streams": {k: v for k, v in original["streams"].items() if k != "stdout"}}
            smoke.save(record, smoke.encode(missing_stream))
            with self.assertRaises(ValueError):
                smoke.report(root)
            smoke.save(record, smoke.encode({**original, "prompt_sha256": "wrong"}))
            with self.assertRaises(ValueError):
                smoke.report(root)
            smoke.save(record, smoke.encode(original))
            (root / "sol" / "stdout").write_text("modified")
            with self.assertRaises(ValueError):
                smoke.report(root)

    def test_orphan_reservation_is_never_reused(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / "opus").mkdir()
            smoke.run_attempt(root, "opus", Path("bad"), None, 2)
            self.assertEqual(smoke.report(root)["started"], 1)
            self.assertEqual(smoke.report(root)["profiles"]["opus"]["status"], "unknown")
