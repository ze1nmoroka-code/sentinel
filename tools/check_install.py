"""Check the installed Sentinel command on benign and synthetic inputs."""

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


def main() -> None:
    os.environ["PYTHONUTF8"] = "1"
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
