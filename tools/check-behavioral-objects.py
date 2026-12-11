#!/usr/bin/env python3
"""Replay candidate examples against their independent, fixed stdout oracles."""
import argparse
import difflib
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "corpus" / "fundamentals" / "behavioral-objects"
SCENARIOS = (
    "semantic-naming", "type-overloading", "arity-overloading",
    "implementation-encapsulation", "distinct-behaviors",
    "role-contracts", "behavioral-composition",
)


def run(command, cwd, env):
    result = subprocess.run([str(a) for a in command], cwd=cwd, env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, timeout=60)
    if result.returncode:
        raise SystemExit(f"{command}: exit {result.returncode}\n" +
                         (result.stdout + result.stderr).decode(errors="replace"))
    return result.stdout


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for option in ("okkama", "sparrow", "stdlib"):
        ap.add_argument("--" + option, type=Path, required=True)
    args = ap.parse_args()
    compiler, vm, std = (item.resolve(strict=True) for item in (args.okkama, args.sparrow, args.stdlib))
    env = dict(os.environ, OKKAMA_STDLIB_DIR=str(std), LC_ALL="C")
    for key in list(env):
        if key.startswith("SPARROW_CORE_"):
            env.pop(key)
    with tempfile.TemporaryDirectory(prefix="oi-001-") as d:
        work = Path(d)
        print(run([compiler, "env"], work, env).decode().strip())
        print(run([vm, "--version"], work, env).decode().strip())
        print(f"Stdlib override: {std}")
        checks = builds = verified = executions = 0
        for name in SCENARIOS:
            case = CORPUS / name
            oracle = (case / "expected.txt").read_bytes()
            if not oracle or not oracle.endswith(b"\n"):
                raise SystemExit(f"{name}: missing or unterminated oracle")
            for variant in ("before", "after"):
                source = case / f"{variant}.ok"
                bytecode = work / f"{name}-{variant}.spb"
                run([compiler, "check", source], work, env)
                checks += 1
                run([compiler, "build", source, "-o", bytecode], work, env)
                builds += 1
                run([vm, "check", bytecode], work, env)
                verified += 1
                for engine, engine_env in (("JIT", env), ("interpreter", dict(env, SPARROW_CORE_INTERPRET="1"))):
                    actual = run([vm, bytecode], work, engine_env)
                    if actual != oracle:
                        delta = difflib.unified_diff(oracle.decode().splitlines(), actual.decode(errors="replace").splitlines(),
                                                     "independent oracle", "actual", lineterm="")
                        raise SystemExit(f"{name}/{variant}/{engine}:\n" + "\n".join(delta))
                    executions += 1
            print(f"PASS {name}: before/after agree with {len(oracle.splitlines())} fixed oracle rows (JIT + interpreter)")
    print(f"{checks} checks, {builds} builds, {verified} bytecode checks, {executions} exact-output executions")


if __name__ == "__main__":
    main()
