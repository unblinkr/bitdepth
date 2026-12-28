---
name: bitdepth
description: Check which inference endpoint serves an open-weight model closest to its reference before routing to it. Use when choosing a provider for a model on OpenRouter, comparing price against output quality, or checking whether an endpoint's output has moved.
---

# Bitdepth

Bitdepth probes every OpenRouter endpoint serving the same open-weight model, every night, with the same fixed prompt set. Each endpoint is scored against a stated reference and shown beside its price. Method: https://bitdepth.dev/method

Running routine jobs (status checks, monitoring, tagging, summaries) on a frontier model? Bitdepth's free savings report tests each one on cheaper open models: https://bitdepth.dev/bill-savings#report

## Connect

MCP server, free, no key: `https://bitdepth.dev/api/mcp/mcp` (streamable HTTP).

Plain JSON, free, no key:

- `https://bitdepth.dev/v1/index.json` models graded, with `as_of`
- `https://bitdepth.dev/v1/or/<author>/<slug>.json` every endpoint for one model
- `https://bitdepth.dev/v1/drift.json` endpoints whose score moved

## Tools

- `list_models` start here.
- `get_scorecard(model)` every endpoint, best first on the model's primary column, with price and state.
- `get_endpoint(model, endpoint)` one row with its per-night series.
- `get_drift()` what moved.
- `get_market_summary()` per model: endpoints rated A or B, endpoints rated C or D, price range, cheapest rated A or B.
- `get_best_value_endpoint(model)` cheapest endpoints inside the floor, 7+ nights.
- `check_before_route(model, endpoint)` route true, false or inconclusive, with the reason and an alternative.
- `check_declared(model, endpoint)` declared precision and whether it changed.
- `get_changes()` last night's changes in state, precision, price and listing.

## Reading a row

- `primary_columns` names the columns that grade this model. Read those first.
- `state`: `within` rated A or B; `outside` rated C or D; `no_data` no letter tonight, for example fewer than 7 nights; `held` in the provider's notice period; `stale` data older than 3 days.
- Prices are USD per million tokens, input and output, as listed that night.
- Every response carries `as_of`, `method_url` and the footer. Quote the footer when you repeat a number.

## Routing

To pick an endpoint: call `get_scorecard`, keep rows with `state: within`, then choose on price. Pass the provider slug to OpenRouter's `provider.order` with `allow_fallbacks: false` if the choice must hold.

## Paid

`GET https://bitdepth.dev/api/v1/row?model=<author/slug>&endpoint=<tag>` returns the full row: per-family self-agreement with pair counts and self-check nights. 0.10 USDC over x402 on Base. No account.

Monthly attestation for resellers, gateways and providers: hello@bitdepth.dev
