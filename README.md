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
| **Protocol versions** | `initialize` accepts and echoes `2024-11-05`, `2025-03-26`, `2025-06-18` and `2025-11-25`. If a client asks for a version the server does not know, it answers with `2025-11-25`. On later requests, an `MCP-Protocol-Version` header naming `2025-03-26` or `2025-06-18` is accepted. (Checked against the live endpoint on December 23, 2026.) |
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

## Code examples

Two small clients call all three tools with no key and no packages to install:

- Python 3.9+, standard library only: [`examples/call_tools.py`](examples/call_tools.py)
- Node.js 18+, built-in `fetch`: [`examples/call-tools.mjs`](examples/call-tools.mjs)

```bash
python3 examples/call_tools.py
node examples/call-tools.mjs "a plumbing company that misses calls after hours"
```

Pass a business description as the first argument to change what `assess_vertical_fit` assesses. Each script makes four requests (`tools/list` and three `tools/call`), so running both in a row can reach the rate limit (see Troubleshooting).

## Sample responses

What each tool answered on the live endpoint on December 23, 2026. Each tool returns one text item. Answers can change over time, and `assess_vertical_fit` writes a fresh assessment for each business, so its wording will differ from the sample below.

### `huge_ai_offers`

```text
Huge AI public offers (no prices on this server):

AI Growth Roadmap: the one deliverable, 3 to 7 prioritized fixes with the ROI of each in dollars and hours. Both doors below produce it.
Free 45-minute call: we interview the owner, write the Roadmap the same day, then a 30-minute review call. https://hugeai.co/roadmap?ref=mcp
AI Growth Auditor: self-serve; interviews the owner in the browser and writes the Roadmap on the spot. https://hugeai.co/growth-plan?ref=mcp
AI Concierge: monthly done-with-you retainer. https://hugeai.co/concierge?ref=mcp
AI Employees: done-for-you builds (the product, not Hugh). https://hugeai.co/employees?ref=mcp
Hugh: Huge AI's AI co-founder, on homepage chat, the phone line, and sales calls. https://hugeai.co/hugh?ref=mcp
```

### `assess_vertical_fit` with `"business": "a dental practice"`

```text
Dental practices are a strong fit for AI lead response and phone answering.

The ROI drivers are clear: dental offices lose revenue on every missed call and delayed callback—a patient who can't reach you books with a competitor instead. After-hours leads (evening/weekend inquiries) almost never convert if they wait until morning. New patient intake involves repetitive questions (insurance, availability, what to bring) that tie up staff. And many practices struggle with no-show rates; AI can confirm appointments 24 hours prior, which typically reduces no-shows by 10-20%.

What would make it work: patients expect to reach a human eventually—AI handles triage, scheduling, and confirmation, then transfers complex cases to your staff. The practice needs basic CRM integration to check real-time chair availability and sync with your calendar.

What could break it: if your practice uses a disconnected scheduling system that AI can't access, or if you rely on complex insurance pre-auth calls that require human judgment. Also, some patients distrust automated booking, so you'd need a simple "speak to our team" option.

The strongest ROI is usually on after-hours lead capture and new patient intake. I'd want to know: how many calls come in after hours or on weekends, what's your average new patient value, and what percentage of leads currently go unanswered or convert slowly.

Next step for a human: a free 45-minute AI Growth Roadmap call at https://hugeai.co/roadmap?ref=mcp, or the free self-serve AI Growth Auditor at https://hugeai.co/growth-plan?ref=mcp.
```

### `roadmap_booking_link`

```text
Free AI Growth Roadmap doors:
Free 45-minute call: https://hugeai.co/roadmap?ref=mcp
AI Growth Auditor (self-serve): https://hugeai.co/growth-plan?ref=mcp
```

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

## Troubleshooting

| What you see | Likely cause | What to do |
|---|---|---|
| `406` with `Not Acceptable: Client must accept both application/json and text/event-stream` | The request has no `Accept` header, or only `Accept: application/json`. | Send `Accept: application/json, text/event-stream`. Most MCP clients do this themselves. |
| The reply starts with `event: message` and `data: {...}` instead of plain JSON | Normal. The server answers with server-sent events (`Content-Type: text/event-stream`). | Read the JSON-RPC message from the `data:` line. The code examples do this. |
| `401` with `{"error":"invalid_token","error_description":"No authorization provided"}` | The client is pointed at the customer tier, `https://hugeai.co/api/mcp`, which needs a Huge AI API key. | For the public tools use `https://hugeai.co/mcp`. For the customer tier, send your key as `Authorization: Bearer`. |
| `429` with `Too many requests from this caller; try again in an hour.` | The public endpoint is rate limited per caller. | Wait, then retry. Avoid loops that call the tools repeatedly. |
| `400` with `Parse error: Invalid JSON` | The request body is not valid JSON. | Check quoting, especially in shell commands. |
| A tool result with `isError: true` and text starting `Input validation error` | `assess_vertical_fit` was called without `business`, or with fewer than 2 characters. | Pass `business` as a string of at least 2 characters, for example `"dental practice"`. |
| `405` on a browser visit | `GET https://hugeai.co/mcp` is not supported; the endpoint accepts `POST`. | Use an MCP client, or `POST` as in the curl example above. |
| `308` redirect | The URL has a trailing slash (`https://hugeai.co/mcp/`). | Use `https://hugeai.co/mcp` without the trailing slash. Some clients do not follow redirects on `POST`. |
| The client asks you to sign in with OAuth | It is probably configured for the customer tier, or it only supports OAuth. | Use `https://hugeai.co/mcp`, which needs no sign-in. OAuth is not offered yet. |

These responses were checked against the live endpoint on December 22, 2026. Start with [`scripts/check-connection.sh`](scripts/check-connection.sh) to see whether `initialize` and `tools/list` work from your network.

## FAQ

**Do I need an API key or an account?**
No. The public tier at `https://hugeai.co/mcp` needs no key and no sign-in. The customer tier at `https://hugeai.co/api/mcp` needs a Huge AI API key, issued by Huge AI.

**What is the difference between the public tier and the customer tier?**
The public tier offers three read-only tools: `huge_ai_offers`, `assess_vertical_fit` and `roadmap_booking_link`. The customer tier adds more tools for Huge AI customers, for example post drafts. See [Customer tier](#customer-tier).

**Can the tools change anything?**
No. All three public tools are read-only (`readOnlyHint: true`, `destructiveHint: false`).

**What data do I send, and is anything stored?**
You send only what a tool needs: nothing for `huge_ai_offers` and `roadmap_booking_link`, and the business description for `assess_vertical_fit`. Do not put personal or confidential information in `business`. How Huge AI handles data is described in the [Privacy Policy](https://hugeai.co/privacy).

**Does it return prices?**
No. The public tools return no prices.

**Are there rate limits?**
Yes. The public endpoint is rate limited per caller. When the limit is reached it answers `429` with "Too many requests from this caller; try again in an hour."

**Why do links in the answers end with `?ref=mcp`?**
Every URL the tools return carries `ref=mcp`, which marks visits that came through MCP.

**Is this repository open source?**
No. It is public to read, and licensed All Rights Reserved; see [LICENSE](LICENSE). Use of the hosted service is governed by the [Terms of Service](https://hugeai.co/terms).

**Where do I get help?**
Email [hello@hugeai.co](mailto:hello@hugeai.co).

## License

Copyright (c) 2026 Huge AI, Inc. All rights reserved. All contents of this repository are proprietary to Huge AI, Inc.; see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). Use of the hosted service is governed by the [Huge AI Terms of Service](https://hugeai.co/terms).
