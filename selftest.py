#!/usr/bin/env python3
"""Live check: the hosted server answers, lists the documented tools, and matches server.json."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "examples"))
import client  # noqa: E402

with open(os.path.join(HERE, "server.json")) as handle:
    manifest = json.load(handle)
assert manifest["remotes"][0]["url"] == client.URL, "server.json URL differs from the client URL"

info, session = client.connect()
assert info["serverInfo"]["name"] == "bugclass", info
listed, _ = client.rpc("tools/list", request_id=2, session=session)
names = {tool["name"] for tool in listed["tools"]}
expected = {"bugclass_plans", "bugclass_about", "bugclass_pricing"}
assert expected <= names, "missing tools: %s" % sorted(expected - names)
for index, name in enumerate(sorted(expected), start=3):
    result, _ = client.rpc("tools/call", {"name": name, "arguments": {}}, request_id=index, session=session)
    assert result.get("content") and not result.get("isError"), "%s failed: %s" % (name, result)
print("PASS: %d tools listed, %d called" % (len(names), len(expected)))
