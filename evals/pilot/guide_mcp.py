"""Stdio MCP bridge for the single, pinned D-08 lookup. Not a sandbox."""
import argparse
import json
from pathlib import Path
import sys

from guide import lookup

TOOL = {"name": "read_d08",
        "description": "Read the pinned Okkama D-08 criterion for file organisation.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}}
MAX_LINE = 64 * 1024


def dispatch(args, method, params):
    if method == "initialize":
        return {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                "serverInfo": {"name": "okkama-d08-guide", "version": "1.0.0"}}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [TOOL]}
    if method != "tools/call":
        raise LookupError("Method not found")
    if (not isinstance(params, dict) or set(params) - {"name", "arguments", "_meta"}
            or params.get("name") != TOOL["name"] or params.get("arguments", {}) != {}):
        raise ValueError("Invalid tool or arguments")
    status, stdout, _ = lookup(args.okkama, args.sha256, args.trace, args.job, ["evaluate", "D-08"])
    if status or len(stdout) > 24 * 1024:
        return {"isError": True, "content": [{"type": "text", "text": "Pinned guide lookup failed."}]}
    return {"content": [{"type": "text", "text": stdout.decode("utf-8")}]}


def serve(args, source, sink):
    while True:
        raw = source.readline(MAX_LINE + 1)
        if not raw:
            return
        if len(raw) > MAX_LINE:
            return
        request_id = None
        try:
            msg = json.loads(raw)
            if (not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0"
                    or not isinstance(msg.get("method"), str)):
                raise ValueError()
            if "id" not in msg:
                continue   # Notifications never execute a lookup.
            request_id = msg["id"]
            if type(request_id) not in (int, str, type(None)):
                request_id = None
                raise ValueError()
            response = {"result": dispatch(args, msg["method"], msg.get("params", {}))}
        except LookupError:
            response = {"error": {"code": -32601, "message": "Method not found"}}
        except (ValueError, TypeError):
            response = {"error": {"code": -32602, "message": "Invalid request"}}
        except OSError:
            response = {"error": {"code": -32603, "message": "Guide unavailable"}}
        print(json.dumps({"jsonrpc": "2.0", "id": request_id, **response}), file=sink, flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--okkama", type=Path, required=True)
    cli.add_argument("--sha256", required=True)
    cli.add_argument("--trace", type=Path, required=True)
    cli.add_argument("--job", required=True)
    args = cli.parse_args()
    serve(args, sys.stdin.buffer, sys.stdout)


if __name__ == "__main__":
    main()
