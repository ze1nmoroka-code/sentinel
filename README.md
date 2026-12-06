# Sentinel

Sentinel is a research scanner focused on recall for credentials in generic contexts. External accuracy evaluation is unfinished. The available external data comprises a four-example DEV pilot and 1,039 pooled positions awaiting classification. These figures do not establish precision or recall on unseen repositories. See the [release DEV rerun](bench/results/release/pilot/external-pilot.md), [pilot reproduction](bench/EXTERNAL.md) and [pool reproduction](bench/HUMAN_REVIEW.md). The synthetic suites are separate [regression studies](bench/README.md).

## External pilot and limits

| Aspect | Sentinel | Gitleaks / TruffleHog |
| --- | --- | --- |
| Provider coverage on the original DEV pilot | Missed the labelled Bedrock and URI examples in the baseline revision. Follow-up DEV tests now cover Bedrock and non-placeholder userinfo. | Gitleaks detected the Bedrock example. TruffleHog detected the URI example. |
| Credential validation | Offline shape, context and selected checksum checks. Live verification is unavailable. | TruffleHog offers verification, which was disabled in the pilot. Reproduce that setting with the linked pilot command. |
| Speed | Median 1.506 s on 50,000 benign files, 1.17× the Gitleaks time in the [10-run release comparison](bench/results/release/timing.json). | Gitleaks median 1.291 s in the same run. TruffleHog median 2.462 s in the earlier [timing trial](bench/results/external-scale-dev/external-pilot.md). |

Run the latest offline timing comparison on Linux:

```sh
python -m pip install -e '.[dev]'
python -m bench.external.release_timing --gitleaks /path/to/gitleaks --tree /tmp/sentinel-benign-tree
```

The launchers measure individual children. With no `cc`, a fresh, small Python process runs `wait4`. Tiny children may inherit that helper’s RSS floor. Neither launcher measures detached descendants. See [limitations](bench/LIMITATIONS.md).

## Install and scan

Download the `.whl` file from [GitHub Releases](https://github.com/ze1nmoroka-code/sentinel/releases).
The same wheel installs on Windows, Linux, and macOS with Python 3.12 or newer.
Run these commands in the download directory. On Windows, use `py -3` if `python` is unavailable.

```sh
python -m pip install sentinel_security_cli-0.1.0-py3-none-any.whl
sentinel version
```

To install from a checkout and try the scanner:

```sh
python -m pip install .
sentinel version
sentinel scan . --secrets-only --offline --no-history --no-save
sentinel scan . --staged --secrets-only --offline --no-save
sentinel scan . --diff "$(git rev-parse HEAD^)..HEAD" --secrets-only --offline --no-save
sentinel scan . --secrets-only --offline --no-history --no-save --format sarif --output sentinel.sarif
```

Staged scans read Git index blobs. Diff scans inspect changed blobs from the right-hand revision. Both scan whole changed blobs, which can include unchanged lines. Exit codes are 0 for no findings requiring attention, 1 for findings requiring attention, 2 for a command or input error, and 3 for an incomplete scan. Exercise these paths with `python -m pytest -q tests/test_git_scopes.py tests/test_cli_reports.py`.

## Operator-controlled policy

```sh
sentinel scan . --offline --no-history --no-save --write-baseline baseline.json
sentinel scan . --offline --no-history --no-save --baseline baseline.json \
  --ignore-file .sentinelignore --inline-suppressions --rules rules.toml
```

Load only policy files you trust. These options are explicit, including the ignore file. Its syntax is one case-sensitive glob per line over relative paths. An inline directive uses `# sentinel:ignore secret/your-rule -- reason for the exception` with an exact rule and a reason. The baseline hashes rule and position metadata without credential values. A different value at the same position can still be suppressed. Re-create a baseline only after reviewing the findings it will hide.

Example `rules.toml`:

```toml
[[rules]]
id = "internal"
prefix = "internal_"
pattern = "[A-Za-z0-9]{24,32}"
```

Custom rules accept one literal prefix and one bounded character class. Nested repetition, alternatives, lookarounds and backreferences are outside this syntax. Reproduce policy checks with `python -m pytest -q tests/test_scan_policy.py`. Reproduce provider-format, checksum, redaction and rotation guidance checks with `python -m pytest -q tests/test_provider_expansion.py tests/test_provider_release.py tests/test_release_runtime.py`.

## CI integration

The [pre-commit hook definition](.pre-commit-hooks.yaml) scans the index. The [composite action](action.yml) runs the offline scan and writes `sentinel.sarif`. Pin Sentinel to a reviewed commit in your CI. SARIF creation can be checked with the CLI command above and the local tests. A hosted action run and SARIF upload are unverified.

GitLab example for a checkout with both revisions fetched and Sentinel installed:

```yaml
secret_scan:
  script:
    - sentinel scan . --diff "${CI_MERGE_REQUEST_DIFF_BASE_SHA}..${CI_COMMIT_SHA}" --secrets-only --offline --no-save --format sarif --output sentinel.sarif
  artifacts:
    when: always
    paths: [sentinel.sarif]
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
```

## Local validation

```sh
python -m pytest -q
ruff check .
ruff format --check .
python -m build
```

See [VALIDATION.md](VALIDATION.md) for measured Linux checks, the platform-specific dependency lock and the audit and SBOM commands.
