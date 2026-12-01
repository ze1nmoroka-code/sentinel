"""Compare warm filesystem scans on the same generated benign tree."""

import argparse
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

from bench.external.run import command_for, generate_tree, invoke


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gitleaks", required=True)
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--tree", type=Path, required=True)
    args = parser.parse_args()
    if args.runs < 2:
        parser.error("Use at least two runs.")
    tree = args.tree.resolve()
    if not tree.exists():
        generate_tree(tree, 50_000)
    if sum(file.is_file() for file in tree.rglob("*")) != 50_000:
        parser.error("Expected exactly 50,000 benign timing files.")
    results = {"sentinel": [], "gitleaks": []}
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary)
        config = work / "sentinel/config.json"
        config.parent.mkdir()
        config.write_text('{"max_files": 51000}')
        env = {k: v for k, v in os.environ.items() if not k.startswith("GITLEAKS_")}
        env.update(XDG_CONFIG_HOME=str(work))
        report = work / "gitleaks.json"
        commands = {
            "sentinel": command_for("sentinel", sys.executable, tree, report),
            "gitleaks": command_for("gitleaks", args.gitleaks, tree, report),
        }
        for index in range(args.runs):
            order = commands if index % 2 == 0 else reversed(commands)
            for name in order:
                report.unlink(missing_ok=True)
                output, duration, peak = invoke(commands[name], work, env, (0,))
                if name == "sentinel":
                    parsed = json.loads(output)
                    if parsed["files_scanned"] != 50_000:
                        raise ValueError("Sentinel did not scan the full workload.")
                results[name].append({"seconds": duration, "peak_mib": peak})
    stats = {
        name: {
            "median_seconds": statistics.median(item["seconds"] for item in runs),
            "max_peak_mib": max(item["peak_mib"] for item in runs),
            "runs": runs,
        }
        for name, runs in results.items()
    }
    stats["configuration"] = {
        "files": 50_000,
        "runs": args.runs,
        "python": sys.version.split()[0],
        "gitleaks": subprocess.check_output([args.gitleaks, "version"], text=True).strip(),
        "rss_method": "native wait4" if shutil.which("cc") else "isolated Python wait4",
    }
    stats["ratio"] = stats["sentinel"]["median_seconds"] / stats["gitleaks"]["median_seconds"]
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
