"""Render the third study's comparisons directly from the measured CSV files."""

import csv

from run import table
from summarize import BENCH, RESULTS

METRICS = (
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


def totals(stem, mode):
    with (RESULTS / f"{stem}.csv").open(newline="") as stream:
        return [
            (row["tool"], *(row[metric] for metric in METRICS))
            for row in csv.DictReader(stream)
            if row["scope"] == "all" and row["type"] == "TOTAL" and row["matching"] == mode
        ]


def main():
    final = (RESULTS / "V3-FINAL-test.md").read_text()
    runtime = final.split("## Whole split runtime\n\n", 1)[1].split("\n\n", 1)[0]
    sections = [
        "# Sentinel third study",
        "The new frozen TEST was generated before detector changes. It uses seeds 9101–9105. "
        "The scanner was developed using the corresponding DEV split. Previous results and their manifest "
        "remain available for the preceding study.",
        "## DEV comparison before and after detector changes",
        table(
            ("Revision", "Tool", *METRICS),
            [
                (name, *row)
                for name, stem in (("Before", "V3-BEFORE-dev"), ("After", "V3-FINAL-dev"))
                for row in totals(stem, "strict")
            ],
        ),
    ]
    for mode, title in (
        ("strict", "Strict matching"),
        ("loose", "Loose matching"),
        ("shared-strict", "Strict matching on shared types"),
    ):
        sections.extend([f"## TEST · {title}", table(("Tool", *METRICS), totals("V3-FINAL-test", mode))])
    sections.extend(
        [
            "## TEST · Median runtime in seconds",
            runtime,
            "The negative-line rate uses only annotated negative lines. Total FP can also include "
            "duplicates or wrong-type matches at positive locations. The comparison measures selected synthetic "
            "formats and contexts. It does not test live validation, evasion resistance, real repository coverage "
            "or security features outside secret scanning.",
            "See [full TEST results](results/V3-FINAL-test.md), [TEST errors](results/ERRORS-V3-FINAL-test.md) "
            "and [limitations](LIMITATIONS.md).",
        ]
    )
    (BENCH / "SUMMARY-v3.md").write_text("\n\n".join(sections) + "\n")


if __name__ == "__main__":
    main()
