"""Prepare a blind DEV adjudication pool from the pinned candidate wheels."""

import argparse
import csv
import hashlib
import json
import os
import random
import sys
import tempfile
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

from bench.external.admit_wheels import sampling_rows
from bench.external.run import command_for, invoke, read_result

SEED = 70129


def write_blind_rows(destination, scanner_locations, sampled_locations):
    """Export only deduplicated coordinates, in a fixed shuffled order."""
    positions = set(sampled_locations)
    for locations in scanner_locations.values():
        positions.update(locations)
    shuffled = sorted(positions)
    random.Random(SEED).shuffle(shuffled)
    with destination.open("x", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(("id", "path", "line", "label", "type", "note"))
        for number, (file, line) in enumerate(shuffled, 1):
            writer.writerow((f"P{number:05d}", file, line, "", "", ""))


def write_second_review(first, second):
    """Choose a fixed paired sample without exposing the first reviewer's decisions."""
    with first.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        header = reader.fieldnames
    selected = random.Random(SEED + 1).sample(rows, 100)
    with second.open("x", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=header)
        writer.writeheader()
        for row in selected:
            writer.writerow({**row, "label": "", "type": "", "note": ""})


def stage(groups, wheels, dest):
    """Reconstruct the admitted corpus only from exact, hash-checked wheel files."""
    lengths = {}
    for group in groups:
        name = group["distribution"]
        if not name or not name.replace("-", "").replace("_", "").isalnum():
            raise ValueError("Invalid distribution group")
        archive = wheels / group["wheel"]
        if archive.parent != wheels or hashlib.sha256(archive.read_bytes()).hexdigest() != group["sha256"]:
            raise ValueError("Missing or modified wheel")
        with ZipFile(archive) as package:
            for row in group["files"]:
                path = PurePosixPath(row["path"])
                if path.is_absolute() or ".." in path.parts or "\\" in row["path"]:
                    raise ValueError("Invalid admitted member path")
                data = package.read(row["path"])
                if hashlib.sha256(data).hexdigest() != row["sha256"]:
                    raise ValueError("Admitted member hash mismatch")
                target = dest / name / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                lengths[f"{name}/{path}"] = row["lines"]
    return lengths


def collect(work, corpus, lengths, tools):
    """Discard raw scanner output after converting it to admitted line coordinates."""
    locations = {}
    summaries = {}
    env = {key: val for key, val in os.environ.items() if not key.startswith(("GITLEAKS_", "TRUFFLEHOG_"))}
    env.update(XDG_CONFIG_HOME=str(work), XDG_STATE_HOME=str(work))
    report = work / "gitleaks.json"
    for kind, executable in tools.items():
        yielded = command_for(kind, executable, corpus, report)
        accepted = (0, 1) if kind in {"sentinel", "gitleaks"} else (0,)
        output, elapsed, memory = invoke(yielded, work, env, accepted)
        try:
            findings = read_result(kind, output, report, corpus)
        finally:
            report.unlink(missing_ok=True)
        lines = {(file, line) for file, line, _ in findings if file in lengths and 1 <= line <= lengths[file]}
        locations[kind] = lines
        summaries[kind] = {
            "valid_locations": len(lines),
            "unmappable_matches": sum(
                file not in lengths or not 1 <= line <= lengths[file] for file, line, _ in findings
            ),
            "single_run_seconds": round(elapsed, 4),
            "peak_rss_mib": round(memory, 2),
        }
    return locations, summaries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheels", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--inventory", type=Path, default=Path("bench/results/external-candidates.json"))
    parser.add_argument("--gitleaks", default="gitleaks")
    parser.add_argument("--trufflehog", default="trufflehog")
    parser.add_argument("--detect-secrets", default="detect-secrets")
    args = parser.parse_args()
    groups = json.loads(args.inventory.read_text())["groups"]
    with tempfile.TemporaryDirectory(prefix="sentinel-review-") as temp:
        work = Path(temp)
        corpus = work / "corpus"
        lengths = stage(groups, args.wheels, corpus)
        sample = sampling_rows(groups, 1000, SEED)
        sampled = [(f"{row['distribution']}/{row['file']}", row["line"]) for row in sample]
        drivers = {
            "sentinel": sys.executable,
            "gitleaks": args.gitleaks,
            "trufflehog": args.trufflehog,
            "detect-secrets": args.detect_secrets,
        }
        findings, summary = collect(work, corpus, lengths, drivers)
    args.output.mkdir(parents=True, exist_ok=False)
    write_blind_rows(args.output / "adjudication.csv", findings, sampled)
    write_second_review(args.output / "adjudication.csv", args.output / "adjudication-second.csv")
    pooled = set().union(*findings.values())
    # Scanner membership is deliberately absent from the review packet.
    membership = {
        "scanner_locations": {kind: sorted(positions) for kind, positions in findings.items()},
        "random_sample": sorted(sampled),
    }
    fd = os.open(args.output / "coordinator-only.json", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        json.dump(membership, stream, indent=2)
    stats = {
        "groups": len(groups),
        "files": len(lengths),
        "lines": sum(lengths.values()),
        "pooled_locations": len(pooled),
        "sample_locations": len(sampled),
        "rows_for_review": len(pooled.union(sampled)),
        "scanners": summary,
    }
    (args.output / "pool-summary.json").write_text(json.dumps(stats, indent=2) + "\n")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
