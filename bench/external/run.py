"""Run an offline location/type comparison and an optional Linux throughput pilot."""

import argparse
import hashlib
import json
import os
import platform
import random
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TYPES = {
    "uri": {"URI", "Basic Auth Credentials", "database-credentials", "basic-auth"},
    "aws-bedrock": {"aws-amazon-bedrock-api-key-long-lived", "Amazon Bedrock API Key", "aws-bedrock-key"},
}


def score(labels, findings):
    """Count wrong types among detected locations, separately from false positives."""
    predicted = {}
    for path, line, rule in findings:
        predicted.setdefault((path, line), set()).add(rule)
    positive = {(x["file"], x["line"]): x["type"] for x in labels if x["type"] is not None}
    hits = positive.keys() & predicted.keys()
    wrong = sum(predicted[key].isdisjoint(TYPES.get(positive[key], ())) for key in hits)
    return len(hits), len(predicted.keys() - positive.keys()), len(positive.keys() - predicted.keys()), wrong


def thresholded_sentinel_findings(output):
    """Preserve a separate view for high-severity or high-confidence Sentinel hits."""
    return [
        (item["path"], item["line"], item["rule"].removeprefix("secret/"))
        for item in json.loads(output)["findings"]
        if item["confidence"] >= 0.8 or item["severity"] in {"HIGH", "CRITICAL"}
    ]


def ratios(tp, fp, fn):
    """Return undefined statistics as None when they have no denominator."""
    return (
        tp / (tp + fp) if tp + fp else None,
        tp / (tp + fn) if tp + fn else None,
        2 * tp / (2 * tp + fp + fn) if tp + fp + fn else None,
    )


def bootstrap(groups):
    """Resample fixture groups as clusters to keep correlated locations together."""
    rng = random.Random(3814)
    groups = list(groups)
    rows = [
        ratios(*(sum(column) for column in zip(*rng.choices(groups, k=len(groups)), strict=True)))
        for _ in range(2000)
    ]
    intervals = []
    for column in zip(*rows, strict=True):
        values = sorted(value for value in column if value is not None)
        intervals.append(
            [values[round(0.025 * (len(values) - 1))], values[round(0.975 * (len(values) - 1))]]
            if values
            else None
        )
    return intervals


def read_result(kind, output, report, corpus):
    """Retain only path, line and rule to keep raw scanner results out of reports."""
    if kind == "sentinel":
        response = json.loads(output)
        return [(f["path"], f["line"], f["rule"].removeprefix("secret/")) for f in response["findings"]]
    if kind == "gitleaks":
        response = json.loads(report.read_bytes()) or []
        return [
            (Path(r["File"]).relative_to(corpus).as_posix(), r["StartLine"], r["RuleID"]) for r in response
        ]
    if kind == "trufflehog":
        response = map(json.loads, output.splitlines())
        rows = []
        for row in response:
            metadata = row["SourceMetadata"]["Data"]["Filesystem"]
            rows.append(
                (Path(metadata["file"]).relative_to(corpus).as_posix(), metadata["line"], row["DetectorName"])
            )
        return rows
    response = json.loads(output)
    return [
        ((corpus.parent / path).relative_to(corpus).as_posix(), row["line_number"], row["type"])
        for path, entries in response["results"].items()
        for row in entries
    ]


def build_rss_launcher(directory):
    """Build a small native launcher so child RSS does not inherit the Python harness high-water floor."""
    path = directory / "child-rss"
    subprocess.run(
        ["cc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", str(ROOT / "child_rss.c"), "-o", str(path)],
        check=True,
    )
    return path


def invoke(command, directory, env, accepted):
    """Wrap each scanner in the native wait4 launcher and read its separate RSS result."""
    launcher = directory / "child-rss"
    if not launcher.exists() and shutil.which("cc"):
        build_rss_launcher(directory)
    wrapper = (
        [str(launcher)] if launcher.exists() else [sys.executable, "-S", str(ROOT / "child_rss_fallback.py")]
    )
    path = directory / "rss-kib"
    path.unlink(missing_ok=True)
    start = time.perf_counter()
    result = subprocess.run(
        [*wrapper, str(path), *command],
        cwd=directory,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=False,
        timeout=190,
    )
    elapsed = time.perf_counter() - start
    if result.returncode not in accepted:
        raise RuntimeError(f"{Path(command[0]).name} exited {result.returncode}")
    return result.stdout, elapsed, int(path.read_text()) / 1024


UPSTREAM_URI = "corpus/trufflehog/loopback.html"


