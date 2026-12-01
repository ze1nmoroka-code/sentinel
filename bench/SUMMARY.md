# Final TEST comparison

Frozen synthetic TEST seeds 9001–9005. Primary type-compatible one-to-one matching. The full report contains loose, shared-type, per-seed and per-type results.

| Tool | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sentinel | 1478 | 14 | 22 | 0.9906 | [0.9843, 0.9944] | 0.9853 | [0.9779, 0.9903] | 0.9880 | 0.00 |
| Gitleaks default | 621 | 199 | 879 | 0.7573 | [0.7268, 0.7854] | 0.4140 | [0.3893, 0.4391] | 0.5353 | 0.00 |
| Gitleaks extra | 699 | 199 | 801 | 0.7784 | [0.7501, 0.8043] | 0.4660 | [0.4409, 0.4913] | 0.5830 | 0.00 |

## Median runtime over ten whole-split runs

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.8620 |
| Gitleaks default | 1.0134 |
| Gitleaks extra | 1.0257 |

## Categories where another configuration had higher recall

Neither Gitleaks configuration had higher recall in a comparable category on this TEST run.

Sentinel adds provider formats and literal contexts, treats the requested history depth as normal scope, and preserves the redaction and partial-report behavior. The corpus does not exercise live validation, obfuscation, Base64-split tokens or history accuracy. The generator's simplified formats and the line-based matching constrain the comparison.

See [FINAL-test.md](results/FINAL-test.md), [ERRORS-test.md](results/ERRORS-test.md) and [LIMITATIONS.md](LIMITATIONS.md).
