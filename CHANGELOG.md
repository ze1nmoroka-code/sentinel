# Sentinel research revision

## 0.2.0

- Open a command prompt with `sentinel`. Paste a GitHub URL or use `/scan`, and type `/help` for a command list.
- Run `/demo` for a local synthetic finding that requires no network or credentials.
- Download standalone packages for Windows x64, Linux x64, and Apple Silicon or Intel macOS.
- Interactive scans check current files for secrets. The command-line scan retains its existing history and output options.


The baseline commit imports the supplied source archive. The history bundle contains the baseline and the changes. The commands below run from the revised repository.

| Issue | Reproduction | Before | After |
| --- | --- | --- | --- |
| A1 | `python -m pytest -q tests/test_regressions.py -k distinct_locations` | Same-line AWS hits shared a deduplication key. YAML hits used line 1. | Two AWS coordinates, columns 1 and 22. The two YAML findings have lines 1 and 2. |
| A2 | `python -m pytest -q tests/test_regressions.py -k unchanged_blob` | Working tree plus five full committed scans produced six copies of the same key. | One finding with the oldest and newest observed commit IDs. Snapshot metadata is still enumerated per revision. |
| A3 | `python bench/history.py` | 25.5178 s, 400 working-tree files plus 1,200 committed files. | 0.2049 s, 400 working-tree files plus 800 committed files. These are single wall-clock observations on the same 400-file, three-commit workload. |
| A4 | `python -m pytest -q tests/test_regressions.py -k timeout` | Source timeout discarded the report. History time limits could be reported as unavailable. | Simulated timeout preserves one finding and returns exit 3 with limited coverage. |
| A5 | `python -m pytest -q tests/test_regressions.py -k "legacy_encodings or oversize"` | Legacy text and large files were skipped. Some warnings had no path. | The encoding fixture yields two findings by default and three with vendor enabled. Both sample ends yield findings on a large local file, plus exit 3. Committed oversized blobs remain excluded. |
| A6 | `python -m pytest -q tests/test_regressions.py -k state_write` | Simulated state write failure yielded exit 2 and no JSON. | The scan yields JSON and a warning. `--no-save` disables the write. |
| A7 | `python -m pytest -q tests/test_regressions.py -k score` | Repeats multiplied penalties. | One and ten occurrences of the same high-severity rule both score 45. Incomplete scans return exit 3 and score at most 50. |
| B | `python -m pytest -q tests/test_regressions.py -k "secret_context or hint"` | Typed fields, empty-user Redis credentials and PGP headers were missed. Metadata generated noise. | The combined fixture emits three expected hits on lines 1, 5 and 6. Masked hints are opt-in. Results before the heuristic revision and after the full set of changes are in `bench/results/`. |
| C | `python -m pytest -q tests/test_regressions.py -k common_noise` | Ordinary fetch calls, docs, templates and stubs introduced noise. | The regression emits five expected findings, including two mutable Docker images, two unsafe Python APIs and one LOW install hook. |
| D | `python -m pytest -q tests/test_network.py tests/test_regressions.py -k "rename or short_sha or controls"` | Remote abbreviated SHAs proceeded to acquisition. Redirects failed and invisible display controls survived. | Short remote SHAs fail before a request. A validated GitHub API redirect succeeds in a mocked test. Display and HTML strip Unicode control characters. Report history sorts newest first and the report version comes from the package. |
| E | `python -m pytest -q tests/test_bench.py` and commands in `bench/README.md` | No comparable synthetic benchmark was included. | Same-corpus comparison, one-to-one location matching, per-type tables, CSVs and an error review sheet. |

The reference timings use Python 3.12 on the delivery environment with dependency queries disabled. To reproduce the history baseline, extract or check out commit `3265839` and set `PYTHONPATH` to its `src` while running the revised `bench/history.py`. Timing differences vary with hardware, Git and repository content.

Remaining coverage gaps include encoded or dynamically assembled credentials, large committed blobs and detection rules that do not follow aliases or data flow. Git history deduplication keys on path and content, so an identical blob at two different paths can be processed twice. This preserves path-sensitive rules. The network redirect regression uses a mocked API, and the synthetic benchmark does not exercise live GitHub fetches.

## Frozen split study

