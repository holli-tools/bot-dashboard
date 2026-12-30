"""Per-family model catalog capping (max 3 per starting name: High / Mid / Low, per Free and Paid)."""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Sequence
from typing import Literal

from ai_brain.capability import estimate_model_capability, is_small_capacity_model
from ai_brain.enums import ProbeStatus
from ai_brain.models import AIModelSpec
from ai_brain.pricing import estimate_cost_per_query_usd

MAX_MODELS_PER_FAMILY_BUCKET = 3

ModelBand = Literal["high", "mid", "low"]
_BAND_ORDER: tuple[ModelBand, ...] = ("high", "mid", "low")

_PREFIX_SPLIT_RE = re.compile(r"[\s:/_-]+")
_LITE_WORD_RE = re.compile(r"(?:^|[-_/: ])lite(?:$|[-_/: ])")
_MINI_SMALL_WORD_RE = re.compile(r"(?:^|[-_/: ])(?:mini|small|nano|micro|instant|haiku)(?:$|[-_/: ])")
_PRO_WORD_RE = re.compile(r"(?:^|[-_/: ])pro(?:$|[-_/: ])")
_PARAM_B_RE = re.compile(r"(?:^|[-_/: ])(\d+(?:\.\d+)?)b(?:$|[-_/: ])")
_VERSION_RE = re.compile(r"(?<![a-z0-9])(\d+)(?:\.(\d+))?(?![a-z0-9]*b\b)")
_REASONING_HIGH_RE = re.compile(r"(?:^|[-_/: ])(?:o3|o4|r1|reasoner)(?:$|[-_/: ])")

_HIGH_TOKENS: tuple[str, ...] = (
    "carbon",
    "neon",
    "argon",
    "ultra",
    "hydrogen",
    "helium",
    "opus",
    "deep-research",
    "maverick",
    "gpt-oss-120b",
    "deepseek-v4-pro",
)
_MID_TOKENS: tuple[str, ...] = (
    "sonnet",
    "deepseek-v4-flash",
    "deepseek-v4.1-flash",
    "deepseek-flash",
    "deepseek-chat",
    "deepseek-v3",
    "llama-4-scout",
    "qwen3-32b",
    "qwen-qwq-32b",
    "gemma-4-26b",
)


def resolve_model_family_prefix(model: AIModelSpec) -> str:
    """Returns the normalized leading name token ('Anfangsname') used to group models."""
    raw_name = (model.name or "").strip()
    if raw_name:
        token = _PREFIX_SPLIT_RE.split(raw_name, maxsplit=1)[0].strip().lower()
        if token:
            return token
    raw_id = (model.id or model.model_id or "").strip().lower()
    if raw_id.startswith("or/"):
        return "openrouter"
    return _PREFIX_SPLIT_RE.split(raw_id, maxsplit=1)[0].strip() or "other"


def resolve_model_subprovider(model: AIModelSpec) -> str:
    """Extracts the upstream vendor slug (e.g. 'anthropic', 'openai') for multi-vendor gateways."""
    raw = (model.model_id or model.id or "").strip().lower().removeprefix("or/").lstrip("~")
    return raw.split("/", 1)[0] if "/" in raw else resolve_model_family_prefix(model)


def _extract_max_param_b(slug: str) -> float | None:
    matches = [float(m.group(1)) for m in _PARAM_B_RE.finditer(slug)]
    return max(matches) if matches else None


def classify_model_band(model: AIModelSpec) -> ModelBand:
    """Classifies a model into High, Mid, or Low tier within its family."""
    slug = f"{model.id} {model.model_id} {model.name}".lower()
    if (
        _LITE_WORD_RE.search(slug)
        or _MINI_SMALL_WORD_RE.search(slug)
        or is_small_capacity_model(model)
    ):
        return "low"

    params_b = _extract_max_param_b(slug)
    if params_b is not None and params_b <= 20.0:
        return "low"

    if "luna" in slug and "gpt-" in slug:
        return "low" if not _PRO_WORD_RE.search(slug) else "mid"

    if "gemini" in slug and "flash" in slug:
        return "mid"

    if any(tok in slug for tok in _MID_TOKENS) and not _PRO_WORD_RE.search(slug):
        return "mid"

    if (
        model.is_deep_agent
        or any(tok in slug for tok in _HIGH_TOKENS)
        or _PRO_WORD_RE.search(slug)
        or _REASONING_HIGH_RE.search(slug)
        or ("gpt-6" in slug)
        or ("gpt-5" in slug)
    ):
        return "high"

    cap = estimate_model_capability(model)
    if cap >= 87.5:
        return "high"
    if cap >= 73.0:
        return "mid"
    return "low"


