# Benchmark protocol

DEV uses seeds 1001–1005. TEST uses seeds 9001–9005. The manifest covers source files and annotations. Use DEV to inspect errors and change detectors.

Run the baseline on each split and record aggregate and per-seed numbers. Run the TEST baseline in blind mode with errors disabled. Avoid reading TEST source or labels while tuning. Freeze scanner, generator, mapping, extra rules and runner before the single final TEST evaluation. Review final TEST errors only after that run.

If a detector changes after a final TEST run, choose new test seeds and freeze a new manifest before running the changed detector. Retain the previous results and mark them superseded. Keep any protocol deviations with the results.

## Third study

The third study uses DEV seeds 1101–1105 and TEST seeds 9101–9105. The previous TEST is superseded for evaluating new code. Its published metrics and manifest remain available for the earlier revision. The new corpus corrects the simulated GitHub suffix alphabet, gives Slack two numeric segments and uses the usual Telegram secret prefix. Same-line low-entropy passwords now appear in a password field. The new negative cases include credential-like metadata and a database URL with an email in its query string. Changes apply to both splits.

## External evaluation threshold

Before any external HOLDOUT scoring, record both the unfiltered result and the Sentinel result using confidence ≥ 0.8 **or** severity HIGH/CRITICAL. The predicate is implemented in `bench/external/run.py::thresholded_sentinel_findings`. Other adapters do not map scores to the Sentinel scale. Known pilot errors are DEV. The review pool and any derived labels must not be presented as an independently sampled recall estimate. Pooling can miss locations that every scanner missed.
