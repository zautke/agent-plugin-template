#!/usr/bin/env python3
"""Minimal MCP stdio server (newline-delimited JSON-RPC 2.0).

Exposes one tool, `echo`, which returns its `text` argument. Used by the
template to demonstrate a working plugin-bundled MCP server. Replace or
delete this file when building a real plugin.
"""
import json
import sys

PROTOCOL_VERSION = "2025-06-18"

TOOLS = [
    {
        "name": "echo",
        "description": "Echo back the provided text.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    }
]


def send(msg):
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method")
        rid = req.get("id")
        if method == "initialize":
            send({"jsonrpc": "2.0", "id": rid, "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "example-echo", "version": "1.0.0"},
            }})
        elif method in ("notifications/initialized", "notifications/cancelled"):
            continue
        elif method == "ping":
            send({"jsonrpc": "2.0", "id": rid, "result": {}})
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            params = req.get("params") or {}
            if params.get("name") == "echo":
                text = (params.get("arguments") or {}).get("text", "")
                send({"jsonrpc": "2.0", "id": rid, "result": {
                    "content": [{"type": "text", "text": str(text)}]}})
            else:
                send({"jsonrpc": "2.0", "id": rid, "error": {
                    "code": -32602, "message": "unknown tool"}})
        elif rid is not None:
            send({"jsonrpc": "2.0", "id": rid, "error": {
                "code": -32601, "message": f"method not found: {method}"}})


if __name__ == "__main__":
    main()
