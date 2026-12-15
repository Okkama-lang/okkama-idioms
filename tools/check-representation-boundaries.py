#!/usr/bin/env python3
"""Replay the proposed representation-boundaries corpus through four routes."""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "corpus/fundamentals/representation-boundaries"
MANIFEST = json.loads((ROOT / "replay.json").read_text(encoding="utf-8"))


def capture(args, cwd, env):
    return subprocess.run([str(arg) for arg in args], cwd=cwd, env=env,
                          capture_output=True, timeout=60, check=False)


def run(args, cwd, env):
    result = capture(args, cwd, env)
    if result.returncode or result.stderr:
        raise SystemExit(f"{args}: exit {result.returncode}\n" +
                         (result.stdout + result.stderr).decode(errors="replace"))
    return result.stdout


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("okkama", "sparrow", "stdlib"):
        parser.add_argument("--" + field, required=True, type=Path)
    parser.add_argument("--case", choices=MANIFEST["cases"], action="append")
    args = parser.parse_args()
    compiler, vm, std = (path.resolve(strict=True) for path in
                         (args.okkama, args.sparrow, args.stdlib))
    env = {k: v for k, v in os.environ.items() if not k.startswith(("OKKAMA_", "SPARROW_"))}
    env.update(OKKAMA_STDLIB_DIR=str(std), LC_ALL="C")
    engines = (("JIT", env), ("interpreter", dict(env, SPARROW_CORE_INTERPRET="1")))
    builds = runs = 0
    with tempfile.TemporaryDirectory(prefix="oi-066-") as tmp:
        work = Path(tmp)
        print(run([compiler, "env"], work, env).decode().strip())
        print(run([vm, "--version"], work, env).decode().strip())
        for ref, (folder, variants) in MANIFEST["cases"].items():
            if args.case and ref not in args.case:
                continue
            location = ROOT / folder
            shared = set.intersection(*(set(sources) for _, sources, _ in variants))
            if ref == "EX-0179" and (len(variants) != 2 or "consumer.ok" not in shared):
                raise SystemExit(f"{ref}: the two layouts must use one physical consumer.ok")
            for src in sorted(shared if len(variants) > 1 else []):
                print(f"{ref} shared {src} SHA-256 {digest(location / src)}")
            for label, sources, oracle in variants:
                sources = [location / src for src in sources]
                expected = (location / oracle).read_bytes()
                case = work / f"{ref}-{label}"
                case.mkdir()
                binary = case / "program.spb"
                run([compiler, "check", *sources], case, env)
                run([compiler, "build", *sources, "-o", binary], case, env)
                run([vm, "check", binary], case, env)
                builds += 1
                verified = []
                for engine, engine_env in engines:
                    for mode, command in (("source", [compiler, "run", *sources]),
                                          ("bytecode", [vm, binary])):
                        isolated = case / f"{mode}-{engine}"
                        isolated.mkdir()
                        actual = run(command, isolated, engine_env)
                        if actual != expected:
                            delta = "".join(difflib.unified_diff(
                                expected.decode().splitlines(keepends=True),
                                actual.decode(errors="replace").splitlines(keepends=True),
                                oracle, "actual"))
                            raise SystemExit(f"{ref}/{label}/{mode}/{engine}:\n{delta}")
                        verified.append(f"{mode}/{engine}")
                        runs += 1
                print(f"PASS {ref}/{label}: check, build, verify; " + ", ".join(verified))
        for ref, specimens in MANIFEST["rejections"].items():
            if args.case and ref not in args.case:
                continue
            for legal, path, diagnostic in specimens:
                run([compiler, "check", ROOT / legal], work, env)
                rejected = capture([compiler, "check", ROOT / path], work, env)
                expected = f"{ROOT / path}:{diagnostic}\n".encode()
                if (rejected.returncode, rejected.stdout, rejected.stderr) != (1, b"", expected):
                    raise SystemExit(f"{path}: expected exit 1 and {diagnostic!r}\n"
                                     + (rejected.stdout + rejected.stderr).decode(errors="replace"))
                print(f"PASS {ref}: legal control; {path}:{diagnostic}")
    print(f"{builds} source checks, builds and bytecode verifications each; {runs} exact-output executions")


if __name__ == "__main__":
    main()
