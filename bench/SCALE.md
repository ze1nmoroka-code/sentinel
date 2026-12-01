# External benchmark scale-up

## Corpus status

The [candidate inventory](results/external-candidates.json) records SHA-256 hashes, versions, source URLs and upstream license evidence for **264,641 candidate lines in 36 public Python distributions**. Source contents are not redistributed. The [first review](results/external-candidates-review-1.json) marks 100 randomly sampled locations as having no visible credential on the sampled line. The review covers those lines only. It does not label all 264,641 lines as negative, and distribution groups are not a verified set of distinct upstream repositories.

The earlier two-positive pilot is DEV. The TruffleHog test file is referenced by commit and location. The runner extracts the needed line temporarily and verifies the existing manifest hash. No AGPL fixture content is shipped in this source snapshot. Archived synthetic TEST manifests are byte-for-byte unchanged. No new HOLDOUT was frozen or opened, and no independent holdout metrics or bootstrap intervals are reported. The corpus still needs at least 300 qualifying positives, adjudicated negatives and second-reviewer labels. Cohen’s kappa is unavailable until both label sets exist.

Reproduce the candidate inventory on the original Linux x86-64 / Python 3.12 platform:

```sh
python -m pip download --require-hashes --no-deps --only-binary=:all: \
  -r bench/external/candidate-wheels.lock -d /tmp/sentinel-review-wheels
python bench/external/admit_wheels.py /tmp/sentinel-review-wheels /tmp/candidates.json
python bench/external/agreement.py review1.json review2.json
```

The agreement command requires a second independently prepared file with the same location IDs. It validates sample size and computes chance-adjusted agreement for positive, negative and uncertain labels. A reviewer identifier does not itself prove independence.

## DEV and throughput

| Example | Original Sentinel | Updated Sentinel |
| --- | --- | --- |
| Bedrock long-lived example | Miss | Hit |
| URL with literal `username:password` | No finding | Suppressed explicitly as a placeholder pair |
| AWS access-key example ending in `EXAMPLE` | High-confidence finding | LOW, confidence 0.35 |
| Non-placeholder basic-auth URL (separate synthetic DEV examples) | Miss | Hit |

The upstream pilot labels its `username:password` example as a syntax-positive. The requested placeholder policy makes this a miss under the original label. The measured DEV threshold is confidence ≥ 0.8 or severity HIGH/CRITICAL. It gives Sentinel 1 TP, 0 FP, 1 FN, while the unfiltered view has 1 TP, 1 FP, 1 FN. Type errors are counted independently from location errors. FP per repository and repository bootstrap intervals are pending review of the external data. See [DEV accuracy](results/external-dev/external-pilot.md) and [50,000-file timing](results/external-scale-dev/external-pilot.md).

Synthetic 50,000-file median dropped from 3.545 s in the previous run to 2.244 s in the follow-up. Gitleaks measured 1.357 s in the follow-up, making Sentinel 1.65× slower on this tree. The profile fell from 7.705 s to 4.848 s with cProfile enabled. Most of the change comes from avoiding per-entry `Path.relative_to` and from skipping irrelevant regex work. This is a repeated benign Python-file workload and does not measure a real monorepo. The optimization did not use a process pool or a lazy import rewrite.

The native `cc`-built launcher waits for each scanner with `wait4`. Previously the scanner inherited a Python-fork high-water floor, so identical 30.5 MiB figures were inconclusive. The corrected run measured 30.6 MiB for Sentinel and 32.1 MiB for detect-secrets. The regression holds a large allocation in Python and compares a tiny native child with a memory-allocating child. The reported process-tree coverage excludes detached helpers.

Use the [external runner instructions](EXTERNAL.md) for the DEV run with the current scanner and the pinned URI source. To get a CPU profile:

```sh
PYTHONPATH="$PWD/src:$PWD" python bench/external/profile_scan.py /tmp/profile.txt /tmp/profile-tree
```

There is no published green Linux/macOS/Windows matrix run associated with this change. The checked results are local Linux.
