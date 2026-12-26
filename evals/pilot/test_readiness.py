import fcntl
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import adjudicate
import providers
import runner

import test_runner


class ProviderContracts(unittest.TestCase):
    def test_exact_invocations_and_budget(self):
        for profile, (provider, model) in providers.MODELS.items():
            argv = providers.invocation(profile, "/bin/provider", "/isolated", ".1")
            self.assertEqual(argv[argv.index("--model") + 1], model)
            self.assertEqual(argv[argv.index("--effort") + 1], "high")
            if provider == "claude":
                self.assertIn("--no-session-persistence", argv)
            else:
                self.assertIn("--ephemeral", argv)
        with self.assertRaises(ValueError):
            providers.invocation("opus", "/bin/provider", "/isolated", "NaN")
        with self.assertRaises(KeyError):
            providers.invocation("other", "/bin/provider", "/isolated", "1")

    def test_reject_swapped_model(self):
        first = {"type": "assistant", "message": {"model": "claude-opus-5-6"}}
        last = {"type": "result", "subtype": "success", "result": "{}"}
        data = '\n'.join(map(json.dumps, [first, last]))
        self.assertEqual(providers.transcript("opus", data)["answer"], "{}")
        with self.assertRaises(ValueError):
            providers.transcript("sonnet", data)

    def test_codex_does_not_claim_attestation(self):
        data = '\n'.join(map(json.dumps, [{"type": "item.completed",
            "item": {"type": "agent_message", "text": "{}"}}, {"type": "turn.completed"}]))
        self.assertEqual(providers.transcript("sol", data)["observed_models"], [])

    def test_quarantines_invalid_fixture_and_does_not_overwrite(self):
        with TemporaryDirectory() as root:
            job = Path(root) / "trial"
            raw = b"not valid JSON"
            record = providers.ingest_fixture("opus", raw, job)
            self.assertEqual(record["status"], "invalid_transcript")
            self.assertEqual((job / "raw.jsonl").read_bytes(), raw)
            with self.assertRaises(FileExistsError):
                providers.ingest_fixture("opus", b"replacement", job)
            self.assertEqual((job / "raw.jsonl").read_bytes(), raw)

    def test_score_contract(self):
        packet = {"files": {"main.ok": "x;"}}
        answer = {"score": 10, "file": "main.ok", "line": 1, "evidence": "rule"}
        self.assertEqual(runner.parse(json.dumps(answer), packet, 10), answer)
        with self.assertRaises(ValueError):
            runner.parse(json.dumps(answer), packet)
        for value in ("IE", "N/A"):
            answer["score"] = value
            self.assertEqual(runner.parse(json.dumps(answer), packet)["score"], value)


class Adjudication(unittest.TestCase):
    def test_frozen_approval_by_digest_and_reason_separation(self):
        pilot = test_runner.Pilot()
        pilot.setUp()
        self.addCleanup(pilot.doCleanups)
        plan_file = pilot.out / "manifest.json"
        scales = pilot.out / "scales.json"
        scales.write_text(json.dumps([2] * 9 + [10] * 3))
        pilot.command("run", "--scales", str(scales))
        plan = runner.load(plan_file)
        entries = [{"packet_sha256": plan["packet_digests"][f"p1-v{i:02d}"],
                    "criterion": "OI-002" if i < 10 else "D-08",
                    "status": "approved" if i != 11 else "disputed",
                    "include_in_accuracy": i != 11, "score": i % 3}
                   for i in range(1, 13)]
        registry = {"packets_sha256": plan["packets_sha256"], "entries": entries}
        report = adjudicate.compare(pilot.out, registry, {"p1-v01": "unsound"})
        self.assertEqual(report["comparison"]["excluded"], 4)
        self.assertEqual(report["comparison"]["numeric_match"], 44)
        self.assertEqual(report["comparison"]["matched_reason_unsound"], 1)
        self.assertEqual(report["comparison"]["matched_reason_unreviewed"], 43)
        self.assertIsNone(report["normative_accuracy"])
        with self.assertRaises(ValueError):
            adjudicate.compare(pilot.out, {**registry, "packets_sha256": "other"}, {})

        with (pilot.out / ".lock").open("r") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(BlockingIOError):
                adjudicate.compare(pilot.out, registry, {})
        state = pilot.out / "p1-v01" / "state.json"
        record = runner.load(state)
        del record["raw_sha256"]
        state.write_text(json.dumps(record))
        with self.assertRaisesRegex(ValueError, "digest state"):
            adjudicate.compare(pilot.out, registry, {})
        state.write_text(json.dumps({"status": "timeout", "result": record["result"]}))
        with self.assertRaisesRegex(ValueError, "result state"):
            adjudicate.compare(pilot.out, registry, {})
