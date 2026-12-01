# External fixture pilot

Location is the unit of detection. A repeated match on the same line is one detected location. Type accuracy is measured separately on detected positive locations.

| File | Provenance | Label decision |
| --- | --- | --- |
| gitleaks/aws-placeholder.txt | [Gitleaks v8.30.1 AWS rule, line 43](https://github.com/gitleaks/gitleaks/blob/v8.30.1/cmd/generate/config/rules/aws.go#L43), MIT | Upstream explicitly labels this value a placeholder. |
| gitleaks/aws-bedrock.txt | [Gitleaks v8.30.1 AWS rule, line 67](https://github.com/gitleaks/gitleaks/blob/v8.30.1/cmd/generate/config/rules/aws.go#L67), MIT | Upstream positive with a repeated EXAMPLE payload. |
| trufflehog/loopback.html | [TruffleHog v3.99.6 URI test, line 16](https://github.com/trufflesecurity/trufflehog/blob/fd43a8805ec64ad285726735dbb09b7555a42b3c/pkg/detectors/uri/uri_test.go#L16), AGPL-3.0 | Upstream positive for userinfo in a URL. The destination is loopback. |
| trufflehog/no-auth.txt | Locally authored control using loopback | A port is present, but userinfo is absent. |

This pilot contains only small data excerpts and a locally authored control. The scanner programs remain separate executables. The two positive labels were taken from upstream test expectations. There was one reviewer, no inter-annotator agreement statistic, and no claim that the two fixture groups are representative of real repositories. A known placeholder classified as a detection counts as a false positive in this pilot.

The 50,000-file timing tree is constructed separately from a deterministic benign template. Its repetitions measure file traversal and scanner overhead. It cannot substitute for a monorepo or assess detection accuracy.
