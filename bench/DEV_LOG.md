# DEV log

Five fixed DEV seeds. Intermediate stages used one Sentinel invocation for decision totals. Baseline and Final DEV used ten invocations per reported tool. TEST errors were unavailable during tuning.

| Step | TP | FP | FN | Precision | Recall | F1 | ΔTP from previous row | Change |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | 917 | 258 | 583 | 0.7804 | 0.6113 | 0.6856 | — | Original scanner, before detector changes. |
| 2.1 | 1244 | 15 | 256 | 0.9881 | 0.8293 | 0.9018 | +327 | Slack, SendGrid, npm and PyPI provider formats. |
| 2.2 | 1329 | 15 | 171 | 0.9888 | 0.8860 | 0.9346 | +85 | Field-aware hex detection. |
| 2.3 | 1389 | 15 | 111 | 0.9893 | 0.9260 | 0.9566 | +60 | Passphrases in password and secret fields. |
| 2.4 | 1449 | 15 | 51 | 0.9898 | 0.9660 | 0.9777 | +60 | Mixed-class passwords below the entropy threshold. |
| 2.5 | 1476 | 19 | 24 | 0.9873 | 0.9840 | 0.9856 | +27 | Shell, Docker, Compose and Kubernetes plaintext handling. |
| 2.6 | 1476 | 19 | 24 | 0.9873 | 0.9840 | 0.9856 | +0 | Spaced configuration values. Dedicated tests improved coverage; the corpus metrics stayed the same. |
| 2.7 trial | 1474 | 21 | 26 | 0.9860 | 0.9827 | 0.9843 | -2 | Applied a shared boundary to GitHub too. DEV metrics fell and the GitHub assertion failed. |
| 2.7 kept | 1477 | 18 | 23 | 0.9880 | 0.9847 | 0.9863 | +3 | Kept the URL-safe boundary on formats that allow hyphens. Retained GitHub's original alphabet and boundary. |
| Final DEV | 1477 | 18 | 23 | 0.9880 | 0.9847 | 0.9863 | +0 | Full three-configuration comparison before the final TEST run. |

The initial baseline used an incomplete Google Cloud rule mapping. Its reports remain under `results/superseded-taxonomy/`. The corrected baseline used the same corpus and the original scanner revision, after verifying the pinned rule ID. No TEST error report was produced for either baseline.

The 2.7 audit left some fine-grained GitHub shapes and low-entropy literals outside password context. The former includes a generator alphabet mismatch. The latter remains an intentional heuristic limit.

## External follow-up DEV

The new format checks were tested on newly authored synthetic positives and malformed negatives in `tests/test_provider_expansion.py`. All five format regressions failed before implementation and passed after it. The external fixture pilot is a baseline of the preceding scanner revision and was not reused to report improvement.

Staged and range scanning were checked in fresh local repositories. Before implementation, both CLI calls rejected the flags. After implementation, each test reported exactly one synthetic hit from the correct Git snapshot. The staged case used an unborn branch and a working-tree overwrite. The range case verified that an unchanged secret was outside the requested scope.

Before this follow-up, there was no independent upstream fixture baseline. The pilot measured the preceding detector and preserved all observed errors. The next external accuracy measurement must use newly selected examples. See `EXTERNAL.md` for the baseline revision and reproduction command.

Added bounded property checks for decoding and finding redaction, plus regressions for minified input and YAML aliases. The CI workflow now requests Linux, macOS and Windows jobs. The external benchmark uses Linux process resource accounting.

## External scale-up DEV

The observed pilot remains DEV. Bedrock, basic-auth and AWS placeholder regressions were added before detector edits. The technology-neutral URI rule reports literal userinfo and suppresses well-known example pairs. In the retained pilot, that policy deliberately leaves its placeholder URI positive undetected. The follow-up separated location counts from type errors and reports a Sentinel threshold view. See [SCALE.md](SCALE.md) for the before/after CPU profile, candidate review status and native RSS validation.

## Human adjudication gate, stage 1

Seven new regressions failed on the original detector and pass after the changes. Existing URI query, AWS example and provider-format checks also pass. Recovery scans a small allowlist of known formats only, requires an entire matching token, and leaves decoded values out of evidence. No external HOLDOUT was opened. No additional checksum algorithm or broad provider expansion was implemented in this stage.

Stage 2 reached the human gate. The original candidate inventory contained no adjudication pool. Four local scanners produced 39 unique locations, and a new 1,000-location random sample was merged into the blind review file. No decisions were assigned to these rows. The deduplication/provenance regression was red before the module existed and passes with the adapter.

## Offline release follow-up

New provider and policy tests were run red before implementation and green afterward. The runtime checks cover a no-compiler child, provider-specific advice, checksum confidence, and delayed optional imports. The release timing runner alternates scanner order and records individual observations. Manual adjudication and the holdout were skipped as requested.

The last marker regression isolates ordinary source-code colons from the Telegram format check. It failed before the prefilter change and passed after. Earlier timing on the broadened ruleset was 2.413 s Sentinel and 1.369 s Gitleaks on the same benign workload. The final timed observations are stored separately in `results/release/timing.json`. The four-line offline DEV rerun retains one placeholder URI miss under the upstream label. No additional evaluation corpus was opened.
