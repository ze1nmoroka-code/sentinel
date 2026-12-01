"""Measure strict and loose matching against a frozen synthetic corpus."""

import argparse
import csv
import hashlib
import json
import math
import os
import platform
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from pathlib import Path

BENCH = Path(__file__).resolve().parent
HEADER = (
    "scope",
    "tool",
    "matching",
    "type",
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
PROVIDERS_ADDED = {"slack", "sendgrid", "npm", "pypi"}


def match(labels, predictions, allowed, loose=False):
    """Match each finding at most once, preferring type compatibility even in loose mode."""
    truth, hits = defaultdict(list), defaultdict(list)
    for file, line, kind in labels:
        truth[file, line].append(kind)
    for file, line, rule in predictions:
        hits[file, line].append(rule)
    tp, fp, fn = Counter(), Counter(), Counter()
    errors = []
    for location in sorted(truth.keys() | hits.keys()):
        expected = sorted(truth[location], key=lambda kind: (len(allowed.get(kind, ())), kind))
        observed = sorted(hits[location])
        owners = {}

        def pair(index, visited, compatible):
            for position, rule in enumerate(observed):
                if position in visited or compatible and rule not in allowed.get(expected[index], ()):
                    continue
                visited.add(position)
                if position not in owners or pair(owners[position], visited, compatible):
                    owners[position] = index
                    return True
            return False

        for index in range(len(expected)):
            pair(index, set(), True)
        if loose:
            remaining = sorted(set(range(len(expected))) - set(owners.values()))
            free = sorted(set(range(len(observed))) - owners.keys())
            owners.update(zip(free, remaining, strict=False))
        for index, kind in enumerate(expected):
            if index in owners.values():
                tp[kind] += 1
            else:
                fn[kind] += 1
                errors.append(("FN", *location, kind))
        for index, rule in enumerate(observed):
            if index not in owners:
                kinds = [kind for kind, rules in allowed.items() if rule in rules]
                kind = kinds[0] if len(kinds) == 1 else f"rule:{rule}"
                fp[kind] += 1
                errors.append(("FP", *location, kind))
    return tp, fp, fn, errors


def proportion(success, total):
    """Wilson score interval with a standard-normal 95% critical value."""
    if not total:
        return "—", "—"
    p = success / total
    z = 1.959963984540054
    denominator = 1 + z * z / total
    center = (p + z * z / (2 * total)) / denominator
    radius = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total**2)) / denominator
    return f"{p:.4f}", f"[{max(0, center - radius):.4f}, {min(1, center + radius):.4f}]"


def row(scope, tool, mode, kind, tp, fp, fn, negatives):
    precision, p_ci = proportion(tp, tp + fp)
    recall, r_ci = proportion(tp, tp + fn)
    f1 = f"{2 * tp / (2 * tp + fp + fn):.4f}" if 2 * tp + fp + fn else "—"
    rate = f"{1000 * fp / negatives:.2f}" if negatives is not None and negatives else "—"
    return scope, tool, mode, kind, tp, fp, fn, precision, p_ci, recall, r_ci, f1, rate


def table(header, rows):
    return "\n".join(
        ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
        + ["| " + " | ".join(map(str, item)) + " |" for item in rows]
    )


def capture(command, load, runs, cwd, env):
    durations = []
    first = None
    for _ in range(runs):
        start = time.perf_counter()
        proc = subprocess.run(command, cwd=cwd, env=env, capture_output=True, timeout=90, check=False)
        durations.append(time.perf_counter() - start)
        if proc.returncode not in (0, 1):
            raise RuntimeError(f"{Path(command[0]).name} exited with {proc.returncode}")
        result = Counter(load(proc))
        if first is not None and result != first:
            raise RuntimeError("Scanner returned inconsistent findings between runs")
        first = result
    return list(first.elements()), statistics.median(durations)


