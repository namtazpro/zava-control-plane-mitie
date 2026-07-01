// mocks/sap-erp-mcp/server.ts — Mitie stack override stub (Phase G).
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
    label: "sap-erp",
    seedNote: seed.note,
    tools: [
      { name: "getPurchaseOrder", description: "Lookup an SAP purchase order by number", parameters: { "poNumber": "string" } },
      { name: "postGLEntry", description: "Post a GL entry to S/4HANA", parameters: { "creditAccount": "string", "amount": "number", "debitAccount": "string", "currency": "string" } },
      { name: "listOpenInvoices", description: "List AR/AP invoices open past their due date", parameters: { "company": "string?", "olderThanDays": "number?" } }
    ]
  });
});

app.post("/mcp/call/:tool", (req, res) => {
  const tool = req.params.tool;
  const args = (req.body ?? {}) as Record<string, unknown>;
  switch (tool) {
    case "getPurchaseOrder": return res.json({ ok: true, tool: "getPurchaseOrder", args, stub: true });
    case "postGLEntry": return res.json({ ok: true, tool: "postGLEntry", args, stub: true });
    case "listOpenInvoices": return res.json({ ok: true, tool: "listOpenInvoices", args, stub: true });
    default:
      return res.status(404).json({ ok: false, error: `unknown tool ${tool} ` });
  }
});

const port = Number(process.env["SAP_ERP_MCP_PORT"] ?? 4231);
app.listen(port, () => console.log(`[sap-erp-mcp] listening on ${port} (stub)`));
