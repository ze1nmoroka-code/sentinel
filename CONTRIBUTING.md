# Contributing

Use Python 3.12+ and Git. Create a virtual environment, install `.[dev]`, and run `pytest`, `ruff check src tests`, and `ruff format --check src tests` before proposing a change.

Keep detectors independent and return validated Finding records. Include deterministic positive and negative fixtures. Never use real credentials in fixtures or include source lines in finding messages. Explain why a rule is suspicious, how confidence differs from severity, and what false positives remain possible.

Changes to network access, Git invocation, filesystem traversal, report persistence or redaction need security regression tests. Repository content must remain inert. Avoid shell invocation, checkout, dependency installation and URL-controlled network endpoints.

Document new checks, settings, exclusions and unsupported cases in README.md. Report measured results with environment and scope rather than broad accuracy claims. For packaging changes, regenerate .SRCINFO and test makepkg in Arch Linux.
