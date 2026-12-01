import sys
from pathlib import Path

import pytest

from bench.external.agreement import kappa
from bench.external.run import invoke


def test_agreement_corrects_for_chance():
    left = {"reviewer": "first", "labels": dict(a="positive", b="negative", c="positive", d="negative")}
    right = {"reviewer": "second", "labels": dict(a="positive", b="negative", c="negative", d="negative")}
    result = kappa(left, right, minimum=4)
    assert result["observed_agreement"] == 0.75
    assert result["cohens_kappa"] == 0.5
    with pytest.raises(ValueError, match="different"):
        kappa(left, left, minimum=4)


@pytest.mark.skipif(sys.platform != "linux", reason="Linux native RSS launcher")
def test_rss_is_for_child_not_python_harness(tmp_path):
    import os
    import shutil

    if not shutil.which("cc") or not Path("/bin/true").exists():
        pytest.skip("native launcher test requires cc and true")
    held = bytearray(24 * 1024 * 1024)
    _, _, small = invoke(["/bin/true"], tmp_path, os.environ, (0,))
    _, _, larger = invoke(
        [sys.executable, "-c", "x = bytearray(40 * 1024 * 1024); print(len(x))"], tmp_path, os.environ, (0,)
    )
    assert held[-1] == 0
    assert small < 20
    assert larger > small + 35
