#!/usr/bin/env python3
"""Replay OI-064 candidate applications in ordinary mode (no -t)."""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "corpus/fundamentals/semantic-fakes"
CASES = json.loads((ROOT / "replay.json").read_text())["cases"]


def capture(command, cwd, env):
    return subprocess.run([str(x) for x in command], cwd=cwd, env=env,
                          capture_output=True, timeout=60, check=False)


def run(command, cwd, env):
    result = capture(command, cwd, env)
    if result.returncode or result.stderr:
        raise SystemExit(f"{command}: exit {result.returncode}\n"
                         + (result.stdout + result.stderr).decode(errors="replace"))
    return result.stdout


def require_stdout(actual, expected, label):
    if actual != expected:
        diff = "".join(difflib.unified_diff(
            expected.decode().splitlines(keepends=True),
            actual.decode(errors="replace").splitlines(keepends=True),
            "expected", "actual",
        ))
        raise SystemExit(f"{label}: stdout mismatch\n{diff or repr(actual)}")


def require_diagnostic(result, expected, label):
    lines = result.stderr.decode(errors="replace").splitlines()
    cause = next((i for i, line in enumerate(lines) if line == "Caused by:"), len(lines))
    # Compare the top error and its immediate cause, not mode-specific stack frames.
    actual = lines[:1] + lines[cause:cause + 2]
    if result.returncode != 1 or result.stdout or actual != expected:
        raise SystemExit(f"{label}: expected causal diagnostic, exit {result.returncode}\n"
                         + (result.stdout + result.stderr).decode(errors="replace"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("okkama", "sparrow", "stdlib"):
        parser.add_argument("--" + option, required=True, type=Path)
    parser.add_argument("--case", choices=CASES, action="append")
    args = parser.parse_args()
    compiler, vm, std = (x.resolve(strict=True) for x in
                         (args.okkama, args.sparrow, args.stdlib))
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("OKKAMA_", "SPARROW_CORE_"))}
    env.update(OKKAMA_STDLIB_DIR=str(std), LC_ALL="C")
    engines = (("JIT", env), ("interpreter", dict(env, SPARROW_CORE_INTERPRET="1")))
    builds = positive = negative = diagnostics = 0
    with tempfile.TemporaryDirectory(prefix="oi-064-") as tmp:
        root = Path(tmp)
        print(run([compiler, "env"], root, env).decode().strip())
        print(run([vm, "--version"], root, env).decode().strip())
        for ref, (folder, variants) in CASES.items():
            if args.case and ref not in args.case:
                continue
            case = ROOT / folder
            counts = {}
            for item in variants:
                for path in item["sources"]:
                    counts[path] = counts.get(path, 0) + 1
            for path, count in sorted(counts.items()):
                if count > 1:
                    print(f"{ref} shared {path} SHA-256 "
                          f"{hashlib.sha256((case / path).read_bytes()).hexdigest()}")
            for item in variants:
                label = f'{ref}/{item["name"]}'
                work = root / label.replace("/", "-")
                work.mkdir()
                paths = [case / source for source in item["sources"]]
                diagnostic_path = item.get("diagnostic")
                diagnostic = (case / diagnostic_path).read_text().splitlines() if diagnostic_path else None
                oracle = (case / item["oracle"]).read_bytes() if diagnostic is None else b""
                bad_path = item.get("known_wrong_stdout")
                observed = (case / bad_path).read_bytes() if bad_path else oracle
                if bad_path and observed == oracle:
                    raise SystemExit(f"{label}: the negative observation must differ from the normative oracle")
                artifact = work / "main.spb"
                run([compiler, "check", *paths], work, env)
                run([compiler, "build", *paths, "-o", artifact], work, env)
                run([vm, "check", artifact], work, env)
                builds += 1
                for engine, engine_env in engines:
                    for entry, command in (
                        ("source", [compiler, "run", *paths]),
                        ("bytecode", [vm, artifact]),
                    ):
                        # Isolate stores and other process-local artifacts per run.
                        run_dir = work / f"{engine}-{entry}"
                        run_dir.mkdir()
                        if diagnostic is not None:
                            require_diagnostic(capture(command, run_dir, engine_env), diagnostic,
                                               f"{label}/{engine}/{entry}")
                            diagnostics += 1
                            continue
                        actual = run(command, run_dir, engine_env)
                        if bad_path and actual == oracle:
                            raise SystemExit(f"{label}/{engine}/{entry}: invalid fake escaped the oracle")
                        require_stdout(actual, observed, f"{label}/{engine}/{entry}")
                        if bad_path:
                            negative += 1
                        else:
                            positive += 1
                verdict = ("EXPECTED CAUSAL DIAGNOSTIC" if diagnostic is not None else
                           "EXPECTED ORACLE FAILURE" if bad_path else "PASS")
                print(f"{verdict} {label} (source + bytecode; JIT + interpreter)")
    print(f"{builds} source checks, {builds} builds, {builds} bytecode checks; "
          f"{positive} positive executions, {negative} negative executions "
          f"rejected by the behavioral oracle, {diagnostics} causal diagnostics")


if __name__ == "__main__":
    main()