def _extract_version_tuple(model: AIModelSpec) -> tuple[int, int]:
    slug = f"{model.model_id} {model.id}".lower()
    best = (0, 0)
    for match in _VERSION_RE.finditer(slug):
        major = int(match.group(1))
        minor = int(match.group(2) or 0)
        if major > 30:
            continue
        cand = (major, minor)
        if cand > best:
            best = cand
    return best


def _health_rank(model: AIModelSpec) -> int:
    if model.last_status == ProbeStatus.OK or model.paid_status == ProbeStatus.OK:
        return 3
    if model.last_status == ProbeStatus.UNTESTED:
        return 2
    if model.last_status in {ProbeStatus.QUOTA_LIMITED, ProbeStatus.AUTH_MISSING}:
        return 1
    return 0


def rank_model_for_band(model: AIModelSpec) -> tuple[int, int, float, tuple[int, int], float, str]:
    """Ranks models inside a band: enabled, healthy, strongest, newest version, lowest cost."""
    return (
        1 if model.enabled else 0,
        _health_rank(model),
        estimate_model_capability(model),
        _extract_version_tuple(model),
        -estimate_cost_per_query_usd(model),
        model.id,
    )


def _select_group_representatives(
    group: Sequence[AIModelSpec],
    *,
    max_per_group: int,
    prefer_subprovider_diversity: bool,
) -> list[AIModelSpec]:
    if len(group) <= max_per_group:
        return list(group)

    buckets: dict[ModelBand, list[AIModelSpec]] = {"high": [], "mid": [], "low": []}
    for model in group:
        buckets[classify_model_band(model)].append(model)
    for band in _BAND_ORDER:
        buckets[band].sort(key=rank_model_for_band, reverse=True)

    selected: list[AIModelSpec] = []
    selected_ids: set[str] = set()
    used_subproviders: set[str] = set()

    def _pick_from(pool: list[AIModelSpec]) -> AIModelSpec | None:
        if prefer_subprovider_diversity and used_subproviders:
            for cand in pool:
                if cand.id not in selected_ids and resolve_model_subprovider(cand) not in used_subproviders:
                    return cand
        for cand in pool:
            if cand.id not in selected_ids:
                return cand
        return None

    for band in _BAND_ORDER:
        if len(selected) >= max_per_group:
            break
        picked = _pick_from(buckets[band])
        if picked is not None:
            selected.append(picked)
            selected_ids.add(picked.id)
            used_subproviders.add(resolve_model_subprovider(picked))

    if len(selected) >= max_per_group:
        return selected

    remaining = [m for m in group if m.id not in selected_ids]
    remaining.sort(key=rank_model_for_band, reverse=True)

    # If the Low band was empty and multiple slots remain, keep one low-cost healthy model for spread.
    if not buckets["low"] and len(selected) == max_per_group - 1 and len(remaining) > 1:
        cheapest_healthy = min(
            remaining,
            key=lambda m: (
                -_health_rank(m),
                estimate_cost_per_query_usd(m),
                -estimate_model_capability(m),
                m.id,
            ),
        )
        selected.append(cheapest_healthy)
        return selected

    while len(selected) < max_per_group and remaining:
        picked = _pick_from(remaining)
        if picked is None:
            break
        selected.append(picked)
        selected_ids.add(picked.id)
        used_subproviders.add(resolve_model_subprovider(picked))
        remaining = [m for m in remaining if m.id not in selected_ids]

    return selected


def select_family_tier_representatives(
    models: Sequence[AIModelSpec],
    *,
    max_per_group: int = MAX_MODELS_PER_FAMILY_BUCKET,
) -> tuple[list[AIModelSpec], list[AIModelSpec]]:
    """Caps non-custom models to `max_per_group` (High/Mid/Low) per (starting name, Free/Paid).

    Returns `(kept_models, dropped_models)`. Custom models (`source == 'custom'`) are always kept.
    """
    if max_per_group <= 0:
        return list(models), []

    custom_models = [m for m in models if m.source == "custom"]
    managed_models = [m for m in models if m.source != "custom"]

    groups: dict[tuple[str, bool], list[AIModelSpec]] = defaultdict(list)
    for model in managed_models:
        groups[(resolve_model_family_prefix(model), bool(model.is_free))].append(model)

    kept_ids: set[str] = {m.id for m in custom_models}
    for (prefix, _is_free), group in groups.items():
        winners = _select_group_representatives(
            group,
            max_per_group=max_per_group,
            prefer_subprovider_diversity=(prefix == "openrouter"),
        )
        kept_ids.update(m.id for m in winners)

    kept = [m for m in models if m.id in kept_ids]
    dropped = [m for m in models if m.id not in kept_ids]
    return kept, dropped
