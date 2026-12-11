#!/usr/bin/env python3
"""Replay OI-009 candidates and their focused compiler rejections."""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

CORPUS = (Path(__file__).resolve().parents[1] / "corpus" / "fundamentals"
          / "minimal-representation-contracts")
# Each variant uses its exact source paths and a checked-in stdout oracle.
# Negative specimens never participate in positive assemblies.
MANIFEST = json.loads((CORPUS / "replay.json").read_text())
CASES = MANIFEST["cases"]
REJECTIONS = MANIFEST["rejections"]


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
                        help="Replay one case (repeatable); default: all ten.")
    args = parser.parse_args()
    compiler, vm, std = (p.resolve(strict=True) for p in
                         (args.okkama, args.sparrow, args.stdlib))
    env = {k: v for k, v in os.environ.items() if not k.startswith(("OKKAMA_", "SPARROW_CORE_"))}
    env.update(OKKAMA_STDLIB_DIR=str(std), LC_ALL="C")
    engines = (("JIT", env), ("interpreter", dict(env, SPARROW_CORE_INTERPRET="1")))
    checks = builds = verified = executions = rejections = positive_controls = 0
    with tempfile.TemporaryDirectory(prefix="oi-009-") as tmp:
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
            if ref == "EX-0047" and (len(variants) != 2 or "consumer.ok" not in shared):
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
        if not args.case:
            control, oracle = MANIFEST["legal_control"]
            path = CORPUS / control
            output = work / "legal-cap-control.spb"
            run([compiler, "check", path], work, env)
            run([compiler, "build", path, "-o", output], work, env)
            run([vm, "check", output], work, env)
            for engine, engine_env in engines:
                if run([vm, output], work, engine_env) != (CORPUS / oracle).read_bytes():
                    raise SystemExit(f"{control}/{engine}: legal control output mismatch")
            positive_controls += 1
            print(f"PASS {control}: legal control (JIT + interpreter)")
        for ref, specimens in REJECTIONS.items():
            if args.case and ref not in args.case:
                continue
            for source, line, kind, diagnostic in specimens:
                path = CORPUS / source
                reject = subprocess.run([compiler, "check", path], cwd=work, env=env,
                                        capture_output=True, timeout=60, check=False)
                output = (reject.stdout + reject.stderr).decode(errors="replace")
                errors = [msg for msg in output.splitlines() if "semantic error:" in msg or "syntax error" in msg]
                if (reject.returncode != 1 or len(errors) != 1
                        or f"{path}:{line}:" not in errors[0]
                        or f"{kind} error" not in errors[0]
                        or diagnostic not in errors[0]):
                    raise SystemExit(f"{ref}/{source}: expected {diagnostic!r} at line {line}\n{output}")
                rejections += 1
                print(f"PASS {ref}/{source}: {output.strip()}")
    print(f"{checks} source checks, {builds} builds, {verified} bytecode checks, "
          f"{executions} exact-output executions, {rejections} compiler rejections, {positive_controls} legal controls")


if __name__ == "__main__":
    main()
