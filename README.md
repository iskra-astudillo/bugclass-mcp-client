# BugClass MCP client examples

BugClass does static checks for silent-failure bugs in AI-written code. This repository holds small, working examples for the hosted **BugClass** MCP server. It is maintained by Elite AI Empire. The server itself is hosted; nothing here runs it.

The MCP server describes the product: plans, prices and what is free. It does not scan your code. The open-source detectors are at https://github.com/iskra-astudillo/bugclass-detectors

- Product: https://bugclass.eliteaiempire.com/
- MCP endpoint (streamable HTTP): `https://bugclass.eliteaiempire.com/mcp`
- OpenAPI: https://bugclass.eliteaiempire.com/openapi.json
- Pricing, machine readable: https://bugclass.eliteaiempire.com/pricing.json
- Discovery file: https://bugclass.eliteaiempire.com/.well-known/mcp.json

## Tools

| Tool | What it does |
|---|---|
| `bugclass_plans` | Returns each plan with its monthly price in US dollars (null means contact sales) |
| `bugclass_about` | What BugClass does and what is free |
| `bugclass_pricing` | Where prices live and what costs nothing |
| `usage_get` | Usage for the calling key (last 30 days) |
| `get_checkout_link` | Returns the buy link for Empire Security Business. The tool itself creates no session and charges nothing |

The server's `tools/list` is the source of truth if this table and the server differ.

## Try it

```bash
bash examples/initialize.sh
python3 examples/client.py
python3 selftest.py
```

`examples/client.py` uses only the Python standard library. It sends `initialize`, `tools/list` and a call to `bugclass_about`, then prints the results. No key is needed for these.

## Registry

Listed in the official MCP registry as `com.eliteaiempire/bugclass`. Server manifest: `server.json`.

## Licence

MIT. See `LICENSE`.
