// mocks/ibm-maximo-cafm-mcp/server.ts — Mitie stack override stub (Phase G).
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
    label: "maximo-cafm",
    seedNote: seed.note,
    tools: [
      { name: "listWorkOrders", description: "List work orders for a site", parameters: { "status": "string?", "siteId": "string", "limit": "number?" } },
      { name: "createReactiveWO", description: "Create a reactive work order from a helpdesk ticket", parameters: { "priority": "string", "assetId": "string", "siteId": "string", "description": "string" } },
      { name: "completePPM", description: "Close a planned preventive maintenance task", parameters: { "verified": "boolean", "completedAt": "string", "ppmId": "string" } },
      { name: "raisePermitToWork", description: "Issue a permit-to-work against a work order", parameters: { "validHours": "number", "permitType": "string", "workOrderId": "string" } }
    ]
  });
});

app.post("/mcp/call/:tool", (req, res) => {
  const tool = req.params.tool;
  const args = (req.body ?? {}) as Record<string, unknown>;
  switch (tool) {
    case "listWorkOrders": return res.json({ ok: true, tool: "listWorkOrders", args, stub: true });
    case "createReactiveWO": return res.json({ ok: true, tool: "createReactiveWO", args, stub: true });
    case "completePPM": return res.json({ ok: true, tool: "completePPM", args, stub: true });
    case "raisePermitToWork": return res.json({ ok: true, tool: "raisePermitToWork", args, stub: true });
    default:
      return res.status(404).json({ ok: false, error: `unknown tool ${tool} ` });
  }
});

const port = Number(process.env["MAXIMO_MCP_PORT"] ?? 4232);
app.listen(port, () => console.log(`[maximo-cafm-mcp] listening on ${port} (stub)`));
