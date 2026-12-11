#!/usr/bin/env python3
"""Replay candidate OI-003 examples against fixed, independent stdout oracles."""
import argparse
import difflib
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "corpus" / "fundamentals" / "valid-by-construction"
PAIR = ("before", "after")
SCENARIOS = {
    "EX-0016": ("construction-invariants", PAIR),
    "EX-0017": ("delayed-validation", PAIR),
    "EX-0018": ("unnecessary-validation-objects", ("before", "after", "meaningful")),
    "EX-0019": ("constructor-overloading", PAIR),
    "EX-0020": ("construction-as-behavior", PAIR),
    "EX-0021": ("constructor-as-business-process", PAIR),
    "EX-0022": ("complex-invariant-validation", PAIR),
    "EX-0023": ("validity-vs-operational-eligibility", PAIR),
    "EX-0024": ("external-failure", PAIR),
    "EX-0025": ("successor-invariants", PAIR),
}


def run(command, cwd, env):
    result = subprocess.run(
        [str(arg) for arg in command], cwd=cwd, env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, timeout=60,
    )
    if result.returncode:
        raise SystemExit(f"{command}: exit {result.returncode}\n" +
                         (result.stdout + result.stderr).decode(errors="replace"))
    return result.stdout


def oracles(case, variants):
    common = case / "expected.txt"
    separate = {v: case / f"{v}.expected.txt" for v in variants}
    if common.exists():
        if any(path.exists() for path in separate.values()):
            raise SystemExit(f"{case.name}: ambiguous oracles (both common and per variant)")
        paths = dict.fromkeys(variants, common)
    else:
        paths = separate
    expected = {}
    for variant, path in paths.items():
        if not path.is_file():
            raise SystemExit(f"{case.name}/{variant}: missing {path.name}")
        data = path.read_bytes()
        if not data or not data.endswith(b"\n"):
            raise SystemExit(f"{case.name}/{variant}: empty or unterminated oracle")
        expected[variant] = data
    return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("okkama", "sparrow", "stdlib"):
        parser.add_argument("--" + option, type=Path, required=True)
    parser.add_argument("--case", choices=SCENARIOS, action="append",
                        help="Replay only this case (repeatable); default: all ten.")
    args = parser.parse_args()
    compiler, vm, std = (item.resolve(strict=True) for item in (args.okkama, args.sparrow, args.stdlib))
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("OKKAMA_", "SPARROW_CORE_"))}
    env.update(OKKAMA_STDLIB_DIR=str(std), LC_ALL="C")
    selected = set(args.case or SCENARIOS)
    checks = builds = verified = executions = 0
    with tempfile.TemporaryDirectory(prefix="oi-003-") as d:
        work = Path(d)
        print(run([compiler, "env"], work, env).decode().strip())
        print(run([vm, "--version"], work, env).decode().strip())
        version_file = std.parent / "VERSION"
        if version_file.is_file():
            print("Bundled stdlib VERSION:", version_file.read_text().strip())
        for ref, (name, variants) in SCENARIOS.items():
            if ref not in selected:
                continue
            case = CORPUS / name
            expected = oracles(case, variants)
            for variant in variants:
                source = case / f"{variant}.ok"
                bytecode = work / f"{ref}-{variant}.spb"
                run([compiler, "check", source], work, env)
                checks += 1
                run([compiler, "build", source, "-o", bytecode], work, env)
                builds += 1
                run([vm, "check", bytecode], work, env)
                verified += 1
                for engine, engine_env in (("JIT", env),
                                           ("interpreter", dict(env, SPARROW_CORE_INTERPRET="1"))):
                    actual = run([vm, bytecode], work, engine_env)
                    if actual != expected[variant]:
                        diff = difflib.unified_diff(
                            expected[variant].decode().splitlines(keepends=True),
                            actual.decode(errors="replace").splitlines(keepends=True),
                            "independent oracle", "actual")
                        # unified_diff alone cannot distinguish a missing final newline
                        detail = "".join(diff) or f"{expected[variant]!r} != {actual!r}"
                        raise SystemExit(f"{ref}/{variant}/{engine}:\n{detail}")
                    executions += 1
            print(f"PASS {ref} {name}: {len(variants)} variants (JIT + interpreter)")
    print(f"{checks} source checks, {builds} builds, {verified} bytecode checks, "
          f"{executions} exact-output executions")


if __name__ == "__main__":
    main()
