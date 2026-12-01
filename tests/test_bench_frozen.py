import hashlib
from pathlib import Path

from bench.generate import SEEDS, generate


def test_frozen_test_split(tmp_path):
    for seed in SEEDS["test"]:
        directory = tmp_path / str(seed)
        generate(directory, seed, "test")
        assert b"\r" not in (directory / "ground_truth.json").read_bytes()
    manifest = Path(__file__).resolve().parents[1] / "bench/TEST_FROZEN.txt"
    lines = [
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(tmp_path).as_posix()}"
        for path in sorted(tmp_path.rglob("*"))
        if path.is_file()
    ]
    assert manifest.read_bytes() == ("\n".join(lines) + "\n").encode("utf-8")


def test_frozen_manifests_and_external_fixtures_use_lf():
    bench = Path(__file__).resolve().parents[1] / "bench"
    external = bench / "external/FROZEN.sha256"
    for manifest in (*sorted(bench.glob("TEST_FROZEN*.txt")), external):
        assert b"\r" not in manifest.read_bytes(), manifest
    for entry in external.read_text(encoding="utf-8").splitlines():
        _, name = entry.split("  ", 1)
        fixture = external.parent / name
        if fixture.is_file():
            assert b"\r" not in fixture.read_bytes(), fixture
