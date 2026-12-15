# Tool Server

Give any MCP-capable assistant safe access to a bike shop's inventory (Module 54): three tools, one resource,
a confirmation gate on the only tool that changes anything, and a stdio loop so a client can start it as a process.

## Files

- `logic.py`: the code you submit. Keep the names `Server`, `build_server`, `serve`, `INVENTORY`.

## Steps

1. Paste your `Server` class from the Module 54 assignment (initialize, tools/list, tools/call, resources).
2. Write the three tools in `build_server`: `check_stock`, `find_products` (cheapest first) and `place_hold`,
   which must refuse to run without `confirm: true` and must never hold more than is in stock.
3. Write `serve`: one JSON request per line in, one JSON response per line out; skip blank lines; answer
   unreadable lines with error -32700; log to standard error, never standard output.

## Run it

```bash
python logic.py
{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
{"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "check_stock", "arguments": {"sku": "BK-100"}}}
```

## Make it portfolio-ready

Rewrite it with the official SDK (`from mcp.server.fastmcp import FastMCP`) in a second file, connect it to an
MCP client on your computer, and compare the two versions in your README: what the SDK saved you and what it
didn't (deciding which tools are safe is still yours).
