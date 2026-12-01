# Offline release summary

## External evaluation

The release repeats the four-example DEV pilot. Sentinel produces 1 true positive, 1 false positive and 1 false negative before thresholding. Its thresholded view produces 1 true positive, no false positives and 1 false negative. The retained miss is the explicitly illustrative `username:password` URI that the upstream fixture labels positive. See the [DEV results](results/release/pilot/external-pilot.md) and [reproduction](EXTERNAL.md). The 1,039 pooled coordinates remain unlabelled. Manual review and an independent HOLDOUT were skipped by request. No general precision, recall or provider-coverage ranking is inferred.

## Throughput

The [release data](results/release/timing.json) contains ten runs per tool on the same 50,000 benign files, with tool order alternated. Median times are 1.506 seconds for Sentinel and 1.291 seconds for Gitleaks 8.30.1, a ratio of 1.17. Maximum recorded child RSS was 27.5 MiB and 124.7 MiB respectively. The earlier external scale DEV run measured 2.244 seconds for Sentinel on this type of workload. The runs occurred separately. The clock measurements include process startup and filesystem effects.

```sh
python -m bench.external.release_timing --gitleaks /path/to/gitleaks --tree /tmp/sentinel-benign-tree
PYTHONPATH="$PWD/src:$PWD" python bench/external/profile_scan.py /tmp/profile.txt /tmp/sentinel-profile-tree
```

The release retains marker prefiltering and defers parser and dependency imports on secrets-only startup. Single-process scanning met the specified target on this workload. No process pool or cold-cache trial was added.

## Reproduction

```sh
python -m pytest -q
ruff check .
ruff format --check .
python -m build
pip-audit --require-hashes -r validation/runtime-linux-py312.lock
```

See [operator instructions](../README.md) for baseline, ignore, inline suppression, custom TOML rules, local CI artifacts and rotation guidance. See [limitations](LIMITATIONS.md) for incomplete provider variants, live verification and hosted CI status.
