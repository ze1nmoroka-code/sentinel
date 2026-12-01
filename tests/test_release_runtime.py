import os
import sys

import pytest

from bench.external.run import invoke
from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Source


@pytest.mark.skipif(sys.platform != "linux", reason="Linux wait4 measurements")
def test_rss_fallback_without_compiler(tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", "")
    out, elapsed, rss = invoke([sys.executable, "-c", "print('ok')"], tmp_path, os.environ, (0,))
    assert out == b"ok\n"
    assert elapsed > 0
    assert rss > 0


def test_rotation_is_provider_specific():
    text = "AKIA0123456789ABCDEF\n" + "lin_api_" + "Ab3Z" * 10
    findings = SecretDetector().scan(Source(path="config.txt", text=text))
    advice = {result.rule: result.recommendation for result in findings}
    assert "IAM" in advice["secret/aws-access-key"]
    assert "Linear" in advice["secret/linear-token"]


def test_legacy_crc32_checksum_is_additional_evidence():
    from zlib import crc32

    body = "30" * 15
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    value = crc32(body.encode())
    checksum = ""
    for _ in range(6):
        value, digit = divmod(value, 62)
        checksum = alphabet[digit] + checksum
    scanner = SecretDetector()
    for prefix in ("ghp_", "npm_"):
        good = scanner.scan(Source(path="config.txt", text=prefix + body + checksum))[0]
        mutated = "1" if checksum[-1] != "1" else "2"
        bad = scanner.scan(Source(path="config.txt", text=prefix + body + checksum[:-1] + mutated))[0]
        assert good.confidence > bad.confidence
        assert "CRC32" in good.explanation


def test_secrets_only_startup_defers_yaml_and_dependency_modules():
    import subprocess

    subprocess.run(
        [
            sys.executable,
            "-c",
            "import sys; import sentinel.engine; assert 'yaml' not in sys.modules; "
            "assert 'sentinel.dependencies' not in sys.modules",
        ],
        check=True,
        timeout=15,
    )


def test_large_minified_source_completes_within_budget():
    import subprocess

    subprocess.run(
        [
            sys.executable,
            "-c",
            "from sentinel.detectors.secrets import SecretDetector; "
            "from sentinel.models import Source; "
            "text = ('const title = release;' * 10000) + 'https://host.invalid/path'; "
            "assert not SecretDetector().scan(Source(path='bundle.js', text=text))",
        ],
        check=True,
        timeout=12,
    )


def test_code_colons_do_not_trigger_telegram_regex(monkeypatch):
    from sentinel.detectors.secrets import COMPILED

    class UnexpectedMatch:
        def finditer(self, _line):
            pytest.fail("Unnecessary Telegram regex pass")

    monkeypatch.setitem(COMPILED, "telegram-token", UnexpectedMatch())
    assert not SecretDetector().scan(Source(path="parser.py", text="def parse(value):\n    return value\n"))
