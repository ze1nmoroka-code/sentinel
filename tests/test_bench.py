from bench.generate import generate
from bench.run import match, proportion


def test_generator_is_reproducible(tmp_path):
    first, second = tmp_path / "first", tmp_path / "second"
    generate(first, 42)
    generate(second, 42)
    assert {p.relative_to(first): p.read_bytes() for p in first.rglob("*") if p.is_file()} == {
        p.relative_to(second): p.read_bytes() for p in second.rglob("*") if p.is_file()
    }


def test_location_matching_preserves_label_multiplicity():
    labels = [("a", 1, "aws")] * 2
    predictions = [("a", 1, "aws-rule"), ("a", 2, "aws-rule")]
    tp, fp, fn, _errors = match(labels, predictions, {"aws": ["aws-rule"]})
    assert (tp["aws"], fp["aws"], fn["aws"]) == (1, 1, 1)


def test_strict_rejects_unrelated_rule_and_loose_counts_it():
    args = ([("a", 1, "aws")], [("a", 1, "other")], {"aws": ["aws-rule"]})
    assert sum(match(*args)[0].values()) == 0
    assert sum(match(*args, loose=True)[0].values()) == 1
    assert proportion(0, 0) == ("—", "—")


def test_runner_rejects_changed_manifest(tmp_path):
    import hashlib

    import pytest

    from bench.run import verify_test_corpus

    corpus = tmp_path / "corpus"
    corpus.mkdir()
    sample = corpus / "example.txt"
    sample.write_bytes(b"original")
    manifest = tmp_path / "manifest.txt"
    manifest.write_text(
        f"{hashlib.sha256(b'original').hexdigest()}  example.txt\n", encoding="utf-8", newline="\n"
    )
    verify_test_corpus(corpus, manifest)
    sample.write_bytes(b"changed")
    with pytest.raises(ValueError, match="frozen manifest"):
        verify_test_corpus(corpus, manifest)
