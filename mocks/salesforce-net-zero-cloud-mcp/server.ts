// mocks/salesforce-net-zero-cloud-mcp/server.ts — Mitie stack override stub (Phase G).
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
    label: "sf-net-zero-cloud",
    seedNote: seed.note,
    tools: [
      { name: "postEmissionsRecord", description: "Log an emissions record (scope 1/2/3)", parameters: { "contractId": "string?", "scope": "string", "period": "string", "kgCO2e": "number" } },
      { name: "getContractFootprint", description: "Return a contracts rolling annual carbon footprint", parameters: { "contractId": "string" } },
      { name: "listSbtiTargets", description: "List active SBTi-aligned reduction targets", parameters: {  } }
    ]
  });
});

app.post("/mcp/call/:tool", (req, res) => {
  const tool = req.params.tool;
  const args = (req.body ?? {}) as Record<string, unknown>;
  switch (tool) {
    case "postEmissionsRecord": return res.json({ ok: true, tool: "postEmissionsRecord", args, stub: true });
    case "getContractFootprint": return res.json({ ok: true, tool: "getContractFootprint", args, stub: true });
    case "listSbtiTargets": return res.json({ ok: true, tool: "listSbtiTargets", args, stub: true });
    default:
      return res.status(404).json({ ok: false, error: `unknown tool ${tool} ` });
  }
});

const port = Number(process.env["SF_NZC_MCP_PORT"] ?? 4233);
app.listen(port, () => console.log(`[sf-net-zero-cloud-mcp] listening on ${port} (stub)`));
