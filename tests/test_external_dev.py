import pytest

from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Source


def findings(text):
    return SecretDetector().scan(Source(path="config.txt", text=text))


def test_bedrock_long_lived_shape():
    token = "ABSK" + "A9b3C7d1" * 15
    assert [item.rule for item in findings(token)] == ["secret/aws-bedrock-key"]
    assert not findings(token + "Z" * 160)


@pytest.mark.parametrize("scheme", ["http", "https", "ftp", "custom+transport"])
def test_basic_auth_urls(scheme):
    assert [item.rule for item in findings(f"{scheme}://operator:P%40ss%21x2@host.invalid/v1")] == [
        "secret/basic-auth"
    ]
    assert not findings(f"{scheme}://username:password@host.invalid")
    assert not findings(f"{scheme}://host.invalid:443?contact=ops@host.invalid")


def test_aws_documentation_example_has_low_confidence():
    result = findings("AKIAIOSFODNN7EXAMPLE")
    assert [(item.severity, item.confidence) for item in result] == [("LOW", 0.35)]
    assert findings("AKIA0123456789ABCDEF")[0].severity == "HIGH"


def test_database_url_is_not_reported_twice():
    assert [item.rule for item in findings("postgres://operator:Local%40pass@host.invalid")] == [
        "secret/database-credentials"
    ]
