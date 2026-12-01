from sentinel.config import Settings
from sentinel.engine import scan


def test_findings_keep_distinct_locations(tmp_path):
    (tmp_path / "data.txt").write_text("AKIA0123456789ABCDEF AKIAFEDCBA9876543210")
    (tmp_path / "data.yml").write_text("- privileged: true\n- privileged: true\n")
    report = scan(str(tmp_path), Settings(), history=False, dependencies=False)
    assert [f.column for f in report.findings if f.rule == "secret/aws-access-key"] == [1, 22]
    assert [f.line for f in report.findings if f.rule == "config/privileged-container"] == [1, 2]


def test_json_survives_state_write_failure(tmp_path, monkeypatch):
    from typer.testing import CliRunner

    from sentinel import cli

    def fail(_report):
        raise PermissionError

    monkeypatch.setattr(cli, "save_report", fail)
    result = CliRunner().invoke(
        cli.app, ["scan", str(tmp_path), "--no-history", "--offline", "--format=json"]
    )
    assert result.exit_code == 0
    assert '"files_scanned"' in result.stdout
    assert "could not save" in result.stderr


def test_secrets_only(tmp_path):
    (tmp_path / ".env").write_text("AWS_ID=AKIA0123456789ABCDEF")
    report = scan(str(tmp_path), Settings(), history=False, secrets_only=True)
    assert [finding.rule for finding in report.findings] == ["secret/aws-access-key"]
    assert report.coverage["dependencies"] == "disabled"


def test_secret_context(tmp_path):
    (tmp_path / "settings.py").write_text(
        'api_key: str = "Q2Aexample71Rx!Ks"\r'
        'PASSWORD_HASHER = "django.contrib.auth.hashers.PBKDF2PasswordHasher"\r'
        'password_label = "Password confirmation"\r'
        'token = "sk-fading-circle-container-wrapper"\r'
        'redis = "redis://:h8@J01vA@cache.invalid"\r'
        "# -----BEGIN PGP PRIVATE KEY BLOCK-----\r"
    )
    report = scan(str(tmp_path), Settings(), history=False, secrets_only=True)
    assert {(f.rule, f.line) for f in report.findings} == {
        ("secret/hardcoded-credential", 1),
        ("secret/database-credentials", 5),
        ("secret/private-key", 6),
    }


def test_timeout_returns_partial_report(tmp_path, monkeypatch):
    from sentinel import engine
    from sentinel.models import Source

    def sources(*_args):
        yield Source(path="first.txt", text="AKIA0123456789ABCDEF")
        raise TimeoutError

    monkeypatch.setattr(engine, "local_sources", sources)
    result = scan(str(tmp_path), Settings(), history=False, dependencies=False)
    assert result.coverage["sources"] == "limited (timeout)"
    assert result.exit_code == 3
    assert len(result.findings) == 1


def test_legacy_encodings_and_vendor(tmp_path):
    key = "AKIA0123456789ABCDEF"
    (tmp_path / "old.env").write_text(f"# Примітка\nAWS_ID={key}", encoding="cp1251")
    (tmp_path / "wide.env").write_text(f"AWS_ID={key}", encoding="utf-16")
    vendor = tmp_path / "vendor"
    vendor.mkdir()
    (vendor / ".env").write_text(f"AWS_ID={key}")
    result = scan(str(tmp_path), Settings(), history=False, secrets_only=True)
    assert {f.path for f in result.findings} == {"old.env", "wide.env"}
    assert "vendor" in result.skipped_files
    included = scan(str(tmp_path), Settings(), history=False, secrets_only=True, include_vendor=True)
    assert {f.path for f in included.findings} == {"old.env", "wide.env", "vendor/.env"}


def test_score_caps_repeated_rules(tmp_path):
    source = tmp_path / "keys.txt"
    key = "AKIA0123456789ABCDEF\n"
    source.write_text(key)
    single = scan(str(tmp_path), Settings(), history=False, secrets_only=True)
    source.write_text(key * 10)
    repeated = scan(str(tmp_path), Settings(), history=False, secrets_only=True)
    assert single.score == repeated.score <= 50


def test_history_does_not_repeat_unchanged_blob(tmp_path):
    import subprocess

    def git(*args):
        return subprocess.check_output(["git", "-C", str(tmp_path), *args], text=True).strip()

    git("init", "-q")
    git("config", "user.name", "Synthetic")
    git("config", "user.email", "synthetic@example.invalid")
    git("config", "core.autocrlf", "false")
    (tmp_path / "key.txt").write_bytes(b"AKIA" + b"0123456789ABCDEF\n")
    git("add", "key.txt")
    git("commit", "-qm", "add key")
    first = git("rev-parse", "HEAD")
    for _ in range(4):
        git("commit", "--allow-empty", "-qm", "unrelated")
    report = scan(str(tmp_path), Settings(), secrets_only=True)
    assert len(report.findings) == 1
    assert report.findings[0].first_commit == first
    assert report.findings[0].last_commit == git("rev-parse", "HEAD")


