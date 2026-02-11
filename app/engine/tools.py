"""Simulation tools available to NPCs during the simulation.

These are mock/simplified versions that demonstrate the concept.
In production, they would connect to real data sources.
"""

from __future__ import annotations


def kpi_calculator(metric: str, assumptions: dict | None = None) -> dict:
    """Calculate and return KPI projections.

    Args:
        metric: The KPI to calculate (e.g., "adoption_rate", "roi", "training_completion").
        assumptions: Optional dict of assumptions (e.g., {"headcount": 5000, "timeline_months": 6}).
    """
    assumptions = assumptions or {}
    headcount = assumptions.get("headcount", 5000)
    timeline = assumptions.get("timeline_months", 6)

    projections = {
        "adoption_rate": {
            "metric": "Adoption Rate",
            "projected_value": "72% at 6 months, 89% at 12 months",
            "benchmark": "Industry average: 60-70% at 6 months",
            "assumptions_used": {
                "headcount": headcount,
                "timeline_months": timeline,
                "rollout": "phased by brand",
            },
            "note": "DRAFT — confirm assumptions before finalizing.",
        },
        "roi": {
            "metric": "Return on Investment",
            "projected_value": f"Estimated 2.3x ROI over {timeline} months",
            "cost_estimate": f"~${headcount * 150:,} total program cost",
            "benchmark": "Industry average: 1.5-2.0x ROI for L&D programs",
            "assumptions_used": assumptions,
            "note": "DRAFT — confirm assumptions before finalizing.",
        },
        "training_completion": {
            "metric": "Training Completion Rate",
            "projected_value": "85% completion within first quarter",
            "risk_factor": "Historically drops 15% without manager reinforcement",
            "assumptions_used": {"headcount": headcount},
            "note": "DRAFT — confirm assumptions before finalizing.",
        },
    }

    result = projections.get(metric, {
        "metric": metric,
        "projected_value": "Insufficient data — please specify assumptions.",
        "note": "DRAFT — this is a placeholder projection.",
    })
    return result


def ab_simulator(strategy_a: str, strategy_b: str) -> dict:
    """Compare two rollout strategies and return a mock comparison."""
    return {
        "comparison": {
            "strategy_a": {
                "name": strategy_a,
                "projected_adoption": "68%",
                "time_to_full_rollout": "9 months",
                "risk_level": "Medium",
                "strength": "Better brand customization",
                "weakness": "Slower overall deployment",
            },
            "strategy_b": {
                "name": strategy_b,
                "projected_adoption": "74%",
                "time_to_full_rollout": "6 months",
                "risk_level": "Medium-High",
                "strength": "Faster deployment, economies of scale",
                "weakness": "Risk of cultural dilution",
            },
        },
        "recommendation": "Consider a hybrid approach — start with Strategy A for flagship brands, then scale with Strategy B for smaller brands.",
        "note": "DRAFT — these are simulated projections. Confirm with regional data.",
    }


def prompt_library(category: str) -> dict:
    """Return executive-friendly communication templates."""
    templates = {
        "executive_update": {
            "headline": "[Brand/Region] Competency Framework Progress Update — [Date]",
            "structure": [
                "1. Key Metrics This Period (2-3 bullets)",
                "2. Progress vs. Plan (on-track / at-risk / blocked)",
                "3. Decisions Required from Leadership",
                "4. Next Steps & Timeline",
            ],
            "disclaimer": "This is a draft output. Please verify all data points before distribution.",
        },
        "stakeholder_email": {
            "headline": "Competency Framework: Update for [Stakeholder Name]",
            "structure": [
                "Opening: Reference previous conversation/agreement",
                "Body: 2-3 key updates with supporting data",
                "Ask: Specific action or decision needed",
                "Timeline: Clear deadline",
            ],
            "disclaimer": "This is a draft. Confirm tone and data before sending.",
        },
        "rollout_announcement": {
            "headline": "Introducing [Framework Name] — What It Means for [Brand/Team]",
            "structure": [
                "Why: Strategic context (1-2 sentences)",
                "What: What's changing (bullet points)",
                "How: Rollout timeline and support",
                "Who: Points of contact",
            ],
            "disclaimer": "Draft template — customize for each brand's communication style.",
        },
    }
    return templates.get(category, {
        "message": f"No template found for category '{category}'.",
        "available": list(templates.keys()),
    })


def portfolio_export(plan_summary: str, kpis: str, next_steps: str) -> dict:
    """Generate a portfolio pack (plan + exec update) for export."""
    return {
        "portfolio_pack": {
            "title": "Competency Framework — Executive Portfolio Pack",
            "sections": {
                "plan_summary": plan_summary or "[Plan summary not yet provided]",
                "key_metrics": kpis or "[KPIs not yet defined]",
                "next_steps": next_steps or "[Next steps not yet defined]",
            },
            "generated_at": "2026-02-11",
            "status": "DRAFT",
        },
        "disclaimer": "This is a draft export. All content should be verified before distribution.",
    }
