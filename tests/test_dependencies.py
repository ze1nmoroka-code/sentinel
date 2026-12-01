import pytest

from sentinel.dependencies import Dependency, audit_dependencies, parse_dependencies
from sentinel.models import Source


@pytest.mark.parametrize(
    "path,text,ecosystem",
    [
        ("requirements.txt", "requests==2.31.0", "PyPI"),
        ("pyproject.toml", '[project]\ndependencies=["requests==2.31.0"]', "PyPI"),
        ("package.json", '{"dependencies":{"express":"4.17.1"}}', "npm"),
        ("package-lock.json", '{"packages":{"node_modules/express":{"version":"4.17.1"}}}', "npm"),
        ("Cargo.toml", '[dependencies]\nserde="=1.0.0"', "crates.io"),
        (
            "Cargo.lock",
            '[[package]]\nname="serde"\nversion="1.0.0"\nsource="registry+https://github.com/rust-lang/crates.io-index"',
            "crates.io",
        ),
        ("go.mod", "module app\nrequire golang.org/x/text v0.3.0", "Go"),
        ("composer.json", '{"require":{"symfony/http-foundation":"3.4.0"}}', "Packagist"),
        ("Gemfile", 'gem "rails", "5.0.0"', "RubyGems"),
    ],
)
def test_manifests(path, text, ecosystem):
    deps, warnings = parse_dependencies(Source(path=path, text=text))
    assert len(deps) == 1
    assert deps[0].ecosystem == ecosystem
    assert not warnings


def test_ranges_not_sent():
    deps, warnings = parse_dependencies(
        Source(
            path="package.json",
            text='{"dependencies":{"lib":"^1.0.0","other":"https://token@example.invalid/pkg"}}',
        )
    )
    assert not deps and warnings
    deps, warnings = parse_dependencies(Source(path="package.json", text='{"dependencies":{"lib":"1.2"}}'))
    assert not deps and warnings


def test_osv_payload_and_offline(monkeypatch):
    def request(url, data):
        assert data == {
            "queries": [{"package": {"ecosystem": "PyPI", "name": "requests"}, "version": "2.0.0"}]
        }
        return {"results": [{"vulns": [{"id": "GHSA-test-1234"}]}]}

    monkeypatch.setattr("sentinel.dependencies.request_json", request)
    dep = Dependency("PyPI", "requests", "2.0.0", "requirements.txt")
    result, warnings = audit_dependencies([dep])
    assert len(result) == 1 and not warnings

    def failed(*args, **kwargs):
        raise ValueError("offline")

    monkeypatch.setattr("sentinel.dependencies.request_json", failed)
    assert audit_dependencies([dep])[1]
