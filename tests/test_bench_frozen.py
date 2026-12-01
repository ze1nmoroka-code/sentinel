import hashlib
from pathlib import Path

from bench.generate import SEEDS, generate


def test_frozen_test_split(tmp_path):
    for seed in SEEDS["test"]:
        generate(tmp_path / str(seed), seed, "test")
    manifest = Path(__file__).resolve().parents[1] / "bench/TEST_FROZEN.txt"
    lines = [
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(tmp_path).as_posix()}"
        for path in sorted(tmp_path.rglob("*"))
        if path.is_file()
    ]
    assert manifest.read_text() == "\n".join(lines) + "\n"
