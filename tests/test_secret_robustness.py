import json

from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Source


def detect(text, path="config.json", *, show_hint=False):
    return SecretDetector(show_hint=show_hint).scan(Source(path=path, text=text))


def test_database_credential_must_be_in_authority():
    assert not detect('DB="postgres://database.invalid:5432?contact=ops@team.invalid"', "app.env")
    findings = detect('DB="postgres://worker:Synthetic7%3FPass@db.invalid:5432?mode=readonly"', "app.env")
    assert [f.rule for f in findings] == ["secret/database-credentials"]


def test_quoted_password_retains_embedded_quotes_and_position():
    payload = json.dumps({"password": "Synthetic7\"Quote'Pass"})
    findings = detect(payload, show_hint=True)
    assert [(f.rule, f.column) for f in findings] == [
        ("secret/hardcoded-credential", payload.index("Synthetic") + 1)
    ]
    assert findings[0].evidence == f"Sy…ss ({len(payload.split(chr(58), 1)[1].strip()[1:-2])} chars)"


def test_description_is_metadata():
    assert not detect(json.dumps({"token_description": "Request authentication from the service."}))


def test_base64_with_leading_slash_and_absolute_path():
    import base64

    encoded = base64.b64encode(bytes.fromhex("fc8071a3dfe925015c68be023b9cda56184b6e71acd96399")).decode()
    assert encoded.startswith("/")
    assert [f.rule for f in detect(json.dumps({"api_key": encoded}))] == ["secret/hardcoded-credential"]
    assert not detect(json.dumps({"api_key": "/etc/service/configuration/key.pem"}))


def test_fine_grained_token_passes_marker_prefilter():
    token = "github_pat_" + ("aB9_" * 21)[:82]
    assert [f.rule for f in detect(token, "notes.txt")] == ["secret/github-token"]
