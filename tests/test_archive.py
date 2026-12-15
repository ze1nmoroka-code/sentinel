import io
import zipfile

import pytest

from sentinel import archive, engine
from sentinel.config import Settings


def sample(name):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        z.writestr(name, "print(42)")
    return data


def test_public_no_git(monkeypatch):
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    monkeypatch.setenv("PATH", "")
    monkeypatch.setattr(archive, "download", lambda *args: sample("repo-main/a.py"))
    report = engine.scan("https://github.com/owner/project", Settings(), history=False, secrets_only=True)
    assert report.files_scanned == 1


def test_invalid_member():
    with zipfile.ZipFile(sample("repo-main/../x")) as z, pytest.raises(ValueError):
        list(archive.members(z, Settings(), [], [], float("inf")))
