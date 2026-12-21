#!/bin/sh
# Read-only connection check for the public Huge AI MCP server.
# Sends initialize and tools/list. Calls no tool and sends no personal data.
set -eu
URL="${HUGE_AI_MCP_URL:-https://hugeai.co/mcp}"
H1='Content-Type: application/json'
H2='Accept: application/json, text/event-stream'

echo "== initialize $URL"
curl -sS -X POST "$URL" -H "$H1" -H "$H2" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"huge-ai-mcp-check","version":"1.0.0"}}}'
echo
echo "== tools/list"
curl -sS -X POST "$URL" -H "$H1" -H "$H2" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
echo
