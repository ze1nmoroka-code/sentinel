"""Check the installed Sentinel command on benign and synthetic inputs."""

import argparse
import json
import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any


def scan(project: Path, expected_code: int) -> tuple[dict[str, Any], str]:
    result = subprocess.run(
        [
            "sentinel",
            "scan",
            str(project),
            "--secrets-only",
            "--offline",
            "--no-history",
            "--no-save",
            "--quiet",
            "--format",
            "json",
        ],
        capture_output=True,
        encoding="utf-8",
        timeout=30,
    )
    if result.returncode != expected_code:
        raise SystemExit(f"Expected exit {expected_code}, got {result.returncode}: {result.stderr}")
    return json.loads(result.stdout), result.stdout


def check_github_archive(directory: Path) -> None:
    os.environ.pop("GITHUB_TOKEN", None)
    name = "sentinel.exe" if os.name == "nt" else "sentinel"
    (binary,) = directory.glob(f"sentinel-*/{name}")
    result = subprocess.run(
        [
            str(binary.resolve()),
            "scan",
            "https://github.com/ze1nmoroka-code/sentinel",
            "--secrets-only",
            "--offline",
            "--no-history",
            "--no-save",
            "--quiet",
            "--format",
            "json",
        ],
        capture_output=True,
        encoding="utf-8",
        timeout=75,
    )
    if result.returncode not in (0, 1):
        raise SystemExit(f"GitHub scan failed: {result.stderr}")
    report = json.loads(result.stdout)
    if not report["files_scanned"] or report["coverage"]["sources"] != "completed":
        raise SystemExit("Expected a complete scan of the project repository.")
    print(f"PASS: GitHub scan completed with {report['files_scanned']} files")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--github-binary", type=Path)
    args = parser.parse_args()
    os.environ["PYTHONUTF8"] = "1"
    if args.github_binary:
        check_github_archive(args.github_binary)
        return
    subprocess.run(["sentinel", "version"], check=True, timeout=15)
    with TemporaryDirectory(prefix="sentinel-install-") as directory:
        project = Path(directory) / "project"
        project.mkdir()
        config = project / "config.py"
        config.write_text('APP_NAME = "demo"\n', encoding="utf-8")
        report, _ = scan(project, 0)
        if report["files_scanned"] != 1 or report["findings"]:
            raise SystemExit("Expected one benign file scanned with zero findings.")
        print("PASS: benign file scanned with exit code 0 and no findings")

        token = "AKIA" + "0123456789ABCDEF"  # Synthetic fixture from the unit tests.
        config.write_text(f'ACCESS_KEY = "{token}"\n', encoding="utf-8")
        report, output = scan(project, 1)
        rules = [finding["rule"] for finding in report["findings"]]
        if report["files_scanned"] != 1 or rules != ["secret/aws-access-key"] or token in output:
            raise SystemExit("Expected one redacted AWS access-key finding.")
        print("PASS: synthetic key detected with exit code 1 and redacted in JSON")


if __name__ == "__main__":
    main()
