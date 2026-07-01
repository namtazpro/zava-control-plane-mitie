// mocks/microsoft-azure-lakehouse-mcp/server.ts — Mitie stack override stub (Phase G).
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
    label: "azure-lakehouse",
    seedNote: seed.note,
    tools: [
      { name: "listGoldTables", description: "List curated gold-layer tables in the Fabric lakehouse", parameters: { "domain": "string?" } },
      { name: "readGoldTable", description: "Read rows from a Fabric gold table", parameters: { "table": "string", "limit": "number?" } },
      { name: "runNotebook", description: "Kick off a Fabric notebook run and return the run id", parameters: { "params": "object?", "notebook": "string" } }
    ]
  });
});

app.post("/mcp/call/:tool", (req, res) => {
  const tool = req.params.tool;
  const args = (req.body ?? {}) as Record<string, unknown>;
  switch (tool) {
    case "listGoldTables": return res.json({ ok: true, tool: "listGoldTables", args, stub: true });
    case "readGoldTable": return res.json({ ok: true, tool: "readGoldTable", args, stub: true });
    case "runNotebook": return res.json({ ok: true, tool: "runNotebook", args, stub: true });
    default:
      return res.status(404).json({ ok: false, error: `unknown tool ${tool} ` });
  }
});

const port = Number(process.env["AZURE_LAKEHOUSE_MCP_PORT"] ?? 4230);
app.listen(port, () => console.log(`[azure-lakehouse-mcp] listening on ${port} (stub)`));
