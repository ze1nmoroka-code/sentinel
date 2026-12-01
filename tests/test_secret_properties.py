from hypothesis import given, settings
from hypothesis import strategies as st

from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Source
from sentinel.repository import decode_source


@settings(max_examples=60, deadline=None)
@given(st.binary(max_size=4096))
def test_binary_or_decoded_text_has_a_safe_scan(data):
    source = decode_source("fixture.yaml", data, [])
    if source is not None:
        for finding in SecretDetector().scan(source):
            assert 1 <= finding.line <= len(source.text.split("\n"))
            assert finding.evidence == "[REDACTED]"


@settings(max_examples=40, deadline=None)
@given(st.text(alphabet="abcdef0123456789:=-_. /", max_size=240))
def test_known_synthetic_token_survives_minification(prefix):
    text = prefix + ';"token":"AKIA0123456789ABCDEF";'
    findings = SecretDetector().scan(Source(path="minified.js", text=text))
    assert any(f.rule == "secret/aws-access-key" for f in findings)


def test_large_plain_line_and_cyclic_yaml_remain_scanable():
    scanner = SecretDetector()
    assert not scanner.scan(Source(path="minified.js", text="a" * 250000))
    assert not scanner.scan(Source(path="fixture.yaml", text="kind: Secret\ndata: &self {alias: *self}\n"))