| Item | Before | After | Reproduction |
| --- | --- | --- | --- |
| 0 | Single hand-designed seed | Separate seeded DEV and frozen TEST, varied layouts and labelled negative lines | `python -m pytest -q tests/test_bench_frozen.py` |
| 1 | File and line matching | Strict, loose and shared-type views, Wilson intervals, per-seed outputs and pinned default/extra Gitleaks configurations | `python -m pytest -q tests/test_bench.py`; commands in `bench/README.md` |
| 2.1 | Four provider formats missing | Slack, SendGrid, npm and PyPI detections | `python -m pytest -q tests/test_secret_improvements.py -k provider` |
| 2.2 | Hash-length values discarded | Hex checked with field context and entropy | `python -m pytest -q tests/test_secret_improvements.py -k hex` |
| 2.3 | Multiword passphrases discarded | Password and secret fields allow plausible passphrases and filter instructional text | `python -m pytest -q tests/test_secret_improvements.py -k passphrase` |
| 2.4 | Low-entropy mixed passwords discarded | Mixed-class password literals accepted with a centralized exact dummy list | `python -m pytest -q tests/test_secret_improvements.py -k "entropy or dummy"` |
| 2.5 | Several plaintext declaration forms missed | Shell, Docker, Compose and Kubernetes plaintext covered, with a LOW Kubernetes manifest hint | `python -m pytest -q tests/test_secret_improvements.py -k "forms or kubernetes"` |
| 2.6 | Spaces in some config values missed | CRLF and inline-comment cases covered across INI, properties, CONF, CFG and TOML | `python -m pytest -q tests/test_secret_improvements.py -k spaces` |
| 2.7 | URL-safe final hyphens could cause misses | Full-alphabet boundary on formats that permit hyphens | `python -m pytest -q tests/test_secret_improvements.py -k urlsafe` |
| 3 | Normal history depth produced limited coverage | Depth is normal scope. Actual incomplete scans retain code 3 and a capped score | `python -m pytest -q tests/test_regressions.py -k "history_depth or timeout or exclusions"` |
| 4 | Single small benchmark report | Script-generated final TEST and DEV summaries, error review and limitations | `python bench/summarize.py` |

Measured DEV changes and the rejected boundary trial are recorded in [bench/DEV_LOG.md](bench/DEV_LOG.md).

## Third study

- Database URL detection limits credentials to the authority, so an email in a query no longer produces a credential hit.
- Description and prompt fields are filtered as metadata. Quoted literals keep embedded escaped delimiters.
- Base64 literals in credential fields are evaluated even when their first character is a slash. Common absolute file paths remain excluded.
- Required markers skip irrelevant regex passes. Results on newly frozen synthetic TEST seeds are documented in [bench/SUMMARY-v3.md](bench/SUMMARY-v3.md). The test corpus was frozen before detector changes.

Run `python -m pytest -q tests/test_secret_robustness.py tests/test_bench_frozen.py` for the targeted regressions and manifest check.

## External evaluation follow-up

- Added bounded Hugging Face, Shopify, DigitalOcean and Databricks format rules, based on upstream rule shapes. The checks establish shape only. Run `python -m pytest -q tests/test_provider_expansion.py`.

- Added offline-capable local `--staged` and `--diff A..B` scans plus a pre-commit hook definition. These modes read changed blobs from Git and do not scan unrelated history. Run `python -m pytest -q tests/test_git_scopes.py`.

- Added an upstream fixture pilot with offline comparisons against three tools, independent location and type counts, and ten measured invocations over 50,000 benign files. See [reproduction](bench/EXTERNAL.md).
- Added adversarial-input checks for mixed bytes, minification, large lines and YAML aliases. Run `python -m pytest -q tests/test_secret_properties.py`.

## External scale-up

- Added Bedrock long-lived detection, generic URL basic-auth detection with placeholder suppression, and low-confidence AWS documentation example findings. Run `python -m pytest -q tests/test_external_dev.py`.
- Reduced filesystem traversal and regex overhead. See the paired profiles and the 50,000-file timing run in [bench/SCALE.md](bench/SCALE.md).
- Added a native child-RSS launcher, a thresholded DEV view, a hashed candidate inventory and paired-review agreement calculation. Run `python -m pytest -q tests/test_external_scale.py`. The independent HOLDOUT remains unmeasured.

- Applied example-pair suppression to database URIs, added a configurable password minimum, and allowed UUID-shaped values in explicit token/API key fields. Added bounded recovery of adjacent provider-token literals and one layer of credential-field base64/hex. Reproduce with `python -m pytest -q tests/test_dev_gate.py tests/test_external_dev.py tests/test_provider_expansion.py`.
- Added hash-verified four-scanner wheel adjudication and blind reviewer packets. Run `python -m pytest -q tests/test_external_pool.py` and see [the review gate](bench/HUMAN_REVIEW.md).

## Offline release follow-up

- Expanded provider shape and contextual checks, PEM body recognition, optional legacy checksum confidence and credential-specific rotation advice.
- Added explicit baseline, ignore, inline suppression and constrained TOML rule policies. Added an offline SARIF composite action.
- Deferred YAML and dependency imports on secrets-only startup. Added a native-free child RSS measurement path and a fresh 50,000-file timing run.
- Kept the external sample in its existing unreviewed state and documented limits without opening a holdout.
