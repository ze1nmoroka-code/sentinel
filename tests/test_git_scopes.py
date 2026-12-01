import json
import subprocess

from typer.testing import CliRunner

from sentinel.cli import app


def prepare_repo(root):
    def git(*args):
        result = subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True)
        return result.stdout.strip()

    git("init")
    git("config", "user.name", "Synthetic Test")
    git("config", "user.email", "synthetic@example.invalid")
    return git


def run_scan(root, *scope):
    result = CliRunner().invoke(
        app,
        ["scan", str(root), *scope, "--secrets-only", "--offline", "--no-save", "--quiet", "--format=json"],
    )
    assert result.exit_code == 1, result.output
    return json.loads(result.stdout)


def test_staged_reads_index_instead_of_worktree_on_unborn_branch(tmp_path):
    git = prepare_repo(tmp_path)
    path = tmp_path / "a.txt"
    path.write_text("AKIA0123456789ABCDEF\n")
    git("add", "a.txt")
    path.write_text("unstaged edit\n")
    (tmp_path / "b.txt").write_text("AKIAFEDCBA9876543210\n")
    report = run_scan(tmp_path, "--staged")
    assert [finding["path"] for finding in report["findings"]] == ["a.txt"]
    assert report["coverage"]["scope"] == "staged changed blobs"


def test_diff_checks_right_hand_snapshot_and_only_changed_paths(tmp_path):
    git = prepare_repo(tmp_path)
    (tmp_path / "old.txt").write_text("AKIA0123456789ABCDEF\n")
    (tmp_path / "new.txt").write_text("previous content\n")
    git("add", ".")
    git("commit", "-m", "first")
    left = git("rev-parse", "HEAD")
    path = tmp_path / "new.txt"
    path.write_text("AKIAFEDCBA9876543210\n")
    git("add", ".")
    git("commit", "-m", "second")
    right = git("rev-parse", "HEAD")
    path.unlink()
    report = run_scan(tmp_path, "--diff", f"{left}..{right}")
    assert [finding["path"] for finding in report["findings"]] == ["new.txt"]
    assert report["coverage"]["scope"] == "changed blobs at right-hand revision"