def test_git_blob_reads_use_one_batch(tmp_path, monkeypatch):
    import subprocess

    from sentinel import repository as repo

    def git(*args):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    git("init")
    git("config", "user.name", "Synthetic")
    git("config", "user.email", "synthetic@example.invalid")
    for name in ("a", "b", "c"):
        (tmp_path / name).write_text(name)
    git("add", ".")
    git("commit", "-m", "initial")
    commands = []
    original = repo.git_command

    def command(root, args):
        commands.append(args)
        return original(root, args)

    monkeypatch.setattr(repo, "git_command", command)
    assert len(list(repo.git_sources(tmp_path, "HEAD", Settings(), []))) == 3
    assert [args for args in commands if args[0] == "cat-file"] == [["cat-file", "--batch"]]


def test_static_checks_ignore_common_noise(tmp_path):
    files = {
        "readme.md": "debug: true",
        "chart.yaml": "name: {{ .Values.name }}",
        "requirements.txt": "# http://example.invalid",
        "app.js": "fetch(process.env.API_URL);\nprefetch(credentials);",
        "package.json": '{"scripts":{"install":"node evaluate.js"}}',
        "app.py": (
            "from typing import Protocol, overload\n"
            "class Interface(Protocol):\n    def run(self): ...\n"
            "@overload\ndef run(value: int): ...\n"
            "def two(): return 2\n"
            "try: import optional\nexcept ImportError: pass\n"
            "os.system(command)\npickle.loads(payload)\n"
        ),
        "Dockerfile": "FROM ubuntu\nFROM --platform=linux/amd64 example:latest\nUSER 1000\n",
    }
    for name, content in files.items():
        (tmp_path / name).write_text(content)
    report = scan(str(tmp_path), Settings(), history=False, dependencies=False)
    assert sorted(f.rule for f in report.findings) == [
        "config/floating-image",
        "config/floating-image",
        "config/npm-install-hook",
        "suspicious/pickle-load",
        "suspicious/shell-execution",
    ]
    assert next(f for f in report.findings if f.rule == "config/npm-install-hook").severity == "LOW"


def test_oversize_local_files_are_sampled(tmp_path):
    key = "AKIA0123456789ABCDEF"
    path = tmp_path / "large.env"
    path.write_text(f"AWS_ID={key}\n" + "# filler\n" * 400 + f"AWS_ID={key}\n")
    report = scan(str(tmp_path), Settings(max_file_bytes=1024), history=False, secrets_only=True)
    assert report.exit_code == 3
    assert [f.sample_offset for f in report.findings][0] == 0
    assert report.findings[1].sample_offset > 0
    assert report.skipped_files == ["large.env"]


def test_hint_is_opt_in_and_capped(tmp_path):
    (tmp_path / "tokens.env").write_text("AWS_ID=AKIA0123456789ABCDEF")
    default = scan(str(tmp_path), Settings(), history=False, secrets_only=True)
    hinted = scan(str(tmp_path), Settings(), history=False, secrets_only=True, show_hint=True)
    assert default.findings[0].evidence == "[REDACTED]"
    assert hinted.findings[0].evidence == "AK…EF (20 chars)"


def test_unicode_controls_removed_from_display():
    from sentinel.models import Report
    from sentinel.reports import render, safe_text

    path = "a\u202eb\u200bc"
    assert safe_text(path) == "abc"
    assert path not in render(Report(target=path), "html")


def test_history_depth_is_a_normal_bound(tmp_path):
    import subprocess

    from typer.testing import CliRunner

    from sentinel.cli import app

    def git(*args):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    git("init")
    git("config", "user.name", "Synthetic")
    git("config", "user.email", "synthetic@example.invalid")
    for i in range(50):
        git("commit", "--allow-empty", "-m", f"revision {i}")
    result = CliRunner().invoke(app, ["scan", str(tmp_path), "--secrets-only", "--no-save", "--format=json"])
    assert result.exit_code == 0
    import json

    report = json.loads(result.stdout)
    assert report["score"] == 100
    assert report["coverage"]["sources"] == "completed"
    assert report["coverage"]["history"] == "last 30 of 50 commits"


def test_configured_exclusions_are_part_of_normal_scope(tmp_path):
    (tmp_path / "vendor").mkdir()
    (tmp_path / "binary").write_bytes(b"\x00\x01")
    report = scan(str(tmp_path), Settings(), history=False, secrets_only=True)
    assert report.exit_code == 0
    assert report.score == 100
    assert set(report.skipped_files) == {"vendor", "binary"}
