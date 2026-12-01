# Sentinel synthetic secret detection benchmark

Read [PROTOCOL.md](PROTOCOL.md) before using TEST. These commands run the full DEV split using Sentinel and Gitleaks 8.24.3.

```sh
python -m pip install -e .
python bench/generate.py /tmp/sentinel-dev --split dev
python bench/run.py /tmp/sentinel-dev /tmp/sentinel-results --split dev --gitleaks /path/to/gitleaks
```

Pass `--seed` to generate one seed in its assigned split. By default, each seed contains 300 positive annotations and 600 designated negative lines. Files are synthetic. Annotations remain outside the scanned directory. TEST also requires `--blind`, verifies the complete frozen manifest and refuses to overwrite a result with the same label.

Both tools scan an identical temporary directory. Sentinel uses secrets-only mode with no history and no report persistence. The runner measures ten invocations per tool over the whole split and reports the median elapsed time including startup and report production. CSV includes per-seed and aggregate type results. Markdown includes aggregate per-type results and per-seed totals.

Strict matching requires file, physical line and a compatible rule according to [taxonomy.json](taxonomy.json). Loose matching requires file and line only. Both use one-to-one matching. The shared-format view restricts labels and predictions to types declared supported by Sentinel and Gitleaks default. Unmapped rules may produce false positives and unsupported labels remain in the main recall denominator.

The false-positive rate counts errors on the designated negative lines only. Duplicate or wrong-type hits on positive lines still count toward total FP and precision. The Wilson intervals describe binomial sampling uncertainty for the observed decisions. Correlated fixture styles, repeated negative templates and tool bias limit their interpretation.

The extra Gitleaks configuration extends defaults with a context-independent Telegram shape and assignment-based hex detection. Both rules are in [gitleaks-extra.toml](gitleaks-extra.toml). Overlapping predictions can reduce strict precision under the same one-to-one scoring used for Sentinel.

`python bench/history.py` is a separate performance check for a local Git repository with 400 files and three commits. It measures scan time after setup. Set `PYTHONPATH` to the baseline checkout's `src` to compare revisions.

## Third study reproduction

The default seed sets now generate the third study described in [PROTOCOL.md](PROTOCOL.md).
After a single blinded evaluation, `python bench/summarize_v3.py` generates the third study summary from the CSVs. Use label `V3-FINAL` for both DEV and TEST runs. The preceding study can be reproduced from Git revision `2203aad`.
