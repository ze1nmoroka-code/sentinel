import base64

import pytest

from sentinel.config import Settings
from sentinel.detectors.secrets import SecretDetector
from sentinel.engine import scan
from sentinel.models import Source

TOKEN = "ghp_" + "Ab3z" * 9


def rules(text):
    return [f.rule for f in SecretDetector().scan(Source(path="settings.py", text=text))]


def test_database_placeholder_is_also_suppressed():
    assert rules('dsn = "postgres://user:pass@db.invalid"') == []
    assert rules('dsn = "amqps://operator:Good5pass@host.invalid"') == ["secret/basic-auth"]
    assert rules('dsn = "https://host.invalid:443?email=a@host.invalid"') == []


def test_configured_short_password(tmp_path):
    (tmp_path / "settings.py").write_text('password = "aB5!"\n')
    assert not scan(str(tmp_path), Settings(), history=False, secrets_only=True).findings
    result = scan(str(tmp_path), Settings(minimum_password_length=4), history=False, secrets_only=True)
    assert [f.rule for f in result.findings] == ["secret/hardcoded-credential"]


def test_uuid_in_explicit_token_fields():
    value = "550e8400-e29b-41d4-a716-446655440000"
    assert rules(f'ACCESS_TOKEN = "{value}"') == ["secret/hardcoded-credential"]
    assert rules(f'API_KEY_ID = "{value}"') == []


@pytest.mark.parametrize("separator", [" + ", " +\n    ", "\n    "])
def test_concatenation(separator):
    assert rules(f'secret = ("{TOKEN[:4]}"{separator}"{TOKEN[4:]}")') == ["secret/github-token"]


def test_explicit_credential_field_decodes_exactly_one_layer():
    for encoded in (TOKEN.encode().hex(), base64.b64encode(TOKEN.encode()).decode()):
        assert rules(f'token = "{encoded}"') == ["secret/github-token"]
    doubled = base64.b64encode(base64.b64encode(TOKEN.encode())).decode()
    assert "secret/github-token" not in rules(f'token = "{doubled}"')
    assert not rules(f'payload = "{TOKEN.encode().hex()}"')
