import urllib.error

import pytest

from sentinel.config import Settings
from sentinel.network import NoRedirect, request_json
from sentinel.repository import repository


def test_redirects_rejected():
    assert NoRedirect().redirect_request(None, None, 302, "redirect", {}, "http://127.0.0.1/") is None


@pytest.mark.parametrize(
    "url",
    [
        "http://api.osv.dev/v1/querybatch",
        "https://evil.invalid/",
        "https://api.github.com.evil.invalid/repos/a/b",
    ],
)
def test_endpoints_restricted(url):
    with pytest.raises(ValueError):
        request_json(url)


def test_http_error_does_not_echo_credentials(monkeypatch):
    class Opener:
        def open(self, *args, **kwargs):
            raise urllib.error.HTTPError("https://sensitive-token.invalid", 403, "private response", {}, None)

    monkeypatch.setattr("urllib.request.build_opener", lambda *args: Opener())
    with pytest.raises(ValueError, match="HTTP 403") as error:
        request_json("https://api.osv.dev/v1/querybatch")
    assert "sensitive-token" not in str(error.value)


def test_remote_fetch_failure_cleans_temp(monkeypatch):
    import sentinel.repository as module

    seen = []
    original = module.tempfile.TemporaryDirectory

    def temporary(*args, **kwargs):
        directory = original(*args, **kwargs)
        seen.append(directory.name)
        return directory

    monkeypatch.setattr(module.tempfile, "TemporaryDirectory", temporary)
    monkeypatch.setattr(module, "request_json", lambda *args, **kwargs: {"default_branch": "main"})
    monkeypatch.setattr(
        module, "git", lambda *args, **kwargs: (_ for _ in ()).throw(ValueError("init failed"))
    )
    with pytest.raises(ValueError):
        with repository("https://github.com/owner/repo", Settings(), None, None, 1):
            pytest.fail("Unexpected repository")
    from pathlib import Path

    assert seen and not Path(seen[0]).exists()


def test_response_size_and_json(monkeypatch):
    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, count):
            return b"x" * count

    class Opener:
        def open(self, *args, **kwargs):
            return Response()

    monkeypatch.setattr("urllib.request.build_opener", lambda *args: Opener())
    with pytest.raises(ValueError, match="size limit"):
        request_json("https://api.osv.dev/v1/querybatch", limit=10)


def test_github_rename_follows_only_validated_api_location(monkeypatch):
    import io

    visited = []

    class Opener:
        def open(self, request, **_kwargs):
            visited.append(request.full_url)
            if len(visited) == 1:
                raise urllib.error.HTTPError(
                    request.full_url,
                    301,
                    "renamed",
                    {"Location": "https://api.github.com/repositories/123"},
                    None,
                )
            return io.BytesIO(b'{"full_name":"owner/new"}')

    monkeypatch.setattr("urllib.request.build_opener", lambda *_args: Opener())
    assert request_json("https://api.github.com/repos/owner/old")["full_name"] == "owner/new"
    assert visited[-1] == "https://api.github.com/repositories/123"


def test_remote_short_sha_fails_before_request(monkeypatch):
    def unexpected(*_args, **_kwargs):
        pytest.fail("Network access attempted for abbreviated commit")

    monkeypatch.setattr("sentinel.repository.request_json", unexpected)
    with pytest.raises(ValueError, match="40"):
        with repository("https://github.com/owner/repo", Settings(), None, "abcdef0", 1):
            pytest.fail("Unexpected repository")
