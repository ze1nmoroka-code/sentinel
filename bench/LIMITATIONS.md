# Limits of the experiment

- The generator models public token shapes and fictional values. The sampled type and style frequencies are design choices. Results give no estimate of leak prevalence, precision or recall on real repositories.
- Several providers apply additional checks beyond shape. For example, npm tokens have a checksum, which the frozen generator does not construct and the earlier detector did not verify. The frozen generator also allows a hyphen in the fine-grained GitHub suffix, whereas the pinned Gitleaks rule uses a word-character suffix. The Slack generator simplifies the numeric segments, and a private-key header is labelled without key material. These choices can affect the comparison. The frozen files were retained.
- No credential is checked live. The benchmark does not exercise obfuscation, Base64-split tokens, reconstructed expressions, aliases, network access or Git history accuracy. Kubernetes encoded data is outside Sentinel's plaintext checks.
- Rule mappings are coarse. Generic rules can match multiple labelled types. The primary metric requires category compatibility at the same line but cannot distinguish different substrings of the same type on that line. Loose matching can credit the wrong type.
- Aggregate FP includes duplicates and wrong rule types on positive lines. FP per 1,000 designated negative lines covers only those lines. Context lines and positive lines are excluded from that rate.
- Wilson intervals condition on these observations. Repeated templates and shared generators violate an assumption of independent draws from real repositories. The intervals do not quantify generator bias or justify claims of statistical significance between tools.
- Runtime measures a small synthetic tree, with Python and process startup included. The DEV and TEST baseline runs shared the environment concurrently. Final DEV and TEST run in sequence.
- The pre-final DEV check left some short low-entropy tokens without password context undetected. Relaxing the password rule for arbitrary token and secret fields would change what the heuristic treats as plausible.

## External pilot limits

The external pilot has four lines in two upstream fixture groups. It uses clear upstream examples and a loopback control. Precision and recall are highly sensitive to individual lines. Bootstrap intervals over two fixture groups are exploratory. A reviewer did not independently sample 200 lines, and inter-rater agreement and the false-positive rate per real repository were not measured. The 50,000-file timing workload repeats tiny benign source files. It measures traversal, process startup and default scanner settings on this Linux host. True cold-cache behavior and operation on a real monorepo remain unmeasured. The reported RSS is a Linux child-process measurement.

The initial pilot predates the provider expansion and new Git scopes. Those changes have local DEV regressions. Their external effectiveness has not yet been measured on a separate holdout.

## Release follow-up

Manual adjudication and an independent HOLDOUT were skipped. The 1,039 pooled locations remain unlabelled. Accuracy and coverage on independently selected repositories are unknown. The TruffleHog pilot URI uses explicit example credentials. Sentinel's placeholder policy suppresses this upstream positive. New provider checks have synthetic positives and near misses. They do not demonstrate exhaustive provider coverage, active credentials or full cryptographic validation of PEM data. The legacy CRC32 check adds confidence only for the implemented shapes. No provider verification requests are made.

The release timing tree contains repeated benign files. It excludes large monorepo, cross-platform and cold-storage effects. No process pool was needed to run this benchmark. Ignore and baseline files must be operator-approved. Positional fingerprints can suppress a changed credential at the same location.
