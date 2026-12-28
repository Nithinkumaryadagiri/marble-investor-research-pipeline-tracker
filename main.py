"""Investor research and outreach pipeline tracker."""
from dataclasses import dataclass
from datetime import date, timedelta

STAGES = ["research", "qualified", "intro_requested", "meeting", "diligence", "term_sheet", "closed", "passed"]

@dataclass
class Investor:
    name: str
    focus: str
    stage: str
    geography: str
    check_eur: int
    warm_intro: bool
    pipeline_stage: str
    last_touch_days: int

def fit_score(inv, target_focus="climate", target_stage="pre_seed", target_geo="europe", target_check=500000):
    score = 0
    if inv.focus == target_focus: score += 35
    if inv.stage == target_stage: score += 25
    if inv.geography == target_geo: score += 15
    if 0.5 * target_check <= inv.check_eur <= 2.0 * target_check: score += 15
    if inv.warm_intro: score += 10
    return score

def follow_up_due(inv, threshold_days=7):
    return inv.pipeline_stage not in ("closed", "passed") and inv.last_touch_days >= threshold_days

def pipeline_summary(investors):
    summary = {stage: 0 for stage in STAGES}
    for inv in investors:
        if inv.pipeline_stage in summary:
            summary[inv.pipeline_stage] += 1
    return summary

def ranked_outreach(investors):
    active = [i for i in investors if i.pipeline_stage not in ("closed", "passed")]
    return sorted(active, key=lambda i: (-fit_score(i), -i.last_touch_days, i.name))

def demo():
    investors = [
        Investor("Alpha Climate Fund", "climate", "pre_seed", "europe", 500000, True, "qualified", 9),
        Investor("Beta Ventures", "fintech", "seed", "europe", 1000000, False, "research", 2),
        Investor("Gamma Impact", "climate", "pre_seed", "europe", 750000, False, "meeting", 12),
        Investor("Delta Capital", "climate", "seed", "north_america", 2000000, True, "diligence", 4),
    ]
    print("Investor research pipeline")
    for inv in ranked_outreach(investors):
        print(f"{inv.name}: fit {fit_score(inv)}/100, stage {inv.pipeline_stage}, follow up due {follow_up_due(inv)}")
    print("Pipeline summary:", pipeline_summary(investors))
    print("Next follow up date example:", date(2026, 12, 28) + timedelta(days=7))

if __name__ == "__main__":
    demo()
