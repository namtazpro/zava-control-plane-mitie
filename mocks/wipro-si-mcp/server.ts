// mocks/wipro-si-mcp/server.ts — Mitie stack override stub (Phase G).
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
    label: "wipro-si",
    seedNote: seed.note,
    tools: [
      { name: "listChangeRequests", description: "List Wipro-managed change requests against Mitie estate", parameters: { "system": "string?", "status": "string?" } },
      { name: "openIncident", description: "Open a P1/P2 incident with the SI", parameters: { "system": "string", "severity": "string", "summary": "string" } },
      { name: "getRunbook", description: "Fetch an operational runbook by id", parameters: { "runbookId": "string" } }
    ]
  });
});

app.post("/mcp/call/:tool", (req, res) => {
  const tool = req.params.tool;
  const args = (req.body ?? {}) as Record<string, unknown>;
  switch (tool) {
    case "listChangeRequests": return res.json({ ok: true, tool: "listChangeRequests", args, stub: true });
    case "openIncident": return res.json({ ok: true, tool: "openIncident", args, stub: true });
    case "getRunbook": return res.json({ ok: true, tool: "getRunbook", args, stub: true });
    default:
      return res.status(404).json({ ok: false, error: `unknown tool ${tool} ` });
  }
});

const port = Number(process.env["WIPRO_SI_MCP_PORT"] ?? 4234);
app.listen(port, () => console.log(`[wipro-si-mcp] listening on ${port} (stub)`));
