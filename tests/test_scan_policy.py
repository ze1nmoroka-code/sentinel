import json

from typer.testing import CliRunner

from sentinel.cli import app


def scan(root, *args):
    return CliRunner().invoke(
        app,
        ["scan", str(root), "--no-history", "--secrets-only", "--no-save", "--quiet", "--format=json", *args],
    )


def test_baseline_fingerprint_has_no_secret_and_preserves_other_positions(tmp_path):
    target = tmp_path / "src"
    target.mkdir()
    (target / "a.env").write_text("TOKEN=AKIA0123456789ABCDEF\n")
    baseline = tmp_path / "baseline.json"
    first = scan(target, "--write-baseline", str(baseline))
    assert first.exit_code == 1
    assert "AKIA" not in baseline.read_text()
    (target / "b.env").write_text("TOKEN=AKIAFEDCBA9876543210\n")
    result = scan(target, "--baseline", str(baseline))
    assert result.exit_code == 1
    assert [item["path"] for item in json.loads(result.stdout)["findings"]] == ["b.env"]


def test_inline_reason_and_explicit_ignore_file(tmp_path):
    target = tmp_path / "source"
    target.mkdir()
    (target / "a.env").write_text(
        "AWS_KEY=AKIA0123456789ABCDEF # sentinel:ignore secret/aws-access-key -- generated fixture\n"
        "BACKUP_KEY=AKIAFEDCBA9876543210 # sentinel:ignore secret/aws-access-key\n"
    )
    (target / "ignored.env").write_text("AWS_KEY=AKIA1234567890ABCDEF\n")
    ignore = tmp_path / ".sentinelignore"
    ignore.write_text("ignored.env\n")
    result = scan(target, "--ignore-file", str(ignore), "--inline-suppressions")
    assert result.exit_code == 1
    assert [(item["path"], item["line"]) for item in json.loads(result.stdout)["findings"]] == [("a.env", 2)]


def test_custom_bounded_rule_and_unsafe_regex_rejection(tmp_path):
    target = tmp_path / "source"
    target.mkdir()
    (target / "a.txt").write_text("custom_X09g2wPb\ncustom_x\n")
    rule = tmp_path / "rules.toml"
    rule.write_text('[[rules]]\nid = "demo"\nprefix = "custom_"\npattern = "[A-Za-z0-9]{8,8}"\n')
    result = scan(target, "--rules", str(rule))
    assert result.exit_code == 1
    assert [item["rule"] for item in json.loads(result.stdout)["findings"]] == ["secret/custom-demo"]
    rule.write_text('[[rules]]\nid = "demo"\nprefix = "custom_"\npattern = "(a+)+$"\n')
    assert scan(target, "--rules", str(rule)).exit_code == 2
