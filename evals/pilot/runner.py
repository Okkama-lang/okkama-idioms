"""Deterministic offline rehearsal of calibration orchestration; never invokes a model."""
import argparse
import csv
import fcntl
import hashlib
import json
import os
import re
from collections import Counter
from pathlib import Path

PROFILES = (1, 2, 3, 4)


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False)


def digest(value):
    return hashlib.sha256(encode(value).encode()).hexdigest()


def save(path, content):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(path)
    fd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def matrix(cases, cross=False):
    if not isinstance(cases, list) or len(cases) != 12:
        raise ValueError("Provide exactly twelve packets")
    for case in cases:
        if set(case) != {"brief", "files"} or not isinstance(case["brief"], str):
            raise ValueError("Packets accept only brief and files")
        files = case["files"]
        if not isinstance(files, dict) or not files or any(
            not isinstance(name, str) or not re.fullmatch(
                r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)*", name)
            or not isinstance(s, str) or not s.strip() for name, s in files.items()
        ):
            raise ValueError("files must map names to nonempty source strings")
    for offset, profile in enumerate(PROFILES):
        for index in range(12):
            n = (index + offset * 3) % 12
            if cross and profile == n % len(PROFILES) + 1:
                continue  # Synthetic authorship; never included in packet text.
            yield f"p{profile}-v{n+1:02d}", cases[n]


def read_jobs(root, plan):
    for job in plan["jobs"]:
        dest = root / job / "state.json"
        rec = load(dest) if dest.exists() else {"status": "planned"}
        yield job, rec


def simulate(job, packet, fault):
    if fault == "invalid":
        return "{"
    name = sorted(packet["files"])[0]
    return encode({"score": int(job[-2:]) % 3, "file": name,
                   "line": 1, "evidence": "Synthetic fixture; not a review."})


def parse(raw, packet, maximum=2):
    answer = json.loads(raw)
    if not isinstance(answer, dict) or set(answer) != {"score", "file", "line", "evidence"}:
        raise ValueError("Unexpected response shape")
    mark, line = answer["score"], answer["line"]
    if not (type(mark) is int and 0 <= mark <= maximum or mark in ("IE", "N/A")):
        raise ValueError("Invalid score")
    if not isinstance(answer["evidence"], str) or not answer["evidence"].strip():
        raise ValueError("Missing evidence")
    if type(mark) is int and (type(line) is not int or not
            1 <= line <= len(packet["files"][answer["file"]].splitlines())):
        raise ValueError("Invalid source location")
    return answer


def attempt(root, job, packet, fault, maximum=2):
    dest = root / job
    dest.mkdir(exist_ok=True)
    state = dest / "state.json"
    # Persist conservative uncertainty before handing off the packet.
    save(state, encode({"status": "unknown"}))
    save(dest / "packet.json", encode(packet))
    if fault == "interrupt":
        return False
    if fault in ("outage", "timeout"):
        save(state, encode({"status": fault}))
        return True
    save(dest / "route.jsonl", encode({"event": "read_help", "simulated": True}) + "\n"
         + encode({"event": "read_guide_section", "simulated": True}) + "\n")
    raw = simulate(job, packet, fault)
    save(dest / "raw.txt", raw)
    try:
        result = parse(raw, packet, maximum)
        record = {"status": "completed", "result": result}
    except (ValueError, TypeError, KeyError):
        record = {"status": "invalid_output"}
    save(state, encode({**record, "raw_sha256": digest(raw)}))
    return True


