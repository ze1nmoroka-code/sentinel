import pytest

from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Source


def rules(text, path="settings.env"):
    return [finding.rule for finding in SecretDetector().scan(Source(path=path, text=text))]


@pytest.mark.parametrize(
    "rule,positive,negative",
    [
        ("slack-token", "xoxb-345678901234-Ab17Cd28Ef39Gh40", "xoxb-345-short"),
        ("sendgrid-token", "SG." + "aB" * 11 + "." + "3n" * 21 + "X", "SG." + "aB" * 11 + ".short"),
        ("npm-token", "npm_" + "a7B0" * 9, "npm_" + "a7B0" * 9 + "X"),
        ("pypi-token", "pypi-AgEI" + "Q2Rp" * 18, "pypi-AgEI-short"),
    ],
)
def test_provider_format_and_near_miss(rule, positive, negative):
    assert rules(positive, "notes.txt") == [f"secret/{rule}"]
    assert rules(negative, "notes.txt") == []


@pytest.mark.parametrize("length", [32, 40, 64])
def test_hex_secret_context(length):
    value = ("f197a04cd6e382b5" * 4)[:length]
    assert rules(f'api_key="{value}"') == ["secret/hardcoded-credential"]
    for field in ("secret_checksum", "password_sha256", "token_digest", "key_etag", "secret_commit"):
        assert rules(f'{field}="{value}"') == []


def test_passphrase_and_text_context():
    value = "bicycle-river-hammer"
    assert rules(f'password="{value}"') == ["secret/hardcoded-credential"]
    assert rules(f'client_secret="{value}"') == ["secret/hardcoded-credential"]
    assert rules(f'password_help="{value}"') == []
    assert rules('password="choose a password for the service"') == []
    assert rules('api_key="bicycle-river-hammer"') == []


@pytest.mark.parametrize("value", ["hunter2hunter2", "m4m4m4m4"])
def test_low_entropy_password_but_not_generic_token(value):
    assert rules(f'password="{value}"') == ["secret/hardcoded-credential"]
    assert rules(f'token="{value}"') == []


@pytest.mark.parametrize("value", ["password123", "qwerty123", "12345678", "********", "changeme"])
def test_dummy_passwords(value):
    assert rules(f'password="{value}"') == []


@pytest.mark.parametrize(
    "path,text",
    [
        ("Dockerfile", "ENV API_KEY Synthetic8AlphaBeta"),
        ("Dockerfile.dev", "ARG API_KEY=Synthetic8AlphaBeta"),
        ("configure.sh", "export API_KEY=Synthetic8AlphaBeta"),
        ("compose.yaml", "environment:\n  - API_KEY=Synthetic8AlphaBeta"),
        ("object.yml", "kind: Secret\nstringData:\n  arbitrary: Synthetic8AlphaBeta"),
    ],
)
def test_literal_configuration_forms(path, text):
    assert rules(text, path) == ["secret/hardcoded-credential"]


def test_kubernetes_encoded_data_is_only_a_hint():
    from sentinel.detectors.configuration import ConfigurationDetector

    source = Source(path="object.yml", text="kind: Secret\ndata:\n  token: ZmFrZVZhbHVlOTg3\n")
    assert rules(source.text, source.path) == []
    assert [(f.rule, f.severity) for f in ConfigurationDetector().scan(source)] == [
        ("config/kubernetes-secret", "LOW")
    ]


@pytest.mark.parametrize("extension", ["ini", "properties", "conf", "cfg", "toml"])
def test_spaces_crlf_and_inline_comment(extension):
    source = Source(path=f"service.{extension}", text="# runtime\r\npassword = Calm Meadow 42 # local\r\n")
    assert [(f.rule, f.line) for f in SecretDetector().scan(source)] == [("secret/hardcoded-credential", 2)]
    assert rules("password = changeme # local\r\n", source.path) == []


@pytest.mark.parametrize(
    "rule,prefix,length",
    [
        ("gitlab-token", "glpat-", 20),
        ("google-api-key", "AIza", 35),
        ("telegram-token", "1048583012:", 35),
        ("openai-key", "sk-proj-", 86),
    ],
)
def test_urlsafe_token_may_end_with_hyphen(rule, prefix, length):
    alphabet = "b6C9scEzYjtQ7pM2kuT_"
    value = prefix + (alphabet * 5)[: length - 1] + "-"
    assert rules(value, "notes.txt") == [f"secret/{rule}"]
