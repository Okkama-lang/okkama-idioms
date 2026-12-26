from io import BytesIO, StringIO
import json
from pathlib import Path
import types
import unittest
from unittest.mock import patch

import guide_mcp


class GuideMCPTest(unittest.TestCase):
    def test_one_tool_fixed_argv_and_no_resource_reads(self):
        def req(method, id=None, **params):
            message = {"jsonrpc": "2.0", "method": method, "params": params}
            if id is not None:
                message["id"] = id
            return (json.dumps(message) + "\n").encode()
        args = types.SimpleNamespace(okkama=Path("/pinned/okkama"), sha256="pin",
                                     trace=Path("/owner/trace"), job="sol")
        source = BytesIO(b"".join([
            req("initialize", 1), req("notifications/initialized"),
            req("tools/list", 2), req("resources/read", 3, uri="file:///private"),
            req("tools/call", 4, name="read_d08", arguments={"path": "/private"}),
            req("tools/call", 5, name="read_d08", arguments={}),
            req("tools/call", name="read_d08", arguments={}),
        ]))
        sink = StringIO()
        with patch.object(guide_mcp, "lookup", return_value=(0, b"D-08", b"")) as actual:
            guide_mcp.serve(args, source, sink)
            actual.assert_called_once_with(args.okkama, "pin", args.trace, "sol", ["evaluate", "D-08"])
        responses = {x["id"]: x for x in map(json.loads, sink.getvalue().splitlines())}
        self.assertEqual(set(responses), {1, 2, 3, 4, 5})
        self.assertEqual(responses[2]["result"]["tools"], [guide_mcp.TOOL])
        self.assertEqual(responses[3]["error"]["code"], -32601)
        self.assertEqual(responses[4]["error"]["code"], -32602)
        self.assertEqual(responses[5]["result"]["content"][0]["text"], "D-08")
