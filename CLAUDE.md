# Bitdepth probe harness

Nightly probe of OpenRouter inference endpoints. The repository is public so that GitHub Actions minutes are free. Two parts of it are published surfaces: `site/` is the live bitdepth.dev, and `data/public/v1/` is read by the live API and MCP server. Everything else (scorecards, trend files, run folders) is working data, not findings.

## Rules

- No em dashes in any file, docstring, commit message, issue title or run record.
- No prompt text or answer copied from a public benchmark or eval set.
- No file characterises a provider's intent or conduct. Scorecards report numbers against a stated reference and nothing else.
- From 2026-12-09 (method v1, Mancy's decision 2026-12-08) spend never exceeds $2.00 in a night or $12.00 in a calendar month across v1 nights (`probe.run.effective_cap`). Before that date: spend never exceeds $7.75 in a night (raised from $5.00 to $7.00 on 2026-11-04 for a third model, and to $7.75 on 2026-11-05 for MiMo V2.6 Pro from 2026-11-10). The cap is code, not convention.
- `OPENROUTER_API_KEY` is read from the environment only. It never appears in a file, a log, a run record or a commit.
- OpenRouter rate limits and terms are respected. Concurrency is 8 in the nightly workflow (raised from 4 on 2026-11-10, Mancy's decision) and never exceeds 8.
- Every run writes `data/runs/<date>/run.json` with a `source` marker (`live` for cron, `dispatch` for manual, `local` for a session run), the prompts dropped for budget, and the cost actually billed.
- No model-written code is executed. Graders compare strings and numbers only.

## Workflow

- Branch per change.
- Tests green before merge (`pytest`).
- Merge locally and push `main`.

## Layout

- `probe/` the package: `openrouter.py` (client), `generators.py` (prompt families and graders), `budget.py` (cost estimate and cap), `run.py` (nightly run), `score.py` (scorecard), `trend.py` (cross-night trend; reads files only), `packet.py` (private rows packet for one recipient, written to `packets/`, which git ignores; reads files only; `--attestation` adds the monthly cover, summary and the proposal page in `probe/templates/proposal.md`), `emit.py` (public JSON per model, index and drift list into `data/public/v1/`; reads files only), `badge.py` (badge SVG on request, into `packets/badges/`), `report.py` (quality-adjusted spend report: an OpenRouter activity export joined to the grades, into `packets/reports/`; `--fetch` reads `OPENROUTER_MGMT_KEY` from the environment only; run on demand by `.github/workflows/report.yml`, artifact only, never committed).
- `probe/routine.py` a one-off measurement, not part of the nightly: five synthetic routine agent jobs (heartbeat, monitor, inbox digest, research briefing, ticket tagging) sent with an agent-sized system prompt to one frontier model on default routing and to the cheapest endpoints on the route list; writes `data/routine/<date>/` (`run.json`, `responses.jsonl`, `jobs.jsonl`, `system.txt`, `report.md`). Its spend cap is the lower of the cap given, $5.00, and the nightly cap less the night's billed cost, and it refuses a date with no nightly run record. Run on demand by `.github/workflows/routine-jobs.yml` (typed confirmation; stops while the nightly is running).
- `probe/agentlogs.py` agent log savings, on demand: reads DataClaw-format session exports, groups sessions into jobs, flags unattended (cron) work, projects a month at OpenRouter list prices, and replays the final decision of gradable unattended jobs on the cheapest route-list endpoints. Log text and outputs stay in `packets/agentlogs/` (ignored) or the workflow artifact; only counts and costs go to `data/agentlogs/<date>/run.json`. Cap: the lower of the input, $3.00, and the nightly cap less every billed run that date. Run by `.github/workflows/agent-logs.yml` (typed confirmation; stops while the nightly is running).
- `probe/site.py` the static leaderboard, `/m/<model>` pages, `/charts`, share cards (Pillow, fonts in `probe/assets/fonts/`) and badges. `--preview` writes placeholder data (letters for providers, synthetic numbers) to `site/lab/`, noindex; `--live` writes real data to `site/` and only runs after `scripts/go-live.sh` (creates `site/.live`, which switches on the nightly rebuild). Reads files only.
- `probe/__init__.py` `MODELS`: a model with a `from` date is skipped on earlier run dates; a model with `days` runs only on those weekdays (Mistral, GLM, Gemma and MiMo run Monday and Thursday from 2026-11-12, Mancy's decision 2026-11-11; `EXTRA_DATES` keeps a self-check night on the full set). `is_active` decides.
- `data/prompts/fixed.jsonl` the v0 fixed probe set and `data/prompts/fixed-v1.jsonl` the v1 set (48 prompts, needle about 600 words, ids `fixed1-`), each written once, never changed during an experiment.
- Method v1 (from 2026-12-09): every model every night; Sunday (UTC run date) is a deep night (whole v1 fixed set plus 12 fresh), other nights a pulse (first 10 fixed plus first 5 fresh). `probe/__init__.py` holds the constants; `probe.run.select_prompts` picks the set.
- `data/runs/<date>/` one folder per night: `endpoints.json`, `prompts.jsonl`, `responses.jsonl`, `run.json`, and `selfcheck.jsonl` on a self-check night.
- `data/scorecard/<date>.md` and `latest.md`.
- `data/public/v1/` the machine-readable files the site and MCP server read: `or/<author>/<slug>.json`, `index.json`, `drift.json` (schema `bitdepth.or.v1`), and `routes/<author>/<slug>.json`, the route list per model (schema `bitdepth.routelist.v1`; same rule as `check_before_route`, shared with the site through `site/api/_lib/routes.js`).
- `data/trend/<date>.md`, `<date>.json` and the `latest` copies: the cross-night view, rewritten every night from every run folder.
- `actor/` and `.actor/` the Apify actor (Bitdepth Endpoint Probe): one on-demand probe of one endpoint, graded against the latest night's reference with the nightly code; `OPENROUTER_API_KEY` is an actor env secret; per-probe spend cap in `actor/probe_one.py`.
- `tasks/<slug>/` one folder per task brief with `TASK.md`, `QUESTIONS.md`, `REPORT.md`.
- `.github/workflows/nightly.yml` the schedule.
