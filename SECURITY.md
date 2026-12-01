# Security

Sentinel analyzes untrusted source without executing it. Treat scanned repositories, filenames and manifests as attacker-controlled. Run as an unprivileged user; use a container with CPU, memory and disk quotas when hard resource isolation is required.

Report secret leaks in output, repository-code execution, unsafe Git configuration, traversal outside scope, unexpected network destinations and denial-of-service cases privately to the maintainer of the source distribution you received. This distribution has no public security-reporting address yet; do not post real credentials in a public issue. Supply a minimal synthetic reproduction, platform, version, expected behavior and observed outcome.

Remove and rotate exposed credentials before sharing a report. Reports omit secret values but retain paths, rules and repository metadata. Online OSV checks disclose validated dependency names and versions; use --offline to prevent these requests.

Only version 0.1.x is currently maintained in this source distribution. No security certification, complete malware detection or AUR publication is claimed. Python, Git and parser dependencies must be updated independently through trusted package sources.

## Offline provider shape references

The provider patterns are heuristics. A syntactic match, a parseable PEM block or a CRC32 match cannot authenticate a value. The detector retains shape-only findings when a legacy checksum does not match.

- [Gitleaks v8.30.1 rule definitions](https://github.com/gitleaks/gitleaks/blob/v8.30.1/config/gitleaks.toml) document overlapping provider patterns used as format references.
- [GitHub token format engineering note](https://github.blog/engineering/platform-security/behind-githubs-new-authentication-token-formats/) and [npm token format](https://github.blog/security/announcing-npms-new-access-token-format/) describe the legacy six-character CRC32 suffix.
- [Docker access token documentation](https://docs.docker.com/security/access-tokens/) describes the token types. Sentinel's prefix/shape checks are limited to tested variants.
