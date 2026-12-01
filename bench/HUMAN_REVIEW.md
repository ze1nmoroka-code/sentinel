# External evaluation at the human review gate

The preceding four-line accuracy numbers remain DEV pilot measurements. No new HOLDOUT was frozen or opened. This follow-up runs the four scanners on all 264,641 admitted candidate lines from 1,009 files in 36 Python wheels and creates an anonymized review packet. The before/after DEV regressions cover example URI pairs, configurable short passwords, explicit UUID-shaped credential fields, adjacent fragments and one level of decoding. The minimum password length remains eight unless configured.

Run on Linux from the project root. Versions for the measured run were Gitleaks 8.30.1, TruffleHog 3.100.1 and detect-secrets 1.5.0. Gitleaks uses default configuration. TruffleHog and detect-secrets run without credential verification.

```sh
python -m pip download --require-hashes --no-deps --only-binary=:all: \
  -r bench/external/candidate-wheels.lock -d /tmp/sentinel-review-wheels
python -m bench.external.pool /tmp/sentinel-review-wheels /tmp/sentinel-review-work \
  --gitleaks /path/to/gitleaks --trufflehog /path/to/trufflehog \
  --detect-secrets /path/to/detect-secrets
python -m pytest -q tests/test_dev_gate.py tests/test_external_dev.py tests/test_external_pool.py
```

The [blinded packets](results/adjudication/REVIEW.md) contain only IDs, paths and line numbers plus blank classifications. The location union holds 39 positions. The separately sampled 1,000 locations bring the review batch to 1,039. The second reviewer receives a fixed subset of 100. The coordinator-only file is regenerated locally and is not in the review packet.

No precision, recall, FP rate, kappa or Wilson interval can be derived before human labels. Single-run collection times are merely descriptive and do not fulfill the timing protocol. npm, Go and Docker/CI augmentation remains pending, as do 300 validated positive locations and at least 30 groups in a true HOLDOUT. This revision does not implement the remaining provider/checksum list, alternative RSS measurement, product changes or platform CI acceptance.
