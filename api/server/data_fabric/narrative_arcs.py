"""Pre-canned narrative arcs for the cosmic-lens HUD (Pitch D5).

The cosmic lens normally surfaces personae by *role id*
(e.g. ``cfo``, ``ap_clerk``). For pitch storytelling we want named
humans with photos and short bios so the demo operator can point at a
city and say "that's Aisha — she's been over-promoted; watch the
risk-averse calls" instead of "that's the finance_bp city".

This module is intentionally a static, hand-curated registry. It is
*not* derived from the synthetic employee generator at runtime — the
arcs are part of the pitch script, so they're checked into git.

The ``employee_id`` values follow the same pattern as
``api.server.data_fabric.employee_gen`` outputs
(``PERSON-EMP-0001``..``PERSON-EMP-0100``) so a future engagement-time
swap can join arcs back to the synthetic org chart on a single key.

The ``role`` values must exist in ``api.shared.personas.PERSONAS``;
the test suite asserts this.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PersonaArc:
    """One named individual surfaced in the demo HUD."""

    employee_id: str
    name: str
    role: str
    photo_url: str
    one_liner: str
    arc: str
    function: str


ARCS: tuple[PersonaArc, ...] = (
    PersonaArc(
        employee_id="PERSON-EMP-0003",
        name="Aisha Khan",
        role="finance_bp",
        photo_url="/assets/personae/aisha.png",
        one_liner="Finance BP embedded in Care & Custody, watching mobilisation burn",
        arc=(
            "Home Office IRC mobilisation is 6 weeks in with agency-hours "
            "tracking ahead of plan. She flags every sub-vendor call-off and "
            "pushes back on scope creep before it hits the P&L."
        ),
        function="finance",
    ),
    PersonaArc(
        employee_id="PERSON-EMP-0011",
        name="Simon Kirkhope",
        role="cfo",
        photo_url="/assets/personae/simon.png",
        one_liner="CFO, ex-Compass Group, running the FY26–FY28 tech-dividend plan",
        arc=(
            "Two years in, mandate to convert the AI stack into a 40bps "
            "margin lift. Pushes ROIC on every bolt-on and personally chairs "
            "the quarterly bid pipeline scrub."
        ),
        function="finance",
    ),
    PersonaArc(
        employee_id="PERSON-EMP-0024",
        name="Priya Raman",
        role="ap_clerk",
        photo_url="/assets/personae/priya.png",
        one_liner="AP clerk in shared services, the team's Coupa memory",
        arc=(
            "Has watched every sub-vendor trick in the book — duplicate PO "
            "splits, retention withholds, MSA reset attempts. Her reject rate "
            "spikes whenever a new mobilisation lead onboards."
        ),
        function="finance",
    ),
    PersonaArc(
        employee_id="PERSON-EMP-0037",
        name="Rachael Wilkinson",
        role="controller",
        photo_url="/assets/personae/rachael.png",
        one_liner="Group financial controller, IFRS-16 and SECR closer",
        arc=(
            "FRC review landed last quarter. Treats every contract-modification "
            "override as a future audit finding and demands the Plan Zero "
            "emissions delta before signing any Marlowe bolt-on close."
        ),
        function="finance",
    ),
    PersonaArc(
        employee_id="PERSON-EMP-0052",
        name="Lena Brandt",
        role="hr_bp",
        photo_url="/assets/personae/lena.png",
        one_liner="HR BP for Technical Services, juggling GPA + Sellafield ramp",
        arc=(
            "Backlog of 40 open engineer reqs and a shrinking SIA-licensed "
            "security pool. Decisions skew toward speed; she'll wave through "
            "borderline vetting queries so mobilisation doesn't slip."
        ),
        function="hr",
    ),
    PersonaArc(
        employee_id="PERSON-EMP-0068",
        name="Sven Eriksen",
        role="recruiter",
        photo_url="/assets/personae/sven.png",
        one_liner="Senior recruiter for frontline engineers, quota-led",
        arc=(
            "Compensation tied to time-to-hire on Gas Safe fitters and CSCS "
            "electricians. Pushes vetting to close fast — pairs well with "
            "Lena, friction with the SHEQ compliance leads."
        ),
        function="hr",
    ),
    PersonaArc(
        employee_id="PERSON-EMP-0081",
        name="Peter Dickinson",
        role="gc",
        photo_url="/assets/personae/peter.png",
        one_liner="Chief legal officer & company secretary, guarding public-sector redlines",
        arc=(
            "Ran the Marlowe carve-out. Cautious on Data Protection Impact "
            "Assessments for AI-in-helpdesk pilots and will personally review "
            "any change note affecting the Home Office IRC contract."
        ),
        function="legal",
    ),
    PersonaArc(
        employee_id="PERSON-EMP-0094",
        name="Andrew Peel",
        role="cpo",
        photo_url="/assets/personae/andrew.png",
        one_liner="Chief procurement officer, sub-vendor consolidator, Plan-Zero-scope-3-conscious",
        arc=(
            "Targeting 7% category savings while collapsing the sub-vendor "
            "tail. Slow-walks single-source security awards and demands a "
            "Scope 3 emissions delta on every renewal above £500k."
        ),
        function="procurement",
    ),
)


def by_role(role: str) -> tuple[PersonaArc, ...]:
    """Return all arcs whose persona role matches ``role``."""
    return tuple(a for a in ARCS if a.role == role)


def by_function(function: str) -> tuple[PersonaArc, ...]:
    """Return all arcs whose corporate function matches ``function``."""
    return tuple(a for a in ARCS if a.function == function)


# ── Strategic themes — Mitie org-brief overlay ────────────────────
# Cosmic-lens narrative arcs at the *portfolio* level, one row per
# `brief.strategic_themes[]`. These sit alongside :data:ARCS (which
# are named-individual arcs) so demo hosts can zoom out to the CEO's
# multi-year story after zooming in on a persona.


@dataclass(frozen=True)
class StrategicTheme:
    """One multi-year portfolio-level narrative from the org-brief."""

    id: str
    headline: str
    summary: str
    function_focus: tuple[str, ...]
    timeline_hint: str


STRATEGIC_THEMES: tuple[StrategicTheme, ...] = (
    StrategicTheme(
        id="facilities-transformation-plan",
        headline="Facilities-transformation plan lands the tech dividend",
        summary=(
            "Three-year FY26–FY28 programme to rebase the operating model on "
            "the group's own AI/tech stack: IFM-first bidding, unified "
            "helpdesk-to-work-order flow, and productised sustainability."
        ),
        function_focus=("strategy", "tech", "commercial", "service-delivery"),
        timeline_hint="FY26–FY28",
    ),
    StrategicTheme(
        id="plan-zero-sustainability",
        headline="Plan Zero underwrites the enterprise sales pitch",
        summary=(
            "Net-zero-by-2025-for-own-emissions and net-zero-by-2035-for-value-"
            "chain, backed by SBTi and Salesforce Net Zero Cloud. Frontline "
            "for public-sector and blue-chip bids where SECR/CSRD credentials "
            "gate the shortlist."
        ),
        function_focus=("sustainability", "commercial", "service-delivery"),
        timeline_hint="FY24 baseline → FY35 value-chain",
    ),
    StrategicTheme(
        id="proprietary-ai-tech-stack",
        headline="Proprietary AI stack ('the AI family') as competitive moat",
        summary=(
            "Home-grown assistants (Aria for helpdesk, Ella for engineering, "
            "Percy for planning) layered on Azure OpenAI + Fabric. Sold as a "
            "differentiator that lifts NPS and depresses agent cost per "
            "contract."
        ),
        function_focus=("tech", "service-delivery", "commercial"),
        timeline_hint="FY24 pilots → FY26 scaled",
    ),
    StrategicTheme(
        id="marlowe-and-inorganic-growth",
        headline="Marlowe FRA integration and bolt-on M&A cadence",
        summary=(
            "Absorb Marlowe's fire-risk-assessment book, replicate on next "
            "compliance-tech targets. Buy-and-build to broaden compliance-as-"
            "a-service revenue and defend margin against pure-IFM peers."
        ),
        function_focus=("commercial", "finance", "strategy", "sheq"),
        timeline_hint="FY25 close → FY27 synergies",
    ),
    StrategicTheme(
        id="public-sector-contract-cadence",
        headline="Public-sector re-tender cadence drives the P&L",
        summary=(
            "Home Office IRC, MoJ custody, GPA workplace services, Sellafield "
            "and AWE all recompete inside the plan window. Bid win-rate + "
            "mobilisation performance is the single biggest FY26–FY28 lever."
        ),
        function_focus=("commercial", "bid-and-mobilise", "service-delivery"),
        timeline_hint="FY26–FY28 recompetes",
    ),
)


def strategic_theme(theme_id: str) -> StrategicTheme | None:
    """Return the :class:StrategicTheme with the given id, or `None`."""
    for theme in STRATEGIC_THEMES:
        if theme.id == theme_id:
            return theme
    return None