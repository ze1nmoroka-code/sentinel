# Independent reviewer packet

This is a DEV pool. Reviewers receive only their assigned CSV and the pinned wheel inventory. The first reviewer uses `adjudication.csv`. The second uses `adjudication-second.csv` and works independently, without seeing the first labels, scanner output, or aggregate tool results.

Use `path` to identify the distribution and member name in [the inventory](../external-candidates.json). Inspect the indicated 1-based line and enough nearby context to understand the value, locally and with no network verification. The first path component identifies the wheel distribution. Do not paste candidate values into the CSV or use a discovered value to authenticate.

Keep row IDs and coordinates unchanged. Enter exactly one value in `label`.

| Label | Meaning |
| --- | --- |
| `credential` | Literal credential-pattern material or an independently documented intended positive. This does not establish that it is live. |
| `placeholder` | Clearly fake, illustrative or templated value intended for replacement. |
| `not a credential` | Ordinary identifier, metadata, hash, function call, code or text with no literal credential. |
| `uncertain` | Ambiguous, insufficient context or the source is unavailable. |

For a credential, record the provider or generic type if identifiable. Use `note` for a short rationale or public documentation reference. Include a reviewer identifier in the returned filename. Complete both files independently before adjudication.

The pool combines places flagged by at least one tool and 1,000 random candidate lines. It misses every unreviewed credential missed by the four scanners, so pooled recall needs a stated denominator and cannot substitute for an independently labelled HOLDOUT. The additional 100 rows are a fixed paired subset for agreement. Scanner-origin mappings can be regenerated with the command in [the protocol](../../HUMAN_REVIEW.md). Keep those mappings separate from reviewers.
