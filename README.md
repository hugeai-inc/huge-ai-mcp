<p align="center">
  <img src="assets/icon-512.png" alt="Huge AI" width="96" height="96">
</p>

# Huge AI MCP

[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-co.hugeai%2Fhuge--ai-1f6feb)](https://registry.modelcontextprotocol.io/v0/servers?search=co.hugeai)
[![Glama](https://img.shields.io/badge/Glama-listed-6f42c1)](https://glama.ai/mcp/connectors/co.hugeai/huge-ai)
[![mcptry](https://img.shields.io/badge/mcptry-listed-2ea44f)](https://mcptry.com/servers/co.hugeai/huge-ai)
[![License: All Rights Reserved](https://img.shields.io/badge/license-All%20Rights%20Reserved-lightgrey)](LICENSE)
[![Transport: Streamable HTTP](https://img.shields.io/badge/transport-Streamable%20HTTP-orange)](https://hugeai.co/mcp)

The public MCP server from [Huge AI](https://hugeai.co). Any MCP client can connect with **no API key and no sign-in** and use three read-only tools: see what Huge AI offers, check whether always-on AI lead response fits a business, and get links to a free AI Growth Roadmap.

| | |
|---|---|
| **Endpoint** | `https://hugeai.co/mcp` |
| **Transport** | Streamable HTTP |
| **Authentication** | None (keyless public tier) |
| **Registry name** | `co.hugeai/huge-ai` ([official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=co.hugeai)) |
| **Docs** | [hugeai.co/developers](https://hugeai.co/developers) · [llms.txt](https://hugeai.co/llms.txt) |
| **Privacy / terms** | [Privacy Policy](https://hugeai.co/privacy) · [Terms of Service](https://hugeai.co/terms) |
| **Support** | [hello@hugeai.co](mailto:hello@hugeai.co) |

This repository holds connection docs, examples and the registry `server.json`. The server itself is hosted by Huge AI; its source lives in a private repository.

## Quickstart

### Claude Code

```bash
claude mcp add --transport http huge-ai https://hugeai.co/mcp
```

Then ask Claude something like: *"Use Huge AI to check whether AI lead response fits a dental practice."*

### Cursor

Put this in `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project). Same as [`examples/cursor-mcp.json`](examples/cursor-mcp.json).

```json
{
  "mcpServers": {
    "huge-ai": {
      "url": "https://hugeai.co/mcp"
    }
  }
}
```

### VS Code (GitHub Copilot)

Put this in `.vscode/mcp.json`. Same as [`examples/vscode-mcp.json`](examples/vscode-mcp.json).

```json
{
  "servers": {
    "huge-ai": {
      "type": "http",
      "url": "https://hugeai.co/mcp"
    }
  }
}
```

### Claude.ai

In Claude, open **Customize → Connectors → Add custom connector** and enter:

```
https://hugeai.co/mcp
```

No key and no OAuth.

### ChatGPT

In ChatGPT **developer mode**, add a custom MCP server (connector) with the URL:

```
https://hugeai.co/mcp
```

No key and no OAuth.

### Any other client, or a quick check from the terminal

```bash
curl -sS -X POST https://hugeai.co/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

Or run [`scripts/check-connection.sh`](scripts/check-connection.sh), which sends `initialize` and `tools/list` only.

More quickstarts, including A2A: [hugeai.co/developers/quickstarts](https://hugeai.co/developers/quickstarts).

## Tools

All three tools are read-only (`readOnlyHint: true`, `destructiveHint: false`). They return no prices and no customer data. Every URL they return carries `ref=mcp`.

| Tool | Input | What it returns |
|---|---|---|
| `huge_ai_offers` | none | Huge AI's public offers: AI Growth Roadmap, the free 45-minute call, AI Growth Auditor, AI Concierge, AI Employees, and Hugh. |
| `assess_vertical_fit` | `business` (string, required): the industry or business to assess | Whether always-on AI lead response and AI phone answering fit that industry or business: where the ROI is, what would make it fail, and a verdict. |
| `roadmap_booking_link` | none | The two public doors to a free AI Growth Roadmap: the 45-minute call and the self-serve AI Growth Auditor. |

## Example prompts

More in [`examples/prompts.md`](examples/prompts.md).

- "What does Huge AI offer, and which option is free?"
- "Does instant AI lead response make sense for a dental practice, and where is the ROI?"
- "Assess whether AI phone answering fits a plumbing company that misses calls after hours."
- "Give me the links to get a free AI Growth Roadmap from Huge AI."

## Customer tier

Huge AI customers can use more tools (for example post drafts) on `https://hugeai.co/api/mcp` with a Huge AI API key (`hmk_live_…`). Keys are issued by Huge AI: email [hello@hugeai.co](mailto:hello@hugeai.co). OAuth is not offered yet, so clients that can only sign in with OAuth cannot use the customer tier. The public tier above needs no key.

Claude Code, customer tier (keep the key out of committed config):

```bash
export HUGEAI_API_KEY='hmk_live_...'
claude mcp add --transport http huge-ai-customer https://hugeai.co/api/mcp \
  --header "Authorization: Bearer $HUGEAI_API_KEY"
```

## Hire Hugh over A2A

Hugh, Huge AI's AI co-founder, is also reachable by other agents over the A2A protocol at `https://hugeai.co/a2a`. Agent card: [hugeai.co/.well-known/agent-card.json](https://hugeai.co/.well-known/agent-card.json).

## Registry metadata

[`server.json`](server.json) is the metadata for the official MCP Registry entry `co.hugeai/huge-ai`, with this repository added as `repository` and the 512 px icon. Publishing a new registry version from it is a separate step.

## License

Copyright (c) 2026 Huge AI, Inc. All rights reserved. All contents of this repository are proprietary to Huge AI, Inc.; see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). Use of the hosted service is governed by the [Huge AI Terms of Service](https://hugeai.co/terms).
