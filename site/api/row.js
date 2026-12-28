// Pay per call: one endpoint's full row with trend detail.
// GET /api/v1/row?model=<author/slug>&endpoint=<tag>
// 0.10 USDC over x402 on Base. No account, no key.

import { checkKey, keyFrom } from "./_lib/keys.js";
import { getEndpoint, getFullRow, isModelId } from "./_lib/data.js";
import { challenge, challengeHeaders, payTo, receiptFrom, settlementHeaders, verifyAndSettle } from "./_lib/x402.js";

export const PRICE_ATOMIC = "100000"; // 0.10 USDC (6 decimals)
export const BAZAAR = {
  bazaar: {
    info: {
      input: {
        type: "http",
        method: "GET",
        queryParams: { model: "deepseek/deepseek-v4-pro", endpoint: "deepinfra/fp8" },
      },
      output: {
        type: "json",
        example: {
          schema: "bitdepth.or.row.v1",
          model: "deepseek/deepseek-v4-pro",
          as_of: "2026-12-28",
          row: {
            tag: "deepinfra/fp8",
            provider_slug: "deepinfra",
            declared_quant: "fp8",
            nights: 62,
            exact: 79.9,
            string: 62.5,
            self_agree: 65.2,
            state: "within",
            price_out_per_m: 2.6,
          },
          detail: { exact_mean: 79.9, exact_min: 61.5, exact_max: 100.0 },
          method_url: "https://bitdepth.dev/method",
        },
      },
    },
    schema: {
      $schema: "https://json-schema.org/draft/2020-12/schema",
      type: "object",
      properties: {
        input: {
          type: "object",
          properties: {
            type: { type: "string", const: "http" },
            method: { type: "string", enum: ["GET", "HEAD"] },
            queryParams: {
              type: "object",
              properties: {
                model: { type: "string", description: "OpenRouter model id, e.g. deepseek/deepseek-v4-pro. List at https://bitdepth.dev/v1/index.json" },
                endpoint: { type: "string", description: "Endpoint tag from https://bitdepth.dev/v1/or/<model>.json, e.g. deepinfra/fp8" },
              },
              required: ["model", "endpoint"],
            },
            headers: { type: "object", additionalProperties: { type: "string" } },
          },
          required: ["type", "method"],
          additionalProperties: false,
        },
        output: {
          type: "object",
          properties: { type: { type: "string" }, example: { type: "object" } },
          required: ["type"],
        },
      },
      required: ["input"],
    },
  },
};
const RESOURCE_EXTRA = {
  serviceName: "Bitdepth",
  tags: ["llm", "inference", "quantization", "openrouter", "verification"],
  iconUrl: "https://bitdepth.dev/assets/icon.png",
};
const DESCRIPTION = "Bitdepth grades every OpenRouter endpoint for an open-weight model nightly against a published reference. Call this before routing to a provider to see whether that endpoint serves the model it advertises: its full nightly row (per-night exact match, per-family self-agreement with pair counts, self-check nights, declared quantization).";

function send(res, status, body, headers = {}) {
  for (const [k, v] of Object.entries(headers)) res.setHeader(k, v);
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  return res.status(status).send(JSON.stringify(body));
}

export default async function handler(req, res, deps = {}) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Expose-Headers", "Payment-Required, PAYMENT-RESPONSE, X-Payment-Response");
  if (req.method === "OPTIONS") {
    res.setHeader("Access-Control-Allow-Headers", "PAYMENT-SIGNATURE, X-PAYMENT, X-Bitdepth-Key, Content-Type");
    return res.status(204).end();
  }
  if (req.method !== "GET" && req.method !== "HEAD") return send(res, 405, { error: "method_not_allowed" });

  const model = String(req.query.model || "");
  const tag = String(req.query.endpoint || "");
  const host = req.headers["x-forwarded-host"] || req.headers.host || "bitdepth.dev";
  if (!payTo()) return send(res, 503, { error: "payments_not_configured", detail: "X402_PAYTO is not set." });
  if (!isModelId(model) || !tag) {
    // Discovery probes (x402scan, Bazaar crawlers) call the bare route. Answer them with
    // the challenge before validating the query, so the route reads as payable. A paid
    // call with no query still gets 400 here, before anything is settled.
    if (!receiptFrom(req.headers)) {
      const bare = challenge({ priceAtomic: PRICE_ATOMIC, resourceUrl: `https://${host}/api/v1/row`, description: DESCRIPTION, extensions: BAZAAR, resourceExtra: RESOURCE_EXTRA });
      return send(res, 402, bare, challengeHeaders(bare, PRICE_ATOMIC));
    }
    return send(res, 400, { error: "bad_request", usage: "/api/v1/row?model=deepseek/deepseek-v4-pro&endpoint=<tag from /v1/or/<model>.json>" });
  }

  const { row } = await getEndpoint(model, tag).catch(() => ({ row: undefined }));
  if (row === undefined) return send(res, 502, { error: "upstream_unavailable" });
  if (!row) return send(res, 404, { error: "not_found", model, endpoint: tag });

  if (row.held) return send(res, 409, { error: "in_notice_period", model, endpoint: tag, detail: "This provider is still inside its notice period. Its results are not public yet, so there is nothing to sell." });

  // Watch subscribers: a valid key returns the row with no payment.
  if (keyFrom(req)) {
    const k = await checkKey(req, deps.fetch);
    if (!k.ok) return send(res, k.status, { error: k.error, help: "Keys come with Bitdepth Watch: https://bitdepth.dev/watch" });
    const full = await getFullRow(model, tag).catch(() => null);
    if (!full) return send(res, 502, { error: "upstream_unavailable" });
    return send(res, 200, full, { "Cache-Control": "no-store", "X-Bitdepth-Plan": "watch" });
  }

  const resourceUrl = `https://${host}/api/v1/row?model=${encodeURIComponent(model)}&endpoint=${encodeURIComponent(tag)}`;
  const opts = { priceAtomic: PRICE_ATOMIC, resourceUrl, description: DESCRIPTION, extensions: BAZAAR, resourceExtra: RESOURCE_EXTRA };
  const ch = challenge(opts);

  const receipt = receiptFrom(req.headers);
  if (!receipt) return send(res, 402, ch, challengeHeaders(ch, PRICE_ATOMIC));

  // Build the row before taking money, so a data fetch can never fail after settlement.
  const full = await getFullRow(model, tag).catch(() => null);
  if (!full) return send(res, 502, { error: "upstream_unavailable" });

  const result = await verifyAndSettle(receipt, opts, deps.fetch);
  if (!result.ok) {
    const status = result.status;
    return send(res, status, { ...ch, status: "payment_failed", reason: result.reason }, status === 402 ? challengeHeaders(ch, PRICE_ATOMIC) : {});
  }
  return send(res, 200, full, { ...settlementHeaders(result.settlement), "Cache-Control": "no-store" });
}
