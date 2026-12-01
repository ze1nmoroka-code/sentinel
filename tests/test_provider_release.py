import base64

import pytest

from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Source

HEX = "a9c2D3e4" * 4
LOWER_HEX = HEX.lower()
UUID = "550e8400-e29b-41d4-a716-446655440000"
KEY = base64.b64encode(bytes(range(64))).decode()


def scan(text):
    return SecretDetector().scan(Source(path="config.env", text=text))


@pytest.mark.parametrize(
    "rule,positive,negative",
    [
        (
            "twilio-secret",
            f'TWILIO_AUTH_TOKEN="{LOWER_HEX}" TWILIO_ACCOUNT_SID=AC{LOWER_HEX}',
            f"TWILIO_ACCOUNT_SID=AC{LOWER_HEX}",
        ),
        (
            "azure-storage-key",
            f'AZURE_STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=demo;AccountKey={KEY};EndpointSuffix=core.windows.net"',
            "AccountKey=notbase64",
        ),
        (
            "azure-storage-sas",
            "https://demo.blob.core.windows.net/a?sv=2024-11-04&sp=r&sig=Abc123Zx%2B789QwErTyUiOp0123%3D",
            "https://demo.blob.core.windows.net/a?sv=2024-11-04&sp=r",
        ),
        ("heroku-token", f'HEROKU_API_KEY="{UUID}"', f'REQUEST_ID="{UUID}"'),
        ("square-token", "sq0atp-" + "Ab3Z" * 6, "sq0atp-Ab3Z"),
        ("cloudflare-token", 'CLOUDFLARE_API_TOKEN="' + "Ab3Z" * 10 + '"', 'CLOUDFLARE_API_TOKEN="short"'),
        ("datadog-token", f'DD_API_KEY="{LOWER_HEX}"', 'DD_API_KEY="short"'),
        ("sentry-token", "sntryu_" + LOWER_HEX * 2, "sntryu_" + LOWER_HEX),
        ("mailgun-token", f'MAILGUN_API_KEY="key-{LOWER_HEX}"', f'MAILGUN_PUBLIC_KEY="pubkey-{LOWER_HEX}"'),
        ("mailchimp-token", LOWER_HEX + "-us21", LOWER_HEX + "-eu21"),
        ("linear-token", "lin_api_" + "Ab3Z" * 10, "lin_api_Ab3Z"),
        ("notion-token", "ntn_" + "12345678901" + "Ab3Z" * 8 + "aaa", "ntn_12345678901Ab3Z"),
        ("dockerhub-token", "dckr_pat_" + "Ab3Z" * 6 + "abcd", "dckr_pat_Ab3Z"),
        ("atlassian-token", "ATATT3" + "Ab3Z" * 46 + "aa", "ATATT3Ab3Z"),
        ("gcp-oauth-token", "ya29." + "Ab3Z" * 16, "ya29.Ab3Z"),
        (
            "aws-secret-key",
            'AWS_ACCESS_KEY_ID=AKIA0123456789ABCDEF\nAWS_SECRET_ACCESS_KEY="' + "Az4b" * 10 + '"',
            'AWS_SECRET_ACCESS_KEY="' + "Az4b" * 10 + '"',
        ),
    ],
)
def test_release_provider_detection(rule, positive, negative):
    assert f"secret/{rule}" in {item.rule for item in scan(positive)}
    assert f"secret/{rule}" not in {item.rule for item in scan(negative)}


def test_pem_body_confirms_one_finding():
    text = (
        "-----BEGIN PRIVATE KEY-----\n"
        + base64.b64encode(bytes(range(48))).decode()
        + "\n-----END PRIVATE KEY-----"
    )
    matches = [f for f in scan(text) if f.rule == "secret/private-key"]
    assert len(matches) == 1
    assert matches[0].confidence == 0.99
    assert scan(text.replace("END PRIVATE", "END PUBLIC"))[0].confidence < 0.99
