from sentinel.models import Report

WEIGHTS = {"CRITICAL": 85, "HIGH": 55, "MEDIUM": 20, "LOW": 4, "INFO": 0}


def assess(report: Report) -> None:
    by_rule: dict[str, float] = {}
    for finding in report.findings:
        weight = WEIGHTS[finding.severity]
        by_rule[finding.rule] = max(weight, by_rule.get(finding.rule, 0))
    report.score = max(0, 100 - round(sum(by_rule.values())))
    if report.incomplete:
        report.score = min(50, report.score)
    report.score_explanation = (
        "Subtract the maximum severity weight per rule from 100, with a floor of zero. "
        "Weights: CRITICAL=85, HIGH=55, MEDIUM=20, LOW=4, INFO=0. "
        "Incomplete scans are capped at 50. The score is a triage heuristic."
    )