def report(root, plan):
    records = []
    for job, record in read_jobs(root, plan):
        terminal_response = record["status"] in ("completed", "invalid_output")
        if terminal_response != ("raw_sha256" in record):
            raise ValueError(f"Unexpected response digest state: {job}")
        if (record["status"] == "completed") != ("result" in record):
            raise ValueError(f"Unexpected parsed result state: {job}")
        if terminal_response:
            raw = (root / job / "raw.txt").read_text(encoding="utf-8")
            if digest(raw) != record["raw_sha256"]:
                raise ValueError(f"Response digest mismatch: {job}")
            packet = load(root / job / "packet.json")
            if digest(packet) != plan["packet_digests"][job]:
                raise ValueError(f"Packet digest mismatch: {job}")
            try:
                replay = parse(raw, packet, plan.get("maxima", {}).get(job, 2))
            except (ValueError, TypeError, KeyError):
                if record["status"] != "invalid_output":
                    raise ValueError(f"Persisted outcome mismatch: {job}")
            else:
                if record.get("result") != replay or record["status"] != "completed":
                    raise ValueError(f"Persisted answer mismatch: {job}")
        records.append({"job": job, **record})
    routes = []
    for job, _ in read_jobs(root, plan):
        trace = root / job / "route.jsonl"
        if trace.exists():
            routes.extend({"job": job, **json.loads(line)}
                          for line in trace.read_text(encoding="utf-8").splitlines())
    save(root / "routes.jsonl", "".join(encode(r) + "\n" for r in routes))
    totals = Counter(r["status"] for r in records)
    save(root / "evidence.jsonl", "".join(encode(r) + "\n" for r in records))
    from io import StringIO
    stream = StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["job", "status", "score"])
    for r in records:
        writer.writerow([r["job"], r["status"], r.get("result", {}).get("score", "")])
    save(root / "review.csv", stream.getvalue())
    save(root / "report.md", "# Offline rehearsal\n\nNot design evaluations.\n\n"
         + "\n".join(f"- {status}: {n}" for status, n in sorted(totals.items())) + "\n")
    return totals


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode", choices=["run", "report"])
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--packets", type=Path)
    ap.add_argument("--scales", type=Path, help="Private JSON array of twelve maxima, each 2 or 10")
    ap.add_argument("--cross", action="store_true", help="Synthetic no-self cross-review")
    ap.add_argument("--limit", type=int, default=48, help="Maximum new attempts in this invocation")
    ap.add_argument("--budget", type=int, help="Immutable run-wide attempt cap (default 48)")
    ap.add_argument("--inject", choices=["interrupt", "outage", "timeout", "invalid"])
    args = ap.parse_args()
    if not 0 <= args.limit <= 48:
        ap.error("limit must be 0..48")
    root = args.out.resolve()
    os.umask(0o077)
    root.mkdir(parents=True, exist_ok=True)
    with (root / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        manifest = root / "manifest.json"
        if args.mode == "report":
            if args.inject or args.packets or args.scales or args.cross or not manifest.exists():
                ap.error("report requires only an existing run directory")
            print(encode(report(root, load(manifest))))
            return 0
        cases = load(args.packets) if args.packets else [
            {"brief": "Synthetic fixture without an expected answer.",
             "files": {"main.ok": f"// Synthetic packet {i+1}\n"}}
            for i in range(12)
        ]
        if args.cross and args.packets:
            ap.error("--cross is for synthetic authored fixtures only")
        jobs = dict(matrix(cases, cross=args.cross))
        existing = load(manifest) if manifest.exists() else None
        budget = args.budget if args.budget is not None else (existing["budget"] if existing else 48)
        if not 0 <= budget <= 48:
            ap.error("budget must be 0..48")
        plan = {"format": 2, "budget": budget, "packet_digests": {k: digest(v) for k,v in jobs.items()}, "mode": "offline", "profiles": list(PROFILES),
                "jobs": list(jobs), "cross": args.cross, "packets_sha256": digest(cases)}
        if args.scales:
            scales = load(args.scales)
            if (not isinstance(scales, list) or len(scales) != 12
                    or any(type(v) is not int or v not in (2, 10) for v in scales)):
                ap.error("--scales requires a JSON array of twelve values (2 or 10)")
            plan["maxima"] = {job: scales[int(job[-2:]) - 1] for job in jobs}
        if manifest.exists() and load(manifest) != plan:
            ap.error("Run inputs changed. Choose a new directory.")
        if not manifest.exists():
            save(manifest, encode(plan))
        used = sum(r["status"] != "planned" for _, r in read_jobs(root, plan))
        left = min(args.limit, max(0, budget - used))
        interrupted = False
        for job, record in read_jobs(root, plan):
            if not left:
                break
            if record["status"] != "planned":
                continue
            interrupted = not attempt(root, job, jobs[job], args.inject, plan.get("maxima", {}).get(job, 2))
            args.inject = None
            left -= 1
            if interrupted:
                break
        print(encode(report(root, plan)))
        return 75 if interrupted else 0


if __name__ == "__main__":
    raise SystemExit(main())