def manifest(root=ROOT, *, allow_missing_reference=True):
    """Check local fixture hashes and enforce the external fixture hash at runtime."""
    for entry in (ROOT / "FROZEN.sha256").read_text().splitlines():
        digest, file = entry.split("  ", 1)
        item = root / file
        if file == UPSTREAM_URI and allow_missing_reference and not item.exists():
            continue
        if hashlib.sha256(item.read_bytes()).hexdigest() != digest:
            raise ValueError("External fixture hash mismatch")


def materialize_uri_fixture(source, destination):
    """Extract only the pinned test value in a temporary working directory."""
    match = re.search(rb"(?m)^\s*validPattern2\s*=\s*`([^\r\n`]+)`", source.read_bytes())
    if match is None:
        raise ValueError("TruffleHog reference fixture could not be extracted")
    destination.write_bytes(match.group(1) + b"\n")


def command_for(kind, binary, corpus, report):
    commands = {
        "sentinel": [
            binary,
            "-m",
            "sentinel",
            "scan",
            str(corpus),
            "--secrets-only",
            "--no-history",
            "--no-save",
            "--offline",
            "--format=json",
            "--quiet",
        ],
        "gitleaks": [
            binary,
            "dir",
            str(corpus),
            "--redact=100",
            "--no-banner",
            "--report-format=json",
            f"--report-path={report}",
            "--gitleaks-ignore-path=.",
        ],
        "trufflehog": [binary, "filesystem", "--no-verification", "--no-update", "--json", str(corpus)],
        "detect-secrets": [binary, "scan", "--all-files", "--no-verify", corpus.name],
    }
    return commands[kind]


def generate_tree(tree, count):
    """Create a deterministic benign traversal workload, separate from accuracy fixtures."""
    for index in range(count):
        folder = tree / f"group-{index // 1000:03d}"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"component_{index}.py").write_text(
            f"def component_{index}(value):\n    return value + {index}\n",
            encoding="utf-8",
        )


def sample(runs, workload, command, env, work, report, kind, accepted):
    measurements = []
    for index in range(runs):
        report.unlink(missing_ok=True)
        output, elapsed, rss = invoke(command, work, env, accepted)
        findings = read_result(kind, output, report, workload)
        if findings:
            raise ValueError("The benign timing workload unexpectedly emitted findings")
        measurements.append({"elapsed_s": elapsed, "peak_rss_mib": rss, "run": index + 1})
    return measurements


