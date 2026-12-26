"""Provider CLI contracts and transcript decoding; no subprocess execution.

An external, independently verified confinement and billing boundary is a prerequisite
for executing the plans. A directory change alone is not a confidentiality boundary.
"""
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

MODELS = {
    "opus": ("claude", "claude-opus-5-6"),
    "sonnet": ("claude", "claude-sonnet-5-6"),
    "astra": ("codex", "gpt-6.3-astra"),
    "sol": ("codex", "gpt-6.2-sol"),
}


def invocation(profile, executable, workspace, claude_budget=None):
    provider, model = MODELS[profile]
    if not Path(executable).is_absolute() or not Path(workspace).is_absolute():
        raise ValueError("Executable and workspace must be absolute paths")
    if provider == "claude":
        try:
            cap = Decimal(str(claude_budget))
        except InvalidOperation as exc:
            raise ValueError("Provide a finite positive per-attempt budget") from exc
        if not cap.is_finite() or cap <= 0:
            raise ValueError("Provide a finite positive per-attempt budget")
        return [executable, "--print", "--model", model, "--effort", "high",
                "--output-format", "stream-json", "--verbose", "--no-session-persistence",
                "--safe-mode", "--strict-mcp-config", "--permission-prompts", "none",
                "--tools", "Bash,Read", "--max-budget-usd", str(cap)]
    return [executable, "exec", "--model", model, "--effort", "high", "--ephemeral",
            "--ignore-user-config", "--ignore-rules", "--no-read-memories", "--no-subagents",
            "--web-search", "disabled", "--sandbox", "read-only", "--skip-git-repo-check",
            "--json", "-C", workspace, "-"]


def transcript(profile, text):
    """Decode a *persisted raw* response. Do not treat selected/claimed model as attested."""
    provider, expected = MODELS[profile]
    events = [json.loads(line) for line in text.splitlines() if line.strip()]
    if provider == "claude":
        replies = [e for e in events if e.get("type") == "result"]
        models = {e["message"].get("model") for e in events
                  if e.get("type") == "assistant" and isinstance(e.get("message"), dict)}
        if models != {expected}:
            raise ValueError("Model in assistant transcript missing or unexpected")
        if len(replies) != 1 or replies[0].get("subtype") != "success" or replies[0].get("is_error"):
            raise ValueError("No unique successful Claude response")
        answer = replies[0].get("result")
        usage = replies[0].get("usage")
        cost = replies[0].get("total_cost_usd")
    else:
        # Codex exec JSONL provides lifecycle events and usage but may not attest
        # the serving model. The caller must retain and distinguish the request.
        done = [e for e in events if e.get("type") == "turn.completed"]
        if len(done) != 1 or any(e.get("type") in ("turn.failed", "error") for e in events):
            raise ValueError("No unique successful Codex turn")
        messages = [e["item"]["text"] for e in events if e.get("type") == "item.completed"
                    and e.get("item", {}).get("type") == "agent_message"]
        answer = messages[-1] if messages else None
        usage, cost, models = done[0].get("usage"), None, set()
    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("No response text")
    return {"answer": answer, "requested_model": expected, "observed_models": sorted(models),
            "usage": usage, "provider_reported_cost_usd": cost}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claude", required=True, help="Absolute executable path")
    parser.add_argument("--codex", required=True, help="Absolute executable path")
    parser.add_argument("--workspace", required=True, help="Template isolated workspace path")
    parser.add_argument("--claude-budget", required=True,
                        help="Planned per-attempt CLI ceiling; not a billing estimate")
    args = parser.parse_args()
    executables = {"claude": args.claude, "codex": args.codex}
    profiles = {}
    for profile, (provider, model) in MODELS.items():
        profiles[profile] = {
            "argv": invocation(profile, executables[provider], args.workspace, args.claude_budget),
            "cwd": args.workspace,
            "provider": provider,
            "model": model,
            "effort": "high",
            "entitlement_verified": False,
            "authorization_to_execute": False,
        }
    print(json.dumps({"profiles": profiles, "mode": "plan-only", "cases": 12,
                      "attempt_ceiling": 48, "parallelism": 1, "estimated_cost_usd": None,
                      "blocked_on": ["author authorization", "verified confinement",
                                     "verified entitlements", "agreed billing ceiling",
                                     "tool gateway integration"]}, indent=2))


if __name__ == "__main__":
    main()
