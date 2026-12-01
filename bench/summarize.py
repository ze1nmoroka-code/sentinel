"""Render research notes and headline tables from runner-generated CSV files."""

import csv
from pathlib import Path

from run import table

BENCH = Path(__file__).resolve().parent
RESULTS = BENCH / "results"


def strict_rows(path):
    """Use aggregate strict results for the primary comparisons."""
    with path.open(newline="") as stream:
        return [
            row for row in csv.DictReader(stream) if row["scope"] == "all" and row["matching"] == "strict"
        ]


def sentinel_total(path):
    return next(row for row in strict_rows(path) if row["tool"] == "Sentinel" and row["type"] == "TOTAL")


def dev_log():
    stages = [
        ("Baseline", RESULTS / "BASELINE-dev.csv", "Original scanner, before detector changes."),
        ("2.1", RESULTS / "dev-steps/2.1-dev.csv", "Slack, SendGrid, npm and PyPI provider formats."),
        ("2.2", RESULTS / "dev-steps/2.2-dev.csv", "Field-aware hex detection."),
        ("2.3", RESULTS / "dev-steps/2.3-dev.csv", "Passphrases in password and secret fields."),
        ("2.4", RESULTS / "dev-steps/2.4-dev.csv", "Mixed-class passwords below the entropy threshold."),
        (
            "2.5",
            RESULTS / "dev-steps/2.5-dev.csv",
            "Shell, Docker, Compose and Kubernetes plaintext handling.",
        ),
        (
            "2.6",
            RESULTS / "dev-steps/2.6-dev.csv",
            "Spaced configuration values. Dedicated tests improved coverage; the corpus metrics stayed the same.",
        ),
        (
            "2.7 trial",
            RESULTS / "dev-steps/2.7-dev.csv",
            "Applied a shared boundary to GitHub too. DEV metrics fell and the GitHub assertion failed.",
        ),
        (
            "2.7 kept",
            RESULTS / "dev-steps/2.7b-dev.csv",
            "Kept the URL-safe boundary on formats that allow hyphens. Retained GitHub's original alphabet and boundary.",
        ),
        (
            "Final DEV",
            RESULTS / "FINAL-dev.csv",
            "Full three-configuration comparison before the final TEST run.",
        ),
    ]
    metrics = ("TP", "FP", "FN", "Precision", "Recall", "F1")
    rows = []
    previous = None
    for label, path, note in stages:
        stats = sentinel_total(path)
        change = "—" if previous is None else f"{int(stats['TP']) - previous:+d}"
        previous = int(stats["TP"])
        rows.append((label, *(stats[key] for key in metrics), change, note))
    text = [
        "# DEV log",
        "Five fixed DEV seeds. Intermediate stages used one Sentinel invocation for decision totals. "
        "Baseline and Final DEV used ten invocations per reported tool. TEST errors were unavailable during tuning.",
        table(("Step", *metrics, "ΔTP from previous row", "Change"), rows),
        "The initial baseline used an incomplete Google Cloud rule mapping. Its reports remain under "
        "`results/superseded-taxonomy/`. The corrected baseline used the same corpus and the original scanner "
        "revision, after verifying the pinned rule ID. No TEST error report was produced for either baseline.",
        "The 2.7 audit left some fine-grained GitHub shapes and low-entropy literals outside password context. "
        "The former includes a generator alphabet mismatch. The latter remains an intentional heuristic limit.",
    ]
    (BENCH / "DEV_LOG.md").write_text("\n\n".join(text) + "\n")


def test_summary():
    rows = strict_rows(RESULTS / "FINAL-test.csv")
    total = [r for r in rows if r["type"] == "TOTAL"]
    metrics = (
        "TP",
        "FP",
        "FN",
        "Precision",
        "P Wilson 95%",
        "Recall",
        "R Wilson 95%",
        "F1",
        "FP per 1000 negative lines",
    )
    sentinel = {r["type"]: r for r in rows if r["tool"] == "Sentinel"}
    lower = []
    for r in rows:
        own = sentinel.get(r["type"])
        if r["tool"] == "Sentinel" or not own or r["type"].startswith("rule:"):
            continue
        if r["Recall"] != "—" and own["Recall"] != "—" and float(r["Recall"]) > float(own["Recall"]):
            lower.append((r["type"], r["tool"], own["Recall"], r["Recall"]))
    runtime_report = (RESULTS / "FINAL-test.md").read_text()
    runtime = runtime_report.split("## Whole split runtime\n\n", 1)[1].split("\n\n", 1)[0]
    text = [
        "# Final TEST comparison",
        "Frozen synthetic TEST seeds 9001–9005. Primary type-compatible one-to-one matching. "
        "The full report contains loose, shared-type, per-seed and per-type results.",
        table(("Tool", *metrics), [(r["tool"], *(r[key] for key in metrics)) for r in total]),
        "## Median runtime over ten whole-split runs",
        runtime,
        "## Categories where another configuration had higher recall",
        table(("Type", "Configuration", "Sentinel recall", "Other recall"), lower)
        if lower
        else "Neither Gitleaks configuration had higher recall in a comparable category on this TEST run.",
        "Sentinel adds provider formats and literal contexts, treats the requested history depth as normal "
        "scope, and preserves the redaction and partial-report behavior. The corpus does not exercise live "
        "validation, obfuscation, Base64-split tokens or history accuracy. The generator's simplified formats "
        "and the line-based matching constrain the comparison.",
        "See [FINAL-test.md](results/FINAL-test.md), [ERRORS-test.md](results/ERRORS-test.md) and "
        "[LIMITATIONS.md](LIMITATIONS.md).",
    ]
    (BENCH / "SUMMARY.md").write_text("\n\n".join(text) + "\n")


if __name__ == "__main__":
    dev_log()
    test_summary()