def measure(args):
    manifest()
    corpus = ROOT / "corpus"
    labels = json.loads((ROOT / "labels.json").read_text())
    tools = {
        "sentinel": sys.executable,
        "gitleaks": args.gitleaks,
        "trufflehog": args.trufflehog,
        "detect-secrets": args.detect_secrets,
    }
    rows = []
    with tempfile.TemporaryDirectory(prefix="sentinel-external-") as directory:
        work = Path(directory)
        corpus = Path(shutil.copytree(corpus, work / "corpus"))
        shutil.copyfile(ROOT / "labels.json", work / "labels.json")
        materialize_uri_fixture(args.trufflehog_fixture, work / UPSTREAM_URI)
        manifest(work, allow_missing_reference=False)
        env = {k: v for k, v in os.environ.items() if not k.startswith(("GITLEAKS_", "TRUFFLEHOG_"))}
        env.update(XDG_CONFIG_HOME=str(work), XDG_STATE_HOME=str(work))
        settings = work / "sentinel/config.json"
        settings.parent.mkdir()
        settings.write_text(json.dumps({"max_files": max(20000, args.files + args.files // 1000 + 100)}))
        tree = work / "timing"
        if args.files:
            generate_tree(tree, args.files)
        report = work / "gitleaks.json"
        for kind, binary in tools.items():
            report.unlink(missing_ok=True)
            accepted = (0, 1) if kind in ("sentinel", "gitleaks") else (0,)
            command = command_for(kind, binary, corpus, report)
            output, _, _ = invoke(command, work, env, accepted)
            predictions = read_result(kind, output, report, corpus)
            thresholded = thresholded_sentinel_findings(output) if kind == "sentinel" else None
            if kind == "sentinel":
                version_command = [binary, "-m", "sentinel", "version"]
            else:
                version_command = [binary, "version" if kind == "gitleaks" else "--version"]
            version = subprocess.check_output(version_command, text=True, stderr=subprocess.STDOUT).strip()
            tp, fp, fn, wrong = score(labels, predictions)
            groups = sorted({item["file"].split("/")[0] for item in labels})
            counts = [
                score(
                    [x for x in labels if x["file"].startswith(group + "/")],
                    [x for x in predictions if x[0].startswith(group + "/")],
                )[:3]
                for group in groups
            ]
            perf = []
            if args.files:
                perf = sample(
                    args.runs,
                    tree,
                    command_for(kind, binary, tree, report),
                    env,
                    work,
                    report,
                    kind,
                    accepted,
                )
            rows.append(
                {
                    "tool": kind,
                    "version": version,
                    "tp": tp,
                    "fp": fp,
                    "fn": fn,
                    "wrong_type": wrong,
                    "precision": ratios(tp, fp, fn)[0],
                    "recall": ratios(tp, fp, fn)[1],
                    "f1": ratios(tp, fp, fn)[2],
                    "negative_fp_per_1000": (
                        len(
                            {(path, line) for path, line, _ in predictions}
                            & {(item["file"], item["line"]) for item in labels if item["type"] is None}
                        )
                        * 1000
                        / sum(x["type"] is None for x in labels)
                    ),
                    "group_counts": dict(zip(groups, counts, strict=True)),
                    "cluster_ci": bootstrap(counts),
                    "runs": perf,
                    "threshold_counts": (
                        dict(zip(("tp", "fp", "fn", "wrong_type"), score(labels, thresholded), strict=True))
                        if thresholded is not None
                        else None
                    ),
                }
            )
    return {
        "platform": platform.platform(),
        "rss_method": "native wait4" if shutil.which("cc") else "isolated Python wait4",
        "python": platform.python_version(),
        "files": args.files,
        "tools": rows,
    }


def render(data):
    """Render all reported numbers directly from the recorded results."""
    sections = [
        "# External fixture pilot (DEV rerun)",
        f"Python {data['python']} on {data['platform']}.",
        "| Tool | Version | TP | FP | FN | Wrong type among TP | Precision | Recall | F1 | FP / 1,000 negative lines |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    def metric(value):
        return "—" if value is None else f"{value:.4f}"

    for row in data["tools"]:
        fields = ("tool", "version", "tp", "fp", "fn", "wrong_type")
        stats = ("precision", "recall", "f1", "negative_fp_per_1000")
        sections.append(
            "| "
            + " | ".join([*(str(row[key]) for key in fields), *(metric(row[key]) for key in stats)])
            + " |"
        )
    sections.extend(
        [
            "",
            f"## Runtime on {data['files']:,} benign files",
            "",
            "| Tool | Runs | First run, s | Subsequent median, s | Subsequent range, s | Peak RSS, MiB |",
            "| --- | ---: | ---: | ---: | --- | ---: |",
        ]
    )
    for row in data["tools"]:
        if row["runs"]:
            first, *rest = [x["elapsed_s"] for x in row["runs"]]
            samples = rest or [first]
            peak = max(x["peak_rss_mib"] for x in row["runs"])
            sections.append(
                f"| {row['tool']} | {len(row['runs'])} | {first:.3f} | "
                f"{statistics.median(samples):.3f} | {min(samples):.3f}–{max(samples):.3f} | {peak:.1f} |"
            )
    sections.extend(
        [
            "",
            "First run starts a new scanner process. OS caches were not flushed. Every run starts "
            "a new process, and subsequent runs can reuse filesystem cache. The first-run results are "
            "not equivalent to a controlled cold-cache trial.",
            "",
            "Bootstrap intervals by upstream fixture group are in the JSON. With just two groups they "
            "are exploratory and cannot establish real-repository accuracy or agreement between reviewers.",
        ]
    )
    for row in data["tools"]:
        filtered = row.get("threshold_counts")
        if filtered is not None:
            stats = ratios(filtered["tp"], filtered["fp"], filtered["fn"])
            sections.extend(
                [
                    "",
                    "## Sentinel threshold: confidence >= 0.8 or severity HIGH / CRITICAL",
                    "",
                    f"TP {filtered['tp']}, FP {filtered['fp']}, FN {filtered['fn']}. "
                    f"Precision {metric(stats[0])}, recall {metric(stats[1])}, F1 {metric(stats[2])}. "
                    "Other tools do not have comparable scores in this adapter.",
                ]
            )
    return "\n".join(sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--gitleaks", default="gitleaks")
    parser.add_argument("--trufflehog", default="trufflehog")
    parser.add_argument(
        "--trufflehog-fixture",
        required=True,
        type=Path,
        help="Local uri_test.go from the pinned upstream commit in PROVENANCE.md",
    )
    parser.add_argument("--detect-secrets", default="detect-secrets")
    parser.add_argument("--files", type=int, choices=(0, 50000), default=50000)
    parser.add_argument("--runs", type=int, default=10)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("runs must be positive")
    result = measure(args)
    args.output.mkdir(exist_ok=True, parents=True)
    (args.output / "external-pilot.json").write_text(json.dumps(result, indent=2) + "\n")
    (args.output / "external-pilot.md").write_text(render(result))


if __name__ == "__main__":
    main()
