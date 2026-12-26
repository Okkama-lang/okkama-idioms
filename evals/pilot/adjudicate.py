"""Analyze persisted private rehearsal evidence without sending it to any provider."""
import argparse
import fcntl
from collections import Counter
from pathlib import Path

from runner import encode, load, read_jobs, report


def compare(root, registry, reasons):
    with (root / ".lock").open("r") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return _compare_locked(root, registry, reasons)


def _compare_locked(root, registry, reasons):
    plan = load(root / "manifest.json")
    if registry["packets_sha256"] != plan["packets_sha256"]:
        raise ValueError("Approval registry names a different corpus")
    known = set(plan["packet_digests"].values())
    approvals = {}
    for entry in registry["entries"]:
        packet = entry["packet_sha256"]
        if packet in approvals or packet not in known:
            raise ValueError("Duplicate or unrecognized approval digest")
        approvals[packet] = entry
    if set(approvals) != known:
        raise ValueError("Every packet must have a recorded disposition")
    jobs = dict(read_jobs(root, plan))
    if reasons.keys() - jobs.keys() or any(v not in ("sound", "unsound", "insufficient") for v in reasons.values()):
        raise ValueError("Invalid manual reason adjudication")
    # Validate and replay persisted answers and packet digests first.
    report(root, plan)
    counts = Counter()
    for job, record in jobs.items():
        entry = approvals[plan["packet_digests"][job]]
        if entry["status"] != "approved" or entry["include_in_accuracy"] is not True:
            if job in reasons:
                raise ValueError("Adjudication supplied for excluded sample")
            counts["excluded"] += 1
            continue
        score = entry["score"]
        maximum = plan.get("maxima", {}).get(job, 2)
        criterion = entry["criterion"]
        if not isinstance(criterion, str) or not (
            maximum == 2 and criterion.startswith("OI-")
            or maximum == 10 and criterion.startswith("D-")
        ):
            raise ValueError("Missing or mismatched approval scale")
        if type(score) is not int or not 0 <= score <= maximum:
            raise ValueError("Approved score is outside its scale")
        result = record.get("result", {}).get("score")
        if job in reasons and (type(result) is not int):
            raise ValueError("Adjudication requires a numeric response")
        if record["status"] != "completed":
            counts[record["status"]] += 1
        elif result in ("IE", "N/A"):
            counts[result] += 1
        elif result == score:
            counts["numeric_match"] += 1
            counts["matched_reason_" + reasons.get(job, "unreviewed")] += 1
        else:
            counts["numeric_mismatch"] += 1
    return {"mode": plan["mode"], "normative_accuracy": None, "comparison": dict(counts)}


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--out", type=Path, required=True)
    args.add_argument("--approvals", type=Path, required=True)
    args.add_argument("--reasons", type=Path)
    ns = args.parse_args()
    print(encode(compare(ns.out, load(ns.approvals), load(ns.reasons) if ns.reasons else {})))


if __name__ == "__main__":
    main()
