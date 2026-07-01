"""Contract + Site generator — Mitie IFM overlay.

Sourced from the `facilities-management` industry primer + Mitie org-brief.
Classes retain their original `GeneratedClient` / `GeneratedBrand` names so
callers in `pack.py` are unchanged; semantically they now represent an FM
**Contract** (with a client) and the **Site** clusters delivered under it.

Distribution (deterministic for a given seed):
  * 6 contracts: 2 enterprise, 3 mid-market, 1 smb
  * sites per contract: 2 (enterprise), 1–2 (mid-market), 1 (smb) ⇒ ~10 sites total
  * annual contract value (ACV) by tier:
      enterprise   £5–20M   (blue-chip / defence / CNI IFM contracts)
      mid-market   £1–5M    (NHS trusts, local authorities, mid-corporate)
      smb          £100k–500k (single-site cleaning or M&E)
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass

__all__ = [
    "GeneratedClient",
    "GeneratedBrand",
    "generate_clients_and_brands",
]


# --- Hand-curated pools -------------------------------------------------------

# Real Mitie customers surfaced in the FY23–FY26 news cadence, plus plausible
# fillers. Order is fixed so the deterministic shuffle in
# generate_clients_and_brands stays stable.
_CLIENT_NAME_POOL: tuple[str, ...] = (
    "Network Rail",
    "Home Office",
    "Sellafield Ltd",
    "Government Property Agency",
    "AstraZeneca Macclesfield",
    "Kingston and Richmond NHS FT",
    "North Cumbria Integrated Care NHS FT",
    "AWE Nuclear Security Technologies",
    "Birmingham Airport",
    "Staffordshire County Council",
    "Ministry of Defence",
    "Department for Work and Pensions",
    "Lloyds Banking Group",
    "National Grid",
    "Diageo",
)

# Site pool: each site cluster represents a category of buildings under a
# contract (an HQ campus, a portfolio of regional offices, a data centre, etc.).
# Sampled without replacement so cluster names stay unique within a run.
_BRAND_NAME_POOL: tuple[str, ...] = (
    "Corporate HQ", "Regional Office Portfolio", "Data Centre Estate",
    "Manufacturing Site", "R&D Campus", "Distribution Centre",
    "Hospital Wing", "Outpatient Estate", "Detention Centre",
    "Airport Terminal", "Rail Depot", "Nuclear Licensed Site",
    "Defence Estate", "Retail Store Portfolio", "School Campus",
    "University Halls", "Museum Estate", "Sports Venue",
    "BESS Grid Connection", "Solar Farm", "Wind O&M Yard",
    "Refrigeration Estate", "Fire & Security Portfolio", "Water Network",
    "Custody Suite", "Front-of-House Portfolio", "Catering Contract",
    "Cleaning Contract", "Landscape Contract", "Waste Contract",
)

_INDUSTRIES: tuple[str, ...] = (
    "central-government", "nhs", "defence", "cni",
    "blue-chip-enterprise", "local-authority", "transport", "education",
)

_REGIONS: tuple[str, ...] = ("UK", "IE", "ES", "DK", "NO")

_MARKET_SEGMENTS: tuple[str, ...] = ("ifm", "hard-services", "soft-services", "compliance")

# Tier composition is exact (totals exactly 6).
_TIER_COMPOSITION: tuple[tuple[str, int], ...] = (
    ("enterprise", 2),
    ("mid-market", 3),
    ("smb", 1),
)

# Tier → annual revenue range (GBP).
_REVENUE_RANGE: dict[str, tuple[float, float]] = {
    "enterprise": (250_000_000.0, 5_000_000_000.0),
    "mid-market": (50_000_000.0, 250_000_000.0),
    "smb":        (5_000_000.0, 50_000_000.0),
}

# Tier → annual brand budget range (GBP). Drives _budget_for().
_BUDGET_RANGE: dict[str, tuple[float, float]] = {
    "enterprise": (5_000_000.0, 20_000_000.0),
    "mid-market": (1_000_000.0, 5_000_000.0),
    "smb":        (100_000.0, 500_000.0),
}


@dataclass(frozen=True)
class GeneratedClient:
    id: str
    name: str
    tier: str
    industry: str
    region: str
    annual_revenue_gbp: float


@dataclass(frozen=True)
class GeneratedBrand:
    id: str
    name: str
    client_id: str
    annual_budget_gbp: float
    market_segment: str


# --- Helpers ------------------------------------------------------------------

def _slugify(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return cleaned or "client"


def _money(rng: random.Random, low: float, high: float) -> float:
    """Sample within [low, high] and round to the nearest £1k for tidy demos."""
    raw = rng.uniform(low, high)
    return round(raw / 1000.0) * 1000.0


def _brands_for_tier(tier: str, rng: random.Random) -> int:
    if tier == "enterprise":
        return 2
    if tier == "mid-market":
        return rng.choice((1, 2))
    return 1  # smb


# --- Public API ---------------------------------------------------------------

def generate_clients_and_brands(
    *,
    seed: int = 42,
    client_count: int = 6,
) -> tuple[list[GeneratedClient], list[GeneratedBrand]]:
    """Return deterministic (clients, brands) lists.

    ``client_count`` defaults to 6 with the documented 2/3/1 tier split.
    Other counts scale the tiers proportionally using largest-remainder
    allocation; the 2/3/1 invariant is preserved at the default.
    """
    if client_count < 1:
        return [], []

    rng = random.Random(seed)

    # Tier assignment.
    if client_count == 6:
        tiers: list[str] = []
        for label, n in _TIER_COMPOSITION:
            tiers.extend([label] * n)
    else:
        # Proportional fallback for non-default counts.
        raw = [(label, n / 6 * client_count) for label, n in _TIER_COMPOSITION]
        floors = {label: int(value) for label, value in raw}
        remainder = client_count - sum(floors.values())
        leftovers = sorted(
            ((value - int(value), label) for label, value in raw),
            reverse=True,
        )
        for _, label in leftovers[:remainder]:
            floors[label] += 1
        tiers = []
        for label in ("enterprise", "mid-market", "smb"):
            tiers.extend([label] * floors[label])

    # Pick deterministic client names without replacement.
    name_pool = list(_CLIENT_NAME_POOL)
    rng.shuffle(name_pool)
    if client_count > len(name_pool):
        raise ValueError(
            f"client_count={client_count} exceeds curated pool size {len(name_pool)}"
        )
    chosen_names = name_pool[:client_count]

    clients: list[GeneratedClient] = []
    used_client_ids: set[str] = set()
    for name, tier in zip(chosen_names, tiers):
        slug = _slugify(name)
        candidate = f"ORG-client-{slug}"
        bumped = candidate
        suffix = 2
        while bumped in used_client_ids:
            bumped = f"{candidate}-{suffix}"
            suffix += 1
        used_client_ids.add(bumped)

        rev_low, rev_high = _REVENUE_RANGE[tier]
        clients.append(
            GeneratedClient(
                id=bumped,
                name=name,
                tier=tier,
                industry=rng.choice(_INDUSTRIES),
                region=rng.choice(_REGIONS),
                annual_revenue_gbp=_money(rng, rev_low, rev_high),
            )
        )

    # Brand pool sampled without replacement, in shuffled order.
    brand_pool = list(_BRAND_NAME_POOL)
    rng.shuffle(brand_pool)
    brand_cursor = 0

    brands: list[GeneratedBrand] = []
    used_brand_ids: set[str] = set()
    for client in clients:
        n_brands = _brands_for_tier(client.tier, rng)
        if brand_cursor + n_brands > len(brand_pool):
            raise ValueError("brand pool exhausted; widen _BRAND_NAME_POOL")
        for _ in range(n_brands):
            bname = brand_pool[brand_cursor]
            brand_cursor += 1
            slug = _slugify(bname)
            candidate = f"BRAND-{slug}"
            bumped = candidate
            suffix = 2
            while bumped in used_brand_ids:
                bumped = f"{candidate}-{suffix}"
                suffix += 1
            used_brand_ids.add(bumped)

            b_low, b_high = _BUDGET_RANGE[client.tier]
            brands.append(
                GeneratedBrand(
                    id=bumped,
                    name=bname,
                    client_id=client.id,
                    annual_budget_gbp=_money(rng, b_low, b_high),
                    market_segment=rng.choice(_MARKET_SEGMENTS),
                )
            )

    return clients, brands
