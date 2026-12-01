import pytest

from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Source


@pytest.mark.parametrize(
    "prefix,suffix,rule",
    [
        ("hf_", "AbCdE" * 6 + "FgHi", "huggingface-token"),
        ("shpat_", "10eaf9c4" * 4, "shopify-token"),
        ("shpca_", "c45ef2db" * 4, "shopify-token"),
        ("dop_v1_", "5f9b13ea" * 8, "digitalocean-token"),
        ("dapi", "78f2a0de" * 4 + "-1", "databricks-token"),
    ],
)
def test_exact_provider_shape_and_overlong_negative(prefix, suffix, rule):
    def scan(value):
        return [f.rule for f in SecretDetector().scan(Source(path="config.txt", text=value))]

    token = prefix + suffix
    assert scan(token) == [f"secret/{rule}"]
    assert scan(token + "Z") == []
