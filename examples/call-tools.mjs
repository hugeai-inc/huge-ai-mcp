#!/usr/bin/env node
// Call the three public Huge AI MCP tools from Node.js, with no key.
// Uses the built-in fetch (Node.js 18+). No packages to install.
//
//   node examples/call-tools.mjs
//   node examples/call-tools.mjs "a plumbing company that misses calls after hours"
//
// The server replies with server-sent events (Content-Type: text/event-stream),
// so the JSON-RPC result is read from the "data:" line. It also requires the
// Accept header below; without it the server answers 406.

const ENDPOINT = "https://hugeai.co/mcp";

async function rpc(method, params, id = 1) {
  const body = { jsonrpc: "2.0", id, method };
  if (params !== undefined) body.params = params;
  const res = await fetch(ENDPOINT, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json, text/event-stream",
    },
    body: JSON.stringify(body),
  });
  const raw = await res.text();
  if (res.status === 429) {
    console.error(`Rate limited (HTTP 429): ${raw}`);
    process.exit(1);
  }
  if (!res.ok) throw new Error(`HTTP ${res.status} from ${ENDPOINT}: ${raw}`);
  let json = raw;
  if ((res.headers.get("content-type") || "").includes("text/event-stream")) {
    const line = raw.split(/\r?\n/).find((l) => l.startsWith("data:"));
    if (!line) throw new Error(`No data line in event-stream reply: ${raw}`);
    json = line.slice("data:".length).trim();
  }
  const msg = JSON.parse(json);
  if (msg.error) throw new Error(`JSON-RPC error: ${JSON.stringify(msg.error)}`);
  return msg.result;
}

async function callTool(name, args = {}) {
  const result = await rpc("tools/call", { name, arguments: args });
  const text = (result.content || []).map((c) => c.text || "").join("\n");
  if (result.isError) throw new Error(`${name} returned an error: ${text}`);
  return text;
}

const business = process.argv[2] || "dental practice";

const tools = (await rpc("tools/list")).tools;
console.log("Tools:", tools.map((t) => t.name).join(", "), "\n");

console.log("== huge_ai_offers ==");
console.log(await callTool("huge_ai_offers"), "\n");

console.log(`== assess_vertical_fit (${business}) ==`);
console.log(await callTool("assess_vertical_fit", { business }), "\n");

console.log("== roadmap_booking_link ==");
console.log(await callTool("roadmap_booking_link"));
