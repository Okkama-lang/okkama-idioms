#!/usr/bin/env python3
"""Replay OI-036 candidate applications in ordinary mode."""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "corpus/fundamentals/semantic-failure"
CASES = json.loads((ROOT / "replay.json").read_text())["cases"]


def invoke(command, cwd, env):
    return subprocess.run([str(x) for x in command], cwd=cwd, env=env,
                          capture_output=True, timeout=60, check=False)


def run(command, cwd, env):
    result = invoke(command, cwd, env)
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


def require_absent_effects(cwd, item, label):
    for name in item.get("absent_paths", []):
        if (cwd / name).exists():
            raise SystemExit(f"{label}: unexpected side effect {name}")


def verify_rejection(command, cwd, env, case, item, label):
    result = invoke(command, cwd, env)
    actual = (result.stdout + result.stderr).decode(errors="replace").replace(
        str(case) + "/", ""
    )
    expected = (case / item["diagnostic"]).read_text()
    if result.returncode != 1 or actual != expected:
        raise SystemExit(f"{label}: expected exit 1 and exactly {expected!r}; "
                         f"got exit {result.returncode} and {actual!r}")
    print(f"EXPECTED COMPILER REJECTION {label}: {actual.strip()}")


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
    builds = positives = rejections = wrong_runs = fatal_runs = 0
    with tempfile.TemporaryDirectory(prefix="oi-036-") as tmp:
        root = Path(tmp)
        print(run([compiler, "env"], root, env).decode().strip())
        print(run([vm, "--version"], root, env).decode().strip())
        for ref, (folder, variants) in CASES.items():
            if args.case and ref not in args.case:
                continue
            case = ROOT / folder
            counts = {}
            for item in variants:
                if "diagnostic" in item:
                    continue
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
                if "diagnostic" in item:
                    verify_rejection([compiler, "check", *paths], work, env,
                                     case, item, label)
                    rejections += 1
                    continue
                artifact = work / "main.spb"
                run([compiler, "check", *paths], work, env)
                run([compiler, "build", *paths, "-o", artifact], work, env)
                run([vm, "check", artifact], work, env)
                builds += 1
                oracle = (case / item["oracle"]).read_bytes()
                wrong_path = item.get("known_wrong_stdout")
                observed = (case / wrong_path).read_bytes() if wrong_path else oracle
                if wrong_path and observed == oracle:
                    raise SystemExit(f"{label}: the bad observation must differ from the oracle")
                for engine, engine_env in engines:
                    for entry, command in (
                        ("source", [compiler, "run", *paths]),
                        ("bytecode", [vm, artifact]),
                    ):
                        run_dir = work / f"{engine}-{entry}"
                        run_dir.mkdir()
                        argv = [*command, *item.get("args", [])]
                        route = f"{label}/{engine}/{entry}"
                        if "exit" in item:
                            if wrong_path or item["exit"] == 0:
                                raise SystemExit(f"{label}: contradictory fatal fixture definition")
                            result = invoke(argv, run_dir, engine_env)
                            if result.returncode != item["exit"]:
                                raise SystemExit(f"{route}: expected exit {item['exit']}, "
                                                 f"got {result.returncode}\n{result.stderr!r}")
                            require_stdout(result.stdout, oracle, route + "/stdout")
                            diagnostic = result.stderr.replace((str(case) + "/").encode(), b"")
                            require_stdout(diagnostic, (case / item["stderr"][entry]).read_bytes(),
                                           route + "/stderr")
                            require_absent_effects(run_dir, item, route)
                            fatal_runs += 1
                            continue
                        actual = run(argv, run_dir, engine_env)
                        if wrong_path and actual == oracle:
                            raise SystemExit(f"{route}: the wrong design escaped the oracle")
                        require_stdout(actual, observed, route)
                        require_absent_effects(run_dir, item, route)
                        if wrong_path:
                            wrong_runs += 1
                        else:
                            positives += 1
                verdict = ("EXPECTED FATAL EXECUTION" if "exit" in item else
                           "EXPECTED ORACLE FAILURE" if wrong_path else "PASS")
                print(f"{verdict} {label} (source + bytecode; JIT + interpreter)")
    print(f"{builds} source checks, {builds} builds, {builds} bytecode checks; "
          f"{positives} exact-output passes, {wrong_runs} behavioral rejections, "
          f"{fatal_runs} verified fatal executions, {rejections} exact compiler rejections")


if __name__ == "__main__":
    main()
