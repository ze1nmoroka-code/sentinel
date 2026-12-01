import json
import os

import pytest
from typer.testing import CliRunner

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
    assert runner.invoke(app, ["version"]).stdout.strip() == "0.1.0"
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
