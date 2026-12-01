"""Select review candidates from public wheels without importing package code."""

import argparse
import hashlib
import json
import random
from email.parser import BytesParser
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

MAX_FILE = 512_000
MAX_LINES_PER_GROUP = 12_000
EXCLUDED = {"tests", "test", "examples", "fixtures", "testdata"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def license_evidence(wheel, metadata, names):
    """Keep reviewable upstream license evidence without redistributing package contents."""
    return {
        "expression": metadata.get("License-Expression"),
        "classifiers": [
            value for value in metadata.get_all("Classifier", []) if value.startswith("License ::")
        ],
        "files": {
            item.filename: digest(wheel.read(item))
            for item in names
            if item.file_size <= MAX_FILE
            and ".dist-info/" in item.filename
            and PurePosixPath(item.filename).name.upper().startswith(("LICEN", "COPYING"))
        },
    }


def inventory(archive):
    with ZipFile(archive) as wheel:
        names = sorted(wheel.infolist(), key=lambda file: file.filename)
        meta = next(item for item in names if item.filename.endswith(".dist-info/METADATA"))
        if meta.file_size > MAX_FILE:
            raise ValueError("Wheel metadata too large")
        metadata = BytesParser().parsebytes(wheel.read(meta))
        evidence = license_evidence(wheel, metadata, names)
        result = {
            "distribution": metadata["Name"],
            "version": metadata["Version"],
            "wheel": archive.name,
            "sha256": digest(archive.read_bytes()),
            "project_urls": metadata.get_all("Project-URL", []),
            "license_evidence": evidence,
            "lines": 0,
            "files": [],
        }
        for item in names:
            path = PurePosixPath(item.filename)
            if path.suffix != ".py" or item.file_size > MAX_FILE or EXCLUDED.intersection(path.parts):
                continue
            data = wheel.read(item)
            try:
                lines = len(data.decode("utf-8").splitlines())
            except UnicodeDecodeError:
                continue
            if result["lines"] + lines > MAX_LINES_PER_GROUP:
                continue
            result["lines"] += lines
            result["files"].append({"path": item.filename, "lines": lines, "sha256": digest(data)})
        return result


def sampling_rows(groups, count, seed):
    """Draw unique candidate locations uniformly without showing source values."""
    files = [(group["distribution"], file) for group in groups for file in group["files"]]
    total = sum(f["lines"] for _, f in files)
    positions = iter(sorted(random.Random(seed).sample(range(total), count)))
    next_position = next(positions, None)
    offset = 0
    rows = []
    for distribution, file in files:
        end = offset + file["lines"]
        while next_position is not None and next_position < end:
            rows.append(
                {
                    "distribution": distribution,
                    "file": file["path"],
                    "line": next_position - offset + 1,
                    "status": "unreviewed",
                    "label_rule": "sampled UTF-8 Python source; manual review required",
                }
            )
            next_position = next(positions, None)
        offset = end
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheels", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed", type=int, default=2160)
    parser.add_argument("--sample", type=int, default=100)
    args = parser.parse_args()
    groups = [inventory(path) for path in sorted(args.wheels.glob("*.whl"))]
    groups = [group for group in groups if group["lines"]]
    result = {
        "status": "review-candidates-only",
        "sample_seed": args.seed,
        "groups": groups,
        "candidate_lines": sum(group["lines"] for group in groups),
        "candidate_groups": len(groups),
        "review_sample": sampling_rows(groups, args.sample, args.seed),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
