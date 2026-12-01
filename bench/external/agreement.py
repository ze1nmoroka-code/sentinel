"""Compute Cohen's kappa only for paired completed independent annotations."""

import argparse
import json
from collections import Counter
from pathlib import Path


def kappa(left, right, *, minimum=100):
    if left["reviewer"] == right["reviewer"] or not left["reviewer"] or not right["reviewer"]:
        raise ValueError("Two different nonempty reviewer identifiers are required")
    first, second = left["labels"], right["labels"]
    if first.keys() != second.keys() or len(first) < minimum:
        raise ValueError(f"Reviewers must label the same set of at least {minimum} locations")
    if any(
        value not in {"positive", "negative", "uncertain"} for value in [*first.values(), *second.values()]
    ):
        raise ValueError("Unknown or missing label")
    total = len(first)
    actual = sum(first[key] == second[key] for key in first) / total
    counts_left, counts_right = Counter(first.values()), Counter(second.values())
    chance = sum(counts_left[label] * counts_right[label] for label in counts_left) / (total * total)
    return {
        "paired": total,
        "observed_agreement": actual,
        "expected_agreement": chance,
        "cohens_kappa": (actual - chance) / (1 - chance) if chance < 1 else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path)
    parser.add_argument("second", type=Path)
    args = parser.parse_args()
    print(
        json.dumps(kappa(json.loads(args.first.read_text()), json.loads(args.second.read_text())), indent=2)
    )


if __name__ == "__main__":
    main()
