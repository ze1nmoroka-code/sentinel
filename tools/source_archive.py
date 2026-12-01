import argparse
import gzip
import hashlib
import io
import tarfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    destination = args.output.resolve()
    if destination == root or root in destination.parents:
        parser.error("Build destination must be outside the source directory")
    destination.mkdir(parents=True, exist_ok=True)
    excluded = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "build", "dist"}
    memory = io.BytesIO()
    with tarfile.open(fileobj=memory, mode="w", format=tarfile.PAX_FORMAT) as archive:
        for path in sorted(root.rglob("*")):
            relative = path.relative_to(root)
            if (
                not path.is_file()
                or path.is_symlink()
                or any(p in excluded or p.endswith(".egg-info") for p in relative.parts)
            ):
                continue
            content = path.read_bytes()
            info = tarfile.TarInfo("sentinel-0.1.0/" + relative.as_posix())
            info.size = len(content)
            info.mode = 0o644
            info.mtime = 0
            archive.addfile(info, io.BytesIO(content))
    data = gzip.compress(memory.getvalue(), mtime=0)
    (destination / "sentinel-0.1.0.tar.gz").write_bytes(data)
    checksum = hashlib.sha256(data).hexdigest()
    recipe = (
        (root / "packaging/PKGBUILD")
        .read_text("utf-8")
        .replace("sha256sums=('SKIP')", f"sha256sums=('{checksum}')")
    )
    info = (
        (root / "packaging/.SRCINFO")
        .read_text("utf-8")
        .replace("sha256sums = SKIP", "sha256sums = " + checksum)
    )
    (destination / "PKGBUILD").write_text(recipe, "utf-8", newline="\n")
    (destination / ".SRCINFO").write_text(info, "utf-8", newline="\n")
    print(f"Source archive and verified-checksum recipe: {destination}")


if __name__ == "__main__":
    main()
