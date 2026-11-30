import test from "node:test";
import assert from "node:assert/strict";
import { TOOLS, callTool } from "../site/api/mcp.js";

test("request_savings_report is listed with required fields", () => {
  const t = TOOLS.find((x) => x.name === "request_savings_report");
  assert.ok(t);
  assert.deepEqual(t.inputSchema.required, ["email", "where", "bill"]);
});

test("request_savings_report sends two emails and marks the source", async () => {
  process.env.RESEND_API_KEY = "test";
  const sent = [];
  callTool.fetch = async (_url, opts) => { sent.push(JSON.parse(opts.body)); return { ok: true }; };
  const out = await callTool("request_savings_report", { email: "Dev@Example.com", where: "OpenRouter", bill: "$100 to $500", jobs: ["Monitoring"], note: "hourly price check" });
  assert.equal(out.ok, true);
  assert.equal(sent.length, 2);
  assert.match(sent[0].text, /MCP server/);
  assert.match(sent[0].text, /hourly price check/);
  assert.deepEqual(sent[1].to, ["dev@example.com"]);
  delete callTool.fetch;
});

test("request_savings_report refuses a bad email and a bad choice", async () => {
  process.env.RESEND_API_KEY = "test";
  await assert.rejects(callTool("request_savings_report", { email: "nope", where: "OpenRouter", bill: "Under $100" }), /valid email/);
  await assert.rejects(callTool("request_savings_report", { email: "a@b.co", where: "Mars", bill: "Under $100" }), /must be one of/);
});
