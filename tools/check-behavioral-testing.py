#!/usr/bin/env python3
"""Replay native Okkama tests, not standalone demonstrations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "corpus/fundamentals/behavioral-testing"
CASES = json.loads((ROOT / "replay.json").read_text())


def command(argv, work, env, code=0):
    argv = [str(x) for x in argv]
    result = subprocess.run(argv, cwd=work, env=env, capture_output=True,
                            text=True, timeout=60)
    if result.returncode != code or result.stderr:
        raise SystemExit(
            f"{argv}: expected exit {code} and no stderr; got {result.returncode}\n"
            + result.stdout + result.stderr
        )
    return result.stdout


def source_report(stdout, expected, diagnostic):
    report = json.loads(stdout)
    actual = {item["name"]: item["outcome"] for item in report["tests"]}
    failures = {item["name"]: item["failures"] for item in report["tests"]
                if item.get("failures")}
    failed = sum(status == "failed" for status in expected.values())
    totals = dict(tests=len(expected), failed=failed, passed=len(expected) - failed, skipped=0)
    assert report["report"] == "okkama-tests", report
    assert report["passed"] == (failed == 0), report
    assert report["totals"] == totals, report
    assert len(report["tests"]) == len(expected) and actual == expected, report
    assert failures == diagnostic, report


def bytecode_report(stdout, expected, diagnostic):
    reports = re.findall(r"^--- (PASS|FAIL): (.+)$", stdout, re.MULTILINE)
    actual = {name: {"PASS": "passed", "FAIL": "failed"}[status]
              for status, name in reports}
    assert len(reports) == len(expected) and actual == expected, stdout
    assert stdout.splitlines()[-1] == ("FAIL" if diagnostic else "PASS"), stdout
    failures = {}
    name = None
    for line in stdout.splitlines():
        if line.startswith("--- FAIL: "):
            name = line.removeprefix("--- FAIL: ")
            failures[name] = []
        elif line.startswith("    "):
            assert name is not None, stdout
            failures[name].append(line.strip())
        else:
            name = None
    assert failures == diagnostic, stdout


def main():
    if not __debug__:
        raise SystemExit("Run this verification without Python -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("okkama", "sparrow", "stdlib"):
        parser.add_argument("--" + field, required=True, type=Path)
    parser.add_argument("--case", choices=CASES, action="append")
    args = parser.parse_args()
    compiler, vm, std = (item.resolve(strict=True)
                         for item in (args.okkama, args.sparrow, args.stdlib))
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("OKKAMA_", "SPARROW_CORE_"))}
    env.update(OKKAMA_STDLIB_DIR=str(std), LC_ALL="C")
    engines = {"jit": env, "interpreter": dict(env, SPARROW_CORE_INTERPRET="1")}
    matrix = {"positive": 0, "negative": 0}
    test_outcomes = 0
    with tempfile.TemporaryDirectory(prefix="oi-061-") as tmp:
        root = Path(tmp)
        for tool in (compiler, vm):
            print(command([tool, "--version"], root, env).strip(),
                  "sha256", hashlib.sha256(tool.read_bytes()).hexdigest())
        print(command([compiler, "env"], root, env).strip())
        for key, case in CASES.items():
            if args.case and key not in args.case:
                continue
            folder = ROOT / case["dir"]
            test_source = folder / "tests.ok"
            print(f"{key} tests.ok SHA-256 {hashlib.sha256(test_source.read_bytes()).hexdigest()}")
            variants = [(file, file, None) for file in case["variants"]]
            variants += [(control["id"], control["source"], control)
                         for control in case.get("controls", [])]
            for label, model, control in variants:
                work = root / key / label
                work.mkdir(parents=True)
                model = folder / model
                expected = dict.fromkeys(case["tests"], "passed")
                diagnostic = {}
                if control:
                    original = model.read_text()
                    needle, replacement = control["replace"]
                    assert original.count(needle) == 1, (key, label, needle)
                    model = work / model.name
                    model.write_text(original.replace(needle, replacement, 1))
                    diagnostic = control["failures"]
                    assert diagnostic and diagnostic.keys() <= expected.keys(), (key, control)
                    expected.update(dict.fromkeys(diagnostic, "failed"))
                artifact = work / "test.spb"
                command([compiler, "check", "-t", model, test_source], work, env)
                command([compiler, "build", "-t", model, test_source, "-o", artifact], work, env)
                command([vm, "check", artifact], work, env)
                for name, settings in engines.items():
                    code = int(control is not None)
                    prefix = f"{key} {label} {name}"
                    try:
                        source_report(command([compiler, "run", "-t", "--report", "json",
                                               model, test_source], work, settings, code),
                                      expected, diagnostic)
                        bytecode_report(command([vm, "test", artifact], work, settings, code),
                                        expected, diagnostic)
                    except (AssertionError, ValueError) as error:
                        raise SystemExit(f"{prefix}: unexpected native test report: {error}")
                    action = "detected" if control else "passed"
                    print(f"{prefix} source and bytecode {action}"
                          + (f" {diagnostic}" if control else ""))
                    test_outcomes += len(expected) * 2
                matrix["negative" if control else "positive"] += 1
        mode_probe(compiler, vm, root, env, engines)
    print(f"{matrix['positive']} positive + {matrix['negative']} negative suites,"
          f" {sum(matrix.values()) * 4} runs, {test_outcomes} named test outcomes;"
          " separate production/test entry point probe passed")


def mode_probe(compiler, vm, root, env, engines):
    probe = root / "mode.ok"
    probe.write_text('module test_mode_probe;\n'
                     'main() is int { 23; }\n'
                     'test "only in test mode" { test.is(7, 7); }\n')
    normal = root / "normal.spb"
    test = root / "test.spb"
    command([compiler, "build", probe, "-o", normal], root, env)
    command([compiler, "build", "-t", probe, "-o", test], root, env)
    expected = {"only in test mode": "passed"}
    for settings in engines.values():
        assert command([compiler, "run", probe], root, settings, 23) == ""
        assert command([vm, normal], root, settings, 23) == ""
        source_report(command([compiler, "run", "-t", "--report", "json", probe],
                              root, settings), expected, {})
        bytecode_report(command([vm, "test", test], root, settings), expected, {})


if __name__ == "__main__":
    main()
