#!/usr/bin/env python3
"""Execute and audit a read-only Okkama guide lookup.

This is a trusted launcher component, not a sandbox. Its caller supplies the
pinned binary and a trace path outside the reviewer's filesystem.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import datetime, timezone


SECTIONS = frozenset("language style workflow std design layout idioms evaluate".split())
PARTS = frozenset("protocol evidence idioms design scoring calibration report".split())
NUMBER = r"[0-9]{1,3}(?:\.[0-9]{1,3}){0,2}"


def check_route(parts):
    if not parts or parts == ["--help"]:
        return
    section, *selectors = parts
    if section not in SECTIONS:
        raise ValueError("Not a read-only guide section")
    if not selectors or selectors == ["--index"]:
        return
    if len(selectors) > 2:
        raise ValueError("Too many guide selectors")
    selector = selectors[0]
    if len(selectors) == 2:
        if section == "idioms" and re.fullmatch("OI-[0-9]{3}", selector) and selectors[1] == "--accepted":
            return
        raise ValueError("Unsupported guide option")
    if re.fullmatch(f"{NUMBER}(?:-{NUMBER})?", selector):
        return
    if section in {"design", "layout", "idioms", "evaluate"} and selector == "--checklist":
        return
    if section == "std" and re.fullmatch(r"[a-z][a-z0-9_]{0,31}", selector):
        return
    ids = {"design": "AD-[0-9]{2}", "layout": "PL-[0-9]{2}",
           "idioms": "OI-[0-9]{3}", "evaluate": "(?:OI-[0-9]{3}|D-[0-9]{2})"}
    if (section in ids and re.fullmatch(ids[section], selector)
            or section == "evaluate" and selector in PARTS):
        return
    raise ValueError("Unsupported guide selector")


def lookup(binary, expected_digest, trace, job, parts):
    check_route(parts)
    if not binary.is_absolute() or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", job):
        raise ValueError("Provide a pinned absolute binary and an opaque job id")
    actual_digest = hashlib.sha256(binary.read_bytes()).hexdigest()
    if actual_digest != expected_digest:
        raise ValueError("Pinned Okkama binary digest mismatch")
    if not trace.is_absolute():
        raise ValueError("Trace path must be absolute")
    argv = [str(binary), "agents", *parts]
    timed_out = False
    with os.fdopen(os.open(trace, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o600), "ab") as journal:
        try:
            result = subprocess.run(argv, capture_output=True, timeout=10, check=False)
            status, stdout, stderr = result.returncode, result.stdout, result.stderr
        except subprocess.TimeoutExpired as e:
            timed_out = True
            status, stdout, stderr = None, e.stdout or b"", e.stderr or b""
        except OSError:
            status, stdout, stderr = None, b"", b""
        event = {"job": job, "source": "local_process", "at": datetime.now(timezone.utc).isoformat(),
                 "command": ["okkama", "agents", *parts], "binary_sha256": actual_digest,
                 "exit_code": status, "timed_out": timed_out,
                 "stdout_sha256": hashlib.sha256(stdout).hexdigest(), "stdout_bytes": len(stdout),
                 "stderr_sha256": hashlib.sha256(stderr).hexdigest(), "stderr_bytes": len(stderr)}
        journal.write((json.dumps(event, sort_keys=True) + "\n").encode("utf-8"))
        journal.flush()
        os.fsync(journal.fileno())
    return (124 if timed_out else 125 if status is None else status), stdout, stderr


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--okkama", required=True, type=Path)
    cli.add_argument("--sha256", required=True)
    cli.add_argument("--trace", required=True, type=Path)
    cli.add_argument("--job", required=True)
    cli.add_argument("route", nargs=argparse.REMAINDER, help="Guide arguments after --")
    args = cli.parse_args()
    route = args.route[1:] if args.route[:1] == ["--"] else args.route
    try:
        status, stdout, stderr = lookup(args.okkama, args.sha256, args.trace, args.job, route)
    except (OSError, ValueError) as e:
        cli.error(str(e))
    sys.stdout.buffer.write(stdout)
    sys.stderr.buffer.write(stderr)
    return status


if __name__ == "__main__":
    sys.exit(main())
