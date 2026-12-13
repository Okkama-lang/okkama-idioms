#!/usr/bin/env python3
"""Replay OI-038 candidate applications in ordinary mode."""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "corpus/fundamentals/failure-boundaries"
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


def verify_effects(cwd, case, item, label):
    for name in item.get("absent_paths", []):
        if (cwd / name).exists():
            raise SystemExit(f"{label}: unexpected side effect {name}")
    witnesses = {name: value.encode() for name, value in item.get("file_contents", {}).items()}
    witnesses.update({name: (case / oracle).read_bytes()
                      for name, oracle in item.get("file_oracles", {}).items()})
    for name, expected in witnesses.items():
        path = cwd / name
        if not path.is_file():
            raise SystemExit(f"{label}: missing effect witness {name}")
        require_stdout(path.read_bytes(), expected, f"{label}/{name}")


def normalize_stderr(data, case, paths, std, run_dir):
    for path in paths:
        data = data.replace(str(path).encode(), path.name.encode())
    data = data.replace((str(std) + "/").encode(), b"<stdlib>/")
    for root in sorted({str(run_dir.resolve()), str(run_dir)}, key=len, reverse=True):
        data = data.replace((root + "/").encode(), b"<work>/")
    return data.replace((str(case) + "/").encode(), b"")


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
    builds = positives = rejections = wrong_runs = wrong_diagnostics = 0
    nonzero = {"diagnostic": 0, "terminal": 0, "fatal": 0}
    with tempfile.TemporaryDirectory(prefix="oi-038-") as tmp:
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
                paths = [(case / source).resolve(strict=True) for source in item["sources"]]
                if not all(path.is_relative_to(ROOT) for path in paths):
                    raise SystemExit(f"{label}: a source escaped the corpus")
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
                                raise SystemExit(f"{label}: contradictory nonzero fixture definition")
                            result = invoke(argv, run_dir, engine_env)
                            if result.returncode != item["exit"]:
                                raise SystemExit(f"{route}: expected exit {item['exit']}, "
                                                 f"got {result.returncode}\n{result.stderr!r}")
                            require_stdout(result.stdout, oracle, route + "/stdout")
                            diagnostic = normalize_stderr(result.stderr, case, paths, std, run_dir)
                            require_stdout(diagnostic, (case / item["stderr"][entry]).read_bytes(),
                                           route + "/stderr")
                            verify_effects(run_dir, case, item, route)
                            if "expected_primary" in item:
                                primary = diagnostic.partition(b"\n")[0]
                                matches = primary == item["expected_primary"].encode()
                                if matches == item.get("wrong_primary", False):
                                    raise SystemExit(f"{route}: unexpected primary-classification result "
                                                     f"for {primary!r}")
                            if item.get("wrong_primary"):
                                wrong_diagnostics += 1
                            else:
                                nonzero[item.get("classification", "diagnostic")] += 1
                            continue
                        actual = run(argv, run_dir, engine_env)
                        if wrong_path and actual == oracle:
                            raise SystemExit(f"{route}: the wrong design escaped the oracle")
                        require_stdout(actual, observed, route)
                        verify_effects(run_dir, case, item, route)
                        if wrong_path:
                            wrong_runs += 1
                        else:
                            positives += 1
                verdict = ("EXPECTED DIAGNOSTIC COUNTEREXAMPLE" if item.get("wrong_primary") else
                           "VERIFIED " + item.get("classification", "diagnostic").upper() + " EXIT"
                           if "exit" in item else
                           "EXPECTED ORACLE FAILURE" if wrong_path else "PASS")
                print(f"{verdict} {label} (source + bytecode; JIT + interpreter)")
    print(f"{builds} source checks, {builds} builds, {builds} bytecode checks; "
          f"{positives} exact-output passes, {wrong_runs} behavioral rejections, "
          f"{wrong_diagnostics} diagnostic counterexamples, "
          f"{nonzero['diagnostic']} diagnostic exits, {nonzero['terminal']} terminal exits, "
          f"{nonzero['fatal']} fatal executions, {rejections} exact compiler rejections")


if __name__ == "__main__":
    main()