def scan_tools(args, work, data):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GITLEAKS_")}
    env.update(XDG_CONFIG_HOME=str(work), XDG_STATE_HOME=str(work))
    if args.sentinel_src:
        env["PYTHONPATH"] = str(args.sentinel_src.resolve())
    sentinel = [
        sys.executable,
        "-m",
        "sentinel",
        "scan",
        str(data),
        "--no-save",
        "--offline",
        "--secrets-only",
        "--no-history",
        "--quiet",
        "--format=json",
    ]
    yield (
        "Sentinel",
        capture(
            sentinel,
            lambda p: [
                (f["path"], f["line"], f["rule"].removeprefix("secret/"))
                for f in json.loads(p.stdout)["findings"]
            ],
            args.runs,
            work,
            env,
        ),
    )
    if args.sentinel_only:
        return
    binary = shutil.which(args.gitleaks)
    if not binary:
        return
    version = subprocess.check_output([binary, "version"], text=True, timeout=10).strip()
    if version.removeprefix("v") != args.gitleaks_version:
        return
    dest = work / "gitleaks.json"
    command = [
        binary,
        "dir",
        str(data),
        "--redact=100",
        "--no-banner",
        "--report-format=json",
        f"--report-path={dest}",
        "--gitleaks-ignore-path=.",
    ]

    def load(_proc):
        findings = json.loads(dest.read_text()) or []
        dest.unlink()
        return [(Path(f["File"]).relative_to(data).as_posix(), f["StartLine"], f["RuleID"]) for f in findings]

    yield "Gitleaks default", capture(command, load, args.runs, work, env)
    if not args.baseline:
        yield (
            "Gitleaks extra",
            capture(command + [f"--config={BENCH / 'gitleaks-extra.toml'}"], load, args.runs, work, env),
        )


def evaluate(args, corpora, results):
    taxonomy = json.loads((BENCH / "taxonomy.json").read_text())

    def mapping(tool):
        if tool == "Sentinel":
            return {
                kind: entry["sentinel"] if not args.baseline or kind not in PROVIDERS_ADDED else []
                for kind, entry in taxonomy.items()
            }
        return {
            kind: entry["gitleaks"] + (entry.get("extra", []) if tool.endswith("extra") else [])
            for kind, entry in taxonomy.items()
        }

    common = {
        kind for kind, rules in mapping("Sentinel").items() if rules and mapping("Gitleaks default")[kind]
    }
    contexts = {
        f"{seed}/{path}": context for seed, c in corpora.items() for path, context in c["contexts"].items()
    }
    negative = {
        (f"{seed}/{item['file']}", item["line"])
        for seed, corpus in corpora.items()
        for item in corpus["negative_lines"]
    }
    rows, error_rows, unsupported = [], [], []
    for tool, (all_predictions, _seconds) in results.items():
        allowed = mapping(tool)
        unsupported.extend((tool, kind) for kind, rules in allowed.items() if not rules)
        for scope in ["all", *corpora]:
            seeds = corpora if scope == "all" else [scope]
            labels = [
                (f"{seed}/{item['file']}", item["line"], item["type"])
                for seed in seeds
                for item in corpora[seed]["items"]
            ]
            predictions = [hit for hit in all_predictions if hit[0].split("/", 1)[0] in seeds]
            n_negative = sum(path.split("/", 1)[0] in seeds for path, _line in negative)
            shared_rules = {rule for kind in common for rule in allowed[kind]}
            # Exclude locations labelled solely as another type in the shared-format analysis.
            shared_labels = [label for label in labels if label[2] in common]
            excluded = {label[:2] for label in labels} - {label[:2] for label in shared_labels}
            shared_hits = [hit for hit in predictions if hit[2] in shared_rules and hit[:2] not in excluded]
            for mode, scoped_labels, scoped_hits in (
                ("strict", labels, predictions),
                ("loose", labels, predictions),
                ("shared-strict", shared_labels, shared_hits),
            ):
                mode_mapping = (
                    {kind: allowed[kind] for kind in common} if mode == "shared-strict" else allowed
                )
                tp, fp, fn, errors = match(scoped_labels, scoped_hits, mode_mapping, loose=mode == "loose")
                negative_fps = sum(
                    kind == "FP" and (file, line) in negative for kind, file, line, _ in errors
                )
                total = row(
                    scope, tool, mode, "TOTAL", sum(tp.values()), sum(fp.values()), sum(fn.values()), None
                )
                rate = f"{1000 * negative_fps / n_negative:.2f}" if n_negative else "—"
                rows.append((*total[:-1], rate))
                for kind in sorted(tp.keys() | fp.keys() | fn.keys()):
                    rows.append(row(scope, tool, mode, kind, tp[kind], fp[kind], fn[kind], None))
                if scope == "all" and mode == "strict":
                    error_rows.extend(
                        (tool, outcome, file, line, kind, contexts.get(file, "unknown"), "")
                        for outcome, file, line, kind in errors
                    )
    return rows, error_rows, unsupported


