#!/usr/bin/env python3
"""Replay OI-004 candidates against fixed output in both Sparrow engines."""
import argparse
import difflib
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile

CORPUS = (Path(__file__).resolve().parents[1] / "corpus" / "fundamentals"
          / "semantic-constructors")
# Each variant lists its exact source paths and independent oracle. Repeated
# names refer to a single source file, not a copy or generated substitute.
CASES = {
    "EX-0026": ("construction-contract-independence", (
        ("origin", ("consumer.ok", "implementation-a.ok"), "expected.txt"),
        ("corners", ("consumer.ok", "implementation-b.ok"), "expected.txt"),
    )),
    "EX-0027": ("semantic-inputs", (
        ("before", ("before.ok",), "before.expected.txt"),
        ("after", ("after.ok",), "after.expected.txt"),
    )),
    "EX-0028": ("intentional-shorthand", (
        ("shorthand", ("consumer.ok", "implementation-a.ok"), "expected.txt"),
        ("coupled", ("consumer-b.ok", "implementation-b.ok"), "expected.txt"),
        ("full", ("consumer.ok", "implementation-c.ok"), "expected.txt"),
    )),
    "EX-0029": ("named-arguments", (
        ("call-sites", ("session-retry.ok",), "expected.txt"),
    )),
    "EX-0030": ("meaningful-defaults", (
        ("overloads", ("consumer.ok", "implementation-overloads.ok"), "expected.txt"),
        ("default", ("consumer.ok", "implementation-default.ok"), "expected.txt"),
        ("sentinel", ("consumer.ok", "implementation-sentinel.ok"),
         "implementation-sentinel.expected.txt"),
        ("revised", ("consumer.ok", "implementation-revised.ok"),
         "implementation-revised.expected.txt"),
    )),
    "EX-0031": ("semantic-constructor-overloading", (
        ("alternatives", ("window.ok",), "expected.txt"),
    )),
    "EX-0032": ("large-construction-contracts", (
        ("before", ("before.ok",), "before.expected.txt"),
        ("after", ("after.ok",), "after.expected.txt"),
    )),
    "EX-0033": ("composition-over-constructor-explosion", (
        ("overloads", ("overloads.ok",), "expected.txt"),
        ("defaults", ("defaults.ok",), "expected.txt"),
        ("composed", ("consumer-c.ok", "composed.ok"), "expected.txt"),
        ("extension", ("consumer-extension.ok", "composed.ok", "extended-transport.ok"),
         "extension.expected.txt"),
    )),
    "EX-0034": ("independent-public-contracts", (
        ("term", ("consumer.ok", "implementation-a.ok"), "expected.txt"),
        ("period", ("consumer.ok", "implementation-b.ok"), "expected.txt"),
    )),
}


def run(command, cwd, env):
    result = subprocess.run(
        [str(arg) for arg in command], cwd=cwd, env=env,
        capture_output=True, check=False, timeout=60,
    )
    if result.returncode:
        raise SystemExit(f"{command}: exit {result.returncode}\n" +
                         (result.stdout + result.stderr).decode(errors="replace"))
    return result.stdout


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("okkama", "sparrow", "stdlib"):
        parser.add_argument("--" + option, type=Path, required=True)
    parser.add_argument("--case", action="append", choices=CASES,
                        help="Replay one case (repeatable); default: all nine.")
    args = parser.parse_args()
    compiler, vm, std = (p.resolve(strict=True) for p in
                         (args.okkama, args.sparrow, args.stdlib))
    env = {k: v for k, v in os.environ.items() if not k.startswith(("OKKAMA_", "SPARROW_CORE_"))}
    env.update(OKKAMA_STDLIB_DIR=str(std), LC_ALL="C")
    engines = (("JIT", env), ("interpreter", dict(env, SPARROW_CORE_INTERPRET="1")))
    checks = builds = verified = executions = 0
    with tempfile.TemporaryDirectory(prefix="oi-004-") as tmp:
        work = Path(tmp)
        print(run([compiler, "env"], work, env).decode().strip())
        print(run([vm, "--version"], work, env).decode().strip())
        version_file = std.parent / "VERSION"
        if version_file.is_file():
            print("Bundled stdlib VERSION:", version_file.read_text().strip())
        for ref, (folder, variants) in CASES.items():
            if args.case and ref not in args.case:
                continue
            case = CORPUS / folder
            shared = set.intersection(*(set(sources) for _, sources, _ in variants))
            if ref in {"EX-0026", "EX-0034"} and "consumer.ok" not in shared:
                raise SystemExit(f"{ref}: alternatives must use the same consumer.ok")
            counts = {}
            for _, sources, _ in variants:
                for source in sources:
                    counts[source] = counts.get(source, 0) + 1
            pinned = {name: digest(case / name) for name, count in counts.items() if count > 1}
            for name, sources, oracle in variants:
                expected = (case / oracle).read_bytes()
                if not expected or not expected.endswith(b"\n"):
                    raise SystemExit(f"{ref}/{name}: expected complete nonempty stdout oracle")
                paths = [case / source for source in sources]
                bytecode = work / f"{ref}-{name}.spb"
                run([compiler, "check", *paths], work, env)
                checks += 1
                run([compiler, "build", *paths, "-o", bytecode], work, env)
                builds += 1
                run([vm, "check", bytecode], work, env)
                verified += 1
                for engine, engine_env in engines:
                    actual = run([vm, bytecode], work, engine_env)
                    if actual != expected:
                        diff = "".join(difflib.unified_diff(
                            expected.decode().splitlines(keepends=True),
                            actual.decode(errors="replace").splitlines(keepends=True),
                            oracle, "actual",
                        ))
                        raise SystemExit(f"{ref}/{name}/{engine}:\n{diff or repr(actual)}")
                    executions += 1
                for source in sources:
                    if source in pinned and digest(case / source) != pinned[source]:
                        raise SystemExit(f"{ref}: shared source changed during replay: {source}")
            for source, sha in sorted(pinned.items()):
                print(f"{ref} shared {source} SHA-256 {sha}")
            print(f"PASS {ref} {folder}: {len(variants)} variants (JIT + interpreter)")
    print(f"{checks} source checks, {builds} builds, {verified} bytecode checks, "
          f"{executions} exact-output executions")


if __name__ == "__main__":
    main()
