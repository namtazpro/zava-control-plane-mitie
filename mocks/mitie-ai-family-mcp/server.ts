// mocks/mitie-ai-family-mcp/server.ts — Mitie stack override stub (Phase G).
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
    label: "mitie-ai-family",
    seedNote: seed.note,
    tools: [
      { name: "askAriaHelpdesk", description: "Ask Aria (helpdesk copilot) a natural-language query", parameters: { "question": "string", "ticketId": "string?" } },
      { name: "askEllaEngineering", description: "Ask Ella (engineering copilot) for asset guidance", parameters: { "assetId": "string?", "question": "string" } },
      { name: "askPercyPlanning", description: "Ask Percy (workforce planning copilot) for a shift plan", parameters: { "horizonDays": "number", "siteId": "string" } }
    ]
  });
});

app.post("/mcp/call/:tool", (req, res) => {
  const tool = req.params.tool;
  const args = (req.body ?? {}) as Record<string, unknown>;
  switch (tool) {
    case "askAriaHelpdesk": return res.json({ ok: true, tool: "askAriaHelpdesk", args, stub: true });
    case "askEllaEngineering": return res.json({ ok: true, tool: "askEllaEngineering", args, stub: true });
    case "askPercyPlanning": return res.json({ ok: true, tool: "askPercyPlanning", args, stub: true });
    default:
      return res.status(404).json({ ok: false, error: `unknown tool ${tool} ` });
  }
});

const port = Number(process.env["MITIE_AI_MCP_PORT"] ?? 4235);
app.listen(port, () => console.log(`[mitie-ai-family-mcp] listening on ${port} (stub)`));
