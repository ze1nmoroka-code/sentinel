"""Build the standalone archive for the current release runner."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

from sentinel import __version__


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("platform", choices=("linux-x64", "windows-x64", "macos-arm64", "macos-x64"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    output = args.output.resolve()
    name = f"sentinel-{__version__}-{args.platform}"
    payload = output / name
    payload.mkdir(parents=True)
    subprocess.run(
        [
            sys.executable,
            "-m",
            "PyInstaller",
            "--onefile",
            "--noupx",
            "--name",
            "sentinel",
            "--distpath",
            str(payload),
            "--workpath",
            str(output / "build"),
            "--specpath",
            str(output),
            str(root / "src/sentinel/__main__.py"),
        ],
        check=True,
    )
    windows = os.name == "nt"
    installer = "install.ps1" if windows else "install.sh"
    shutil.copy2(root / "packaging" / installer, payload)
    if windows:
        shutil.copy2(root / "packaging/Install-Sentinel.cmd", payload)
    shutil.copy2(root / "LICENSE", payload)
    shutil.copy2(root / "packaging/INSTALL.txt", payload)
    env = os.environ | {"PATH": str(payload) + os.pathsep + os.environ["PATH"]}
    subprocess.run([sys.executable, str(root / "tools/check_install.py")], env=env, check=True)
    shutil.make_archive(str(output / name), "zip" if windows else "gztar", output, name)


if __name__ == "__main__":
    main()
