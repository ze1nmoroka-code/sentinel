import os
import subprocess

import pytest

from sentinel.config import Settings
from sentinel.engine import scan
from sentinel.repository import git_env, github_url, local_sources, repository, validate_ref


@pytest.mark.parametrize(
    "url",
    [
        "http://github.com/a/b",
        "https://github.com.evil.invalid/a/b",
        "https://token@github.com/a/b",
        "https://github.com:443/a/b",
        "https://github.com/a/../b",
        "https://github.com/a/b?token=abc",
        "ssh://git@github.com/a/b",
        "https://github.com/a/b/tree/main",
    ],
)
def test_reject_urls(url):
    with pytest.raises(ValueError):
        github_url(url)


def test_url_and_refs():
    assert github_url("https://github.com/owner/project.git") == ("owner", "project")
    assert validate_ref("feature/security") == "feature/security"
    for ref in ("--upload-pack=bad", "a..b", "a@{1}", "bad;touch", "a.lock"):
        with pytest.raises(ValueError):
            validate_ref(ref)


def test_local_limits_and_encodings(tmp_path):
    (tmp_path / "a.txt").write_text("safe")
    (tmp_path / "binary").write_bytes(b"x\0x")
    (tmp_path / "bad-encoding").write_bytes(b"\xff\xfe")
    (tmp_path / "big").write_bytes(b"x" * 2048)
    warnings = []
    sources = list(local_sources(tmp_path, Settings(max_file_bytes=1024), warnings))
    assert sorted(s.path for s in sources) == ["a.txt", "big", "big"]
    assert len(warnings) == 3


def test_symlink(tmp_path):
    outside = tmp_path.parent / (tmp_path.name + "-outside")
    outside.write_text('password="private-outside-value"')
    link = tmp_path / "link"
    try:
        link.symlink_to(outside)
    except OSError:
        pytest.skip("Symbolic links are not available")
    warnings = []
    assert not list(local_sources(tmp_path, Settings(), warnings))
    assert warnings


def test_entry_limit(tmp_path):
    for i in range(5):
        (tmp_path / str(i)).write_text("x")
    warnings = []
    assert len(list(local_sources(tmp_path, Settings(max_files=2), warnings))) == 2
    assert "Filesystem entry limit reached" in warnings


def test_git_history_deleted_secret_and_no_execution(tmp_path):
    def command(*args):
        return (
            subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)
            .stdout.decode()
            .strip()
        )

    command("init", "--quiet")
    command("config", "user.email", "test@example.invalid")
    command("config", "user.name", "Test")
    token = "ghp_" + "AB12CD34EF56GH78IJ90KL12MN34OP56QR78"
    (tmp_path / "old.env").write_text(token)
    (tmp_path / "install.sh").write_text("touch SENTINEL_EXECUTED")
    command("add", ".")
    command("commit", "-qm", "first")
    first = command("rev-parse", "HEAD")
    (tmp_path / "old.env").unlink()
    command("add", ".")
    command("commit", "-qm", "remove")
    result = scan(str(tmp_path), Settings(), dependencies=False)
    assert any(f.commit == first and f.rule == "secret/github-token" for f in result.findings)
    assert not (tmp_path / "SENTINEL_EXECUTED").exists()
    assert token not in result.model_dump_json()
    snapshot = scan(str(tmp_path), Settings(), commit=first, history=False, dependencies=False)
    assert snapshot.revision == first
    assert any(f.rule == "secret/github-token" for f in snapshot.findings)


def test_git_env_cleans_overrides(monkeypatch):
    monkeypatch.setenv("GIT_EXTERNAL_DIFF", "malicious")
    env = git_env("fictional-token")
    assert "GIT_EXTERNAL_DIFF" not in env
    assert env["GIT_CONFIG_GLOBAL"] == os.devnull
    assert env["GIT_TERMINAL_PROMPT"] == "0"


def test_invalid_commit_and_cleanup(tmp_path):
    with pytest.raises(ValueError), repository(str(tmp_path), Settings(), None, "--evil", 1):
        pytest.fail("Invalid commit accepted")
