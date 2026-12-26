import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class Pilot(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name)

    def command(self, mode="run", *options, status=0):
        r = subprocess.run([sys.executable, str(Path(__file__).with_name("runner.py")),
                            mode, "--out", str(self.out), *options],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, status, r.stderr)
        return json.loads(r.stdout) if r.stdout else None

    def test_full_matrix_and_report(self):
        self.assertEqual(self.command(), {"completed": 48})
        before = (self.out / "evidence.jsonl").read_bytes()
        csv = (self.out / "review.csv").read_text().splitlines()[1:]
        self.assertEqual(sum(int(row.split(",")[-1]) for row in csv), 48)
        self.command("report")
        self.assertEqual((self.out / "evidence.jsonl").read_bytes(), before)

    def test_resume_never_reissues_completed_or_uncertain(self):
        self.assertEqual(self.command("run", "--limit", "2"), {"completed": 2, "planned": 46})
        self.command("run", "--inject", "interrupt", status=75)
        evidence = self.out / "p1-v01" / "raw.txt"
        mtime = evidence.stat().st_mtime_ns
        self.assertEqual(self.command(), {"completed": 47, "unknown": 1})
        self.assertEqual(evidence.stat().st_mtime_ns, mtime)
        self.assertFalse((self.out / "p1-v03" / "raw.txt").exists())

    def test_failure_is_not_a_score(self):
        for injected in ("invalid", "outage", "timeout"):
            self.command("run", "--limit", "1", "--inject", injected)
        self.assertEqual(self.command(), {"completed": 45, "invalid_output": 1,
                                          "timeout": 1, "outage": 1})
        self.assertIn("p1-v01,invalid_output,\n", (self.out / "review.csv").read_text())

    def test_plan_and_changed_input(self):
        self.assertEqual(self.command("run", "--limit", "0"), {"planned": 48})
        inputfile = self.out / "packets.json"
        inputfile.write_text(json.dumps([{"brief": "changed", "files": {"main.ok":"// sample"}}]*12))
        self.command("run", "--packets", str(inputfile), status=2)

    def test_cross_excludes_self_and_replays_simulated_routes(self):
        self.assertEqual(self.command("run", "--cross"), {"completed": 36})
        manifest = json.loads((self.out / "manifest.json").read_text())
        for job in manifest["jobs"]:
            reviewer, case = int(job[1]), int(job[-2:])
            self.assertNotEqual(reviewer, (case - 1) % 4 + 1)
        path = self.out / "routes.jsonl"
        before = path.read_bytes()
        events = [json.loads(line) for line in before.splitlines()]
        self.assertEqual(len(events), 72)
        self.assertTrue(all(e["simulated"] for e in events))
        self.command("report")
        self.assertEqual(path.read_bytes(), before)

    def test_run_budget_survives_resume(self):
        self.command("run", "--budget", "3", "--limit", "2")
        self.assertEqual(self.command(), {"completed": 3, "planned": 45})
        self.assertEqual(self.command(), {"completed": 3, "planned": 45})
        self.command("run", "--budget", "4", status=2)

    def test_packet_boundary(self):
        self.command("run", "--limit", "1")
        packet = json.loads((self.out / "p1-v01" / "packet.json").read_text())
        self.assertEqual(set(packet), {"brief", "files"})
        manifest = json.loads((self.out / "manifest.json").read_text())
        self.assertNotIn("files", manifest)
        self.assertNotIn("score", packet)


if __name__ == "__main__":
    unittest.main()
