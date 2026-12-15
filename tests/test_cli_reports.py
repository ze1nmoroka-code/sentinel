import json
import os

import pytest
from typer.testing import CliRunner

from sentinel import __version__
from sentinel.cli import app
from sentinel.config import Settings, private_write
from sentinel.models import Finding, Report, Severity
from sentinel.reports import render, safe_text
from sentinel.risk import assess


@pytest.fixture
def runner(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state"))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
    return CliRunner()


def test_cli_full_roundtrip(runner, tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    token = "ghp_" + "AB12CD34EF56GH78IJ90KL12MN34OP56QR78"
    (project / "config.py").write_text('key="' + token + '"')
    result = runner.invoke(
        app, ["scan", str(project), "--no-history", "--no-dependencies", "--quiet", "--format", "json"]
    )
    assert result.exit_code == 1, result.output
    report = json.loads(result.stdout)
    assert report["files_scanned"] == 1
    assert token not in result.output
    saved = runner.invoke(app, ["report", report["id"], "--format", "sarif"])
    assert saved.exit_code == 0
    assert json.loads(saved.stdout)["version"] == "2.1.0"
    assert token not in saved.output
    assert runner.invoke(app, ["history"]).exit_code == 0
    output = tmp_path / "report.html"
    assert (
        runner.invoke(app, ["report", report["id"], "--format", "html", "--output", str(output)]).exit_code
        == 0
    )
    assert output.exists() and token not in output.read_text("utf-8")


def test_exit_codes_and_commands(runner, tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    assert runner.invoke(app, ["scan", str(empty), "--no-history", "--no-dependencies", "-q"]).exit_code == 0
    assert runner.invoke(app, ["scan", str(empty / "missing"), "-q"]).exit_code == 2
    assert runner.invoke(app, ["scan", str(empty), "--format", "wrong"]).exit_code == 2
    assert runner.invoke(app, ["report", "../../x"]).exit_code == 2
    assert runner.invoke(app, ["version"]).stdout.strip() == __version__
    assert runner.invoke(app, ["update"]).exit_code == 0
    assert runner.invoke(app, ["--help"]).exit_code == 0
    assert runner.invoke(app, []).exit_code == 0


def test_config_validation(runner):
    assert runner.invoke(app, ["config", "--key", "max_files", "--value", "12"]).exit_code == 0
    assert Settings.load().max_files == 12
    assert runner.invoke(app, ["config", "--key", "max_files", "--value", "-1"]).exit_code == 2
    assert runner.invoke(app, ["config", "--key", "token", "--value", '"do-not-save"']).exit_code == 2


def test_reports_escape_and_risk():
    report = Report(target="<script>alert(1)</script>")
    report.findings = [
        Finding(
            rule="test",
            category="secret",
            title="<img src=x onerror=alert(1)>",
            path="a b.py",
            line=2,
            severity=Severity.HIGH,
            confidence=0.5,
            explanation="review",
            recommendation="fix",
        )
    ]
    assess(report)
    assert report.score == 45
    page = render(report, "html")
    assert "<script>" not in page and "<img src=x" not in page
    sarif = json.loads(render(report, "sarif"))
    assert (
        sarif["runs"][0]["results"][0]["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
        == "a%20b.py"
    )
    assert safe_text("\x1b[31mevil\n") == "[31mevil"
    with pytest.raises(ValueError):
        render(report, "xml")


@pytest.mark.skipif(os.name == "nt", reason="POSIX permissions")
def test_private_permissions(tmp_path):
    path = tmp_path / "report.json"
    private_write(path, "{}")
    assert path.stat().st_mode & 0o777 == 0o600


def test_interactive_help_demo_and_next_command(runner, monkeypatch, tmp_path):
    from rich.console import Console

    from sentinel import cli

    monkeypatch.setattr(cli, "console", Console(stderr=True, force_terminal=True, color_system=None))
    sample = tmp_path / "folder with spaces"
    sample.mkdir()
    (sample / "config.py").write_text('APP_NAME = "demo"', encoding="utf-8")
    result = runner.invoke(app, [], input=f'/lang en\n/help\n/demo\n/scan "{sample}"\n/version\n/exit\n')
    assert result.exit_code == 0, result.output
    assert "https://github.com/ze1nmoroka-code/sentinel" in result.output
    assert "Aws Access Key" in result.output
    assert "NO ATTENTION-LEVEL FINDINGS" in result.output
    assert result.output.count("Coverage — history: disabled") == 2
    assert __version__ in result.stdout


def test_interactive_compare_export(runner, monkeypatch, tmp_path):
    from pathlib import Path

    from rich.console import Console

    from sentinel import cli, interactive

    monkeypatch.setattr(
        cli, "console", Console(stderr=True, force_terminal=True, color_system=None, width=120)
    )
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.setattr(interactive, "request_json", lambda url: {"tag_name": "v0.3.0"})
    result = runner.invoke(
        app, [], input="/lang uk\n/info\n/demo compare\n/history\n/export\n/save\n/update\n/exit\n"
    )
    assert result.exit_code == 0, result.output
    assert "3 → 0" in result.output and "Останній реліз" in result.output
    files = list((tmp_path / "Sentinel-Reports").glob("*.html"))
    assert len(files) == 2
    assert len(list((tmp_path / "state/sentinel/reports").glob("*.json"))) == 2
    for file in files:
        text = file.read_text("utf-8")
        assert "AKIA" not in text and 'class="bar"' in text


@pytest.mark.parametrize("mode,count", [("clean", 0), ("fixed", 0), ("multiple", 3), ("benchmark", 1)])
def test_interactive_modes(runner, monkeypatch, mode, count, tmp_path):
    from rich.console import Console

    from sentinel import cli

    monkeypatch.setattr(
        cli, "console", Console(stderr=True, force_terminal=True, color_system=None, width=120)
    )
    result = runner.invoke(app, [], input=f"/demo {mode}\n/exit\n")
    assert result.exit_code == 0, result.output
    assert f"Збігів {count}" in result.output
    assert not (tmp_path / "state/sentinel/reports").exists()
