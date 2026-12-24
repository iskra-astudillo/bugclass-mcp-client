#!/usr/bin/env python3
"""Minimal MCP client for BugClass: initialize, tools/list, one tool call. Standard library only."""
import json
import urllib.request

URL = "https://bugclass.eliteaiempire.com/mcp"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "bugclass-mcp-client/1.0",
}


def parse(body):
    """Accept a plain JSON reply or a server-sent-events reply."""
    data = [line[5:] for line in body.splitlines() if line.startswith("data:")]
    return json.loads(data[-1] if data else body)


def rpc(method, params=None, request_id=1, session=None):
    message = {"jsonrpc": "2.0", "id": request_id, "method": method, "params": params or {}}
    headers = dict(HEADERS, **({"Mcp-Session-Id": session} if session else {}))
    request = urllib.request.Request(URL, data=json.dumps(message).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(request, timeout=20) as response:
        reply = parse(response.read().decode())
        if "error" in reply:
            raise RuntimeError(reply["error"])
        return reply["result"], response.headers.get("Mcp-Session-Id")


def connect():
    return rpc("initialize", {
        "protocolVersion": "2025-03-26",
        "capabilities": {},
        "clientInfo": {"name": "bugclass-mcp-client", "version": "1.0.0"},
    })


if __name__ == "__main__":
    info, session = connect()
    print("server:", info["serverInfo"])
    listed, _ = rpc("tools/list", request_id=2, session=session)
    for tool in listed["tools"]:
        print("tool:", tool["name"])
    about, _ = rpc("tools/call", {"name": "bugclass_about", "arguments": {}}, request_id=3, session=session)
    for part in about.get("content", []):
        print(part.get("text", ""))
