"""Cadenced rituals registry — pitch-e5.

Several agency rituals are inherently scheduled, not on-demand: weekly
pitch reviews on Monday morning, monthly client P&L on the 1st, etc.
The Poisson-ramp simulator (``simulator_orchestrator``) spawns the rest
of the live domains at random, but these need to fire on a wall-clock
cadence to feel like a real agency.

This module is the single source of truth for those scheduled rituals.
Each :class:`CadencedRitual` references a ``workflow_type`` that must
exist in :mod:`api.shared.domains`; the cadence loop in
:mod:`api.server.services.cadence_loader` drives the actual spawning.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CadencedRitual:
    """A workflow that fires on a crontab-style schedule, not on Poisson ramp."""

    name: str
    workflow_type: str
    cron_like: str
    description: str


CADENCED_RITUALS: tuple[CadencedRitual, ...] = (
    CadencedRitual(
        "soc-shift-handover",
        "soc-shift-handover",
        "0 6 * * *",
        "06:00 daily — Security Operations Centre shift handover",
    ),
    CadencedRitual(
        "weekly-safety-walk",
        "hs-safety-walk",
        "0 8 * * 1",
        "Monday 08:00 — SHEQ weekly safety walk on nominated site",
    ),
    CadencedRitual(
        "weekly-bid-cab",
        "bid-go-no-go",
        "0 14 * * 5",
        "Friday 14:00 — bid change-approval board and pipeline scrub",
    ),
    CadencedRitual(
        "monthly-riddor-review",
        "riddor-incident-report",
        "0 9 1 * *",
        "1st of month 09:00 — group RIDDOR incident review",
    ),
    CadencedRitual(
        "quarterly-qbr",
        "client-qbr",
        "0 9 1 1,4,7,10 *",
        "1st of quarter 09:00 — client quarterly business reviews",
    ),
    CadencedRitual(
        "annual-iso-audit",
        "iso-audit-cycle",
        "0 9 1 9 *",
        "1 Sep 09:00 — annual ISO 9001/14001/45001/27001 audit cycle",
    ),
    CadencedRitual(
        "annual-secr-disclosure",
        "secr-csrd-tcfd-disclosure",
        "0 9 1 7 *",
        "1 Jul 09:00 — Plan Zero SECR / CSRD / TCFD annual disclosure",
    ),
)
