"""Bitdepth nightly probe of OpenRouter inference endpoints."""

BUDGET_USD = 7.75
CONCURRENCY = 4
MAX_TOKENS = 512
SEED = 42
FIXED_SEED = 20261026

# From 2026-11-12 the four newer models run twice a week (Monday and Thursday, UTC run date)
# to hold spend near $25 a week (Mancy, 2026-11-11). EXTRA_DATES keeps the 2026-11-14 self-check
# night on the full set.
TWICE_WEEKLY = (0, 3)
EXTRA_DATES = {"2026-11-14"}

# Models probed every night unless "days" limits them. The label is used in file names and scorecard headings.
MODELS = [
    {"label": "gpt-oss-120b", "slug": "openai/gpt-oss-120b"},
    {"label": "deepseek-v4-pro", "slug": "deepseek/deepseek-v4-pro"},
    # Added 2026-11-04: the model every public complaint in the 2026-10-27 sweeps names.
    {"label": "deepseek-v4.1-flash-1017", "slug": "deepseek/deepseek-v4.1-flash-1017"},
    # Added 2026-11-04: open weights released 2026-10-29; Mistral serves it first-party, so the
    # pool can be graded against its own lab as third-party hosts arrive. Two to three endpoints
    # at launch, under six, so the run flags it short until hosts join.
    {"label": "mistral-large-4-0", "slug": "mistralai/mistral-large-4-0", "days": TWICE_WEEKLY},
    # Added 2026-11-05, first probed 2026-11-10 so the Nov 9 self-check night runs on the
    # same set as the fourteen-night read. Picked from r/SillyTavernAI and r/openrouter
    # complaints about which provider serves a weaker copy. Estimated about $0.90 and
    # $0.70 a night at 2026-11-05 prices; four models were about $5.24, so six stay under the cap.
    {"label": "glm-5.3-flash", "slug": "z-ai/glm-5.3-flash", "from": "2026-11-10", "days": TWICE_WEEKLY},
    {"label": "gemma-4-31b-it", "slug": "google/gemma-4-31b-it", "from": "2026-11-10", "days": TWICE_WEEKLY},
    # Added 2026-11-05 with the cap raised to $7.75: the model with the most provider-quality
    # complaint threads in r/SillyTavernAI (12 in 60 days). Five endpoints, about $0.81 a night,
    # most of it one endpoint at $4 / $8 per M.
    {"label": "mimo-v2.6-pro", "slug": "xiaomi/mimo-v2.6-pro", "from": "2026-11-10", "days": TWICE_WEEKLY},
]

# Method v1 from 2026-12-09 (Mancy, 2026-12-08): hold spend near $10 a month.
# Every model runs every night. Sunday (UTC run date) is the deep night: the whole v1 fixed set
# plus that night's fresh set. Other nights are a pulse: the first PULSE_FIXED fixed prompts
# (the same ids every night, so self-agreement still has a night-to-night pair) plus the first
# PULSE_FRESH fresh prompts. The needle passage is about 600 words instead of 2,500.
METHOD_V0 = "v0"
METHOD_V1 = "v1"
V1_FROM = "2026-12-09"
V1_BUDGET_USD = 2.00
MONTHLY_CAP_USD = 12.00
DEEP_WEEKDAY = 6
PULSE_FIXED = 10
PULSE_FRESH = 5
V1_NEEDLE_WORDS = 600


def method_for(date: str | None) -> str:
    """The method version a run date is probed under."""
    return METHOD_V1 if date and date >= V1_FROM else METHOD_V0


def night_cap(date: str | None) -> float:
    """The nightly spend cap for a run date."""
    return V1_BUDGET_USD if method_for(date) == METHOD_V1 else BUDGET_USD


def is_deep(date: str) -> bool:
    """True on a v1 deep night (Sunday, UTC run date). v0 nights were all deep."""
    from datetime import date as _d
    if method_for(date) != METHOD_V1:
        return True
    return _d.fromisoformat(date).weekday() == DEEP_WEEKDAY


# Declared quantizations that count as full precision for the reference rule.
FULL_PRECISION = {"bf16", "fp16"}


def is_active(m: dict, date: str | None) -> bool:
    """True when model m runs on date (YYYY-MM-DD). No date means always."""
    if not date:
        return True
    if m.get("from") and date < m["from"]:
        return False
    days = m.get("days")
    if days is None or date in EXTRA_DATES or date >= V1_FROM:
        return True
    from datetime import date as _d
    return _d.fromisoformat(date).weekday() in days
