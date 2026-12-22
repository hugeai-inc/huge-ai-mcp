#!/usr/bin/env python3
"""Call the three public Huge AI MCP tools from Python, with no key.

Uses only the Python standard library (Python 3.9+).

    python3 examples/call_tools.py
    python3 examples/call_tools.py "a plumbing company that misses calls after hours"

The server replies with server-sent events (Content-Type: text/event-stream),
so the JSON-RPC result is read from the "data:" line. It also requires the
Accept header below; without it the server answers 406.
"""
import json
import sys
import urllib.error
import urllib.request

URL = "https://hugeai.co/mcp"


def rpc(method, params=None, request_id=1):
    body = {"jsonrpc": "2.0", "id": request_id, "method": method}
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode()
            ctype = resp.headers.get("Content-Type", "")
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors="replace")
        if err.code == 429:
            raise SystemExit("Rate limited (HTTP 429): %s" % detail)
        raise SystemExit("HTTP %s from %s: %s" % (err.code, URL, detail))
    if "text/event-stream" in ctype:
        for line in raw.splitlines():
            if line.startswith("data:"):
                raw = line[len("data:"):].strip()
                break
    msg = json.loads(raw)
    if "error" in msg:
        raise SystemExit("JSON-RPC error: %s" % msg["error"])
    return msg["result"]


def call_tool(name, arguments=None):
    result = rpc("tools/call", {"name": name, "arguments": arguments or {}})
    text = "\n".join(c.get("text", "") for c in result.get("content", []))
    if result.get("isError"):
        raise SystemExit("%s returned an error: %s" % (name, text))
    return text


def main():
    business = sys.argv[1] if len(sys.argv) > 1 else "dental practice"

    tools = rpc("tools/list")["tools"]
    print("Tools:", ", ".join(t["name"] for t in tools), "\n")

    print("== huge_ai_offers ==")
    print(call_tool("huge_ai_offers"), "\n")

    print("== assess_vertical_fit (%s) ==" % business)
    print(call_tool("assess_vertical_fit", {"business": business}), "\n")

    print("== roadmap_booking_link ==")
    print(call_tool("roadmap_booking_link"))


if __name__ == "__main__":
    main()
