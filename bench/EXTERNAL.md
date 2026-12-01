# External pilot and reproduction

The pilot establishes a baseline for the detector at revision `c9f61c8`. The following uses that source with the current measurement harness. Run from the repository root on Linux.

```sh
python -m pip install -e '.[dev]'
baseline="$(mktemp -d)"
git archive c9f61c8 src | tar -xf - -C "$baseline"
fixture="$(mktemp)"
curl -fsSL https://raw.githubusercontent.com/trufflesecurity/trufflehog/fd43a8805ec64ad285726735dbb09b7555a42b3c/pkg/detectors/uri/uri_test.go -o "$fixture"
PYTHONPATH="$baseline/src" python bench/external/run.py \
  --gitleaks /path/to/gitleaks-8.30.1 \
  --trufflehog-fixture "$fixture" \
  --trufflehog /path/to/trufflehog-3.100.1 \
  --detect-secrets /path/to/detect-secrets \
  --files 50000 --runs 10 --output /tmp/sentinel-external-report
```

Install detect-secrets 1.5.0 for the pinned comparison. Gitleaks uses its default configuration. Both TruffleHog and detect-secrets use their no-verification flags. Scan logs and candidate values are excluded from the published results. Use `--files 0` for just the location/type evaluation. Independent executables are required and builds must be trusted.

| Labelled type | Sentinel | Gitleaks | TruffleHog | detect-secrets |
| --- | --- | --- | --- | --- |
| Bedrock example | Miss | Hit | Miss | Miss |
| URI with userinfo | Miss | Miss | Hit | Hit |
| AWS documentation placeholder | Flagged | Clear | Clear | Flagged |

The [fixture provenance](external/PROVENANCE.md) gives the labelling rule and source for every location. The [generated baseline](results/external/external-pilot.md) contains measured counts and timing. The JSON adds fixture-group bootstrap percentiles and each timed observation. The comparison is a small external pilot. Its observed errors are development material in the next evaluation cycle. A larger separately selected holdout is still needed to evaluate the follow-up detector.
