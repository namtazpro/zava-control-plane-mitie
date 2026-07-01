// mocks/vodafone-connectivity-mcp/server.ts — Mitie stack override stub (Phase G).
// Minimal FastMCP-style HTTP shim: /mcp/tools declares surface,
// /mcp/call/:tool dispatches to a stub responder that echoes args.
// Replace with real fixtures + logic during downstream compose-domain.
import express from "express";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const dir = path.dirname(fileURLToPath(import.meta.url));
const seed = JSON.parse(readFileSync(path.join(dir, "data.json"), "utf-8")) as {
  note: string;
  samples: unknown[];
};

const app = express();
app.use(express.json());

app.get("/mcp/tools", (_req, res) => {
  res.json({
    label: "vodafone",
    seedNote: seed.note,
    tools: [
      { name: "listSiteLinks", description: "List MPLS/SD-WAN links delivered by Vodafone per site", parameters: { "siteId": "string" } },
      { name: "provisionSim", description: "Provision a fleet SIM against an engineer", parameters: { "engineerId": "string", "plan": "string" } },
      { name: "getLinkHealth", description: "Return the last 24h health telemetry for a link", parameters: { "linkId": "string" } }
    ]
  });
});

app.post("/mcp/call/:tool", (req, res) => {
  const tool = req.params.tool;
  const args = (req.body ?? {}) as Record<string, unknown>;
  switch (tool) {
    case "listSiteLinks": return res.json({ ok: true, tool: "listSiteLinks", args, stub: true });
    case "provisionSim": return res.json({ ok: true, tool: "provisionSim", args, stub: true });
    case "getLinkHealth": return res.json({ ok: true, tool: "getLinkHealth", args, stub: true });
    default:
      return res.status(404).json({ ok: false, error: `unknown tool ${tool} ` });
  }
});

const port = Number(process.env["VODAFONE_MCP_PORT"] ?? 4236);
app.listen(port, () => console.log(`[vodafone-mcp] listening on ${port} (stub)`));