def verify_test_corpus(corpus: Path, manifest: Path) -> None:
    """Stop before evaluation if the frozen TEST bytes or file inventory differ."""
    entries = [
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(corpus).as_posix()}"
        for path in sorted(corpus.rglob("*"))
        if path.is_file()
    ]
    if manifest.read_bytes() != ("\n".join(entries) + "\n").encode("utf-8"):
        raise ValueError("TEST corpus differs from the frozen manifest")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--split", choices=("dev", "test"), required=True)
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--gitleaks-version", default="8.24.3")
    parser.add_argument("--gitleaks", default="gitleaks")
    parser.add_argument("--sentinel-src", type=Path)
    parser.add_argument("--blind", action="store_true")
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("--sentinel-only", action="store_true")
    parser.add_argument("--label", default="FINAL")
    args = parser.parse_args()
    if args.runs < 1 or args.split == "test" and not args.blind:
        parser.error("runs must be positive and TEST requires --blind")
    stem = f"{args.label}-{args.split}"
    if (args.output / f"{stem}.md").exists() or (args.output / f"{stem}.csv").exists():
        parser.error("results already exist for this label and split")
    if args.split == "test":
        verify_test_corpus(args.corpus, BENCH / "TEST_FROZEN.txt")
    corpora = {}
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        data = work / "source"
        for seed_dir in sorted(args.corpus.iterdir()):
            if not seed_dir.is_dir() or not seed_dir.name.isdecimal():
                continue
            corpus = json.loads((seed_dir / "ground_truth.json").read_text(encoding="utf-8"))
            if corpus["split"] != args.split or str(corpus["seed"]) != seed_dir.name:
                raise ValueError("Corpus does not match requested split or seed")
            corpora[seed_dir.name] = corpus
            shutil.copytree(seed_dir / "data", data / seed_dir.name)
        if not corpora:
            parser.error("no seeds available")
        results = dict(scan_tools(args, work, data))
    rows, errors, unsupported = evaluate(args, corpora, results)
    args.output.mkdir(parents=True, exist_ok=True)
    md = [
        f"# {stem}",
        f"Seeds {', '.join(corpora)}. {args.runs} runs per tool.",
        f"{sum(len(c['items']) for c in corpora.values())} labels and "
        f"{sum(len(c['negative_lines']) for c in corpora.values())} designated negative lines.",
        f"Python {platform.python_version()} · {subprocess.check_output(['git', '--version'], text=True).strip()} · {platform.platform()}",
        f"Gitleaks {args.gitleaks_version} (version checked before runs)."
        if len(results) > 1
        else "Gitleaks skipped or disabled.",
        "## Whole split runtime",
        table(("Tool", "Median seconds"), [(tool, f"{s:.4f}") for tool, (_, s) in results.items()]),
        "## Aggregate and per-seed totals",
        table(HEADER, [r for r in rows if r[3] == "TOTAL"]),
        "## Aggregate per type",
        table(HEADER, [r for r in rows if r[0] == "all" and r[3] != "TOTAL"]),
        "## Unsupported by tool",
        table(("Tool", "Type"), unsupported),
    ]
    (args.output / f"{stem}.md").write_text("\n\n".join(md) + "\n")
    with (args.output / f"{stem}.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(HEADER)
        writer.writerows(rows)
    if not (args.baseline and args.blind):
        name = f"ERRORS-{args.split}.md" if args.label == "FINAL" else f"ERRORS-{stem}.md"
        (args.output / name).write_text(
            "# Strict matching errors\n\n"
            + table(("Tool", "Error", "File", "Line", "Type", "Category", "Cause"), errors)
            + "\n"
        )


if __name__ == "__main__":
    main()
