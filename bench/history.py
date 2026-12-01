"""Measure scan time on three revisions with 400 changed files each."""

import subprocess
import tempfile
import time
from pathlib import Path

from sentinel.config import Settings
from sentinel.engine import scan


def main():
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)

        def git(*args):
            subprocess.run(["git", "-C", directory, *args], check=True, stdout=subprocess.DEVNULL)

        git("init", "-q")
        git("config", "user.name", "Synthetic")
        git("config", "user.email", "synthetic@example.invalid")
        for revision in range(3):
            for number in range(400):
                (root / f"file-{number:03}.txt").write_text(f"synthetic {revision} {number}\n")
            git("add", ".")
            git("commit", "-qm", str(revision))
        start = time.perf_counter()
        result = scan(directory, Settings(), depth=3, dependencies=False)
        print(f"{time.perf_counter() - start:.4f} s; {result.files_scanned=} {result.history_files_scanned=}")


if __name__ == "__main__":
    main()
