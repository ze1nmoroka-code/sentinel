# Sentinel third study

The new frozen TEST was generated before detector changes. It uses seeds 9101–9105. The scanner was developed using the corresponding DEV split. Previous results and their manifest remain available for the preceding study.

## DEV comparison before and after detector changes

| Revision | Tool | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before | Sentinel | 1499 | 245 | 1 | 0.8595 | [0.8424, 0.8750] | 0.9993 | [0.9962, 0.9999] | 0.9242 | 81.67 |
| Before | Gitleaks default | 668 | 206 | 832 | 0.7643 | [0.7350, 0.7912] | 0.4453 | [0.4204, 0.4706] | 0.5628 | 0.00 |
| Before | Gitleaks extra | 744 | 206 | 756 | 0.7832 | [0.7558, 0.8082] | 0.4960 | [0.4707, 0.5213] | 0.6073 | 0.00 |
| After | Sentinel | 1500 | 0 | 0 | 1.0000 | [0.9974, 1.0000] | 1.0000 | [0.9974, 1.0000] | 1.0000 | 0.00 |
| After | Gitleaks default | 668 | 206 | 832 | 0.7643 | [0.7350, 0.7912] | 0.4453 | [0.4204, 0.4706] | 0.5628 | 0.00 |
| After | Gitleaks extra | 744 | 206 | 756 | 0.7832 | [0.7558, 0.8082] | 0.4960 | [0.4707, 0.5213] | 0.6073 | 0.00 |

## TEST · Strict matching

| Tool | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sentinel | 1500 | 0 | 0 | 1.0000 | [0.9974, 1.0000] | 1.0000 | [0.9974, 1.0000] | 1.0000 | 0.00 |
| Gitleaks default | 669 | 195 | 831 | 0.7743 | [0.7453, 0.8009] | 0.4460 | [0.4210, 0.4713] | 0.5660 | 0.00 |
| Gitleaks extra | 750 | 195 | 750 | 0.7937 | [0.7667, 0.8182] | 0.5000 | [0.4747, 0.5253] | 0.6135 | 0.00 |

## TEST · Loose matching

| Tool | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sentinel | 1500 | 0 | 0 | 1.0000 | [0.9974, 1.0000] | 1.0000 | [0.9974, 1.0000] | 1.0000 | 0.00 |
| Gitleaks default | 858 | 6 | 642 | 0.9931 | [0.9849, 0.9968] | 0.5720 | [0.5468, 0.5968] | 0.7259 | 0.00 |
| Gitleaks extra | 939 | 6 | 561 | 0.9937 | [0.9862, 0.9971] | 0.6260 | [0.6012, 0.6501] | 0.7681 | 0.00 |

## TEST · Strict matching on shared types

| Tool | TP | FP | FN | Precision | P Wilson 95% | Recall | R Wilson 95% | F1 | FP per 1000 negative lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sentinel | 1351 | 0 | 0 | 1.0000 | [0.9972, 1.0000] | 1.0000 | [0.9972, 1.0000] | 1.0000 | 0.00 |
| Gitleaks default | 669 | 179 | 682 | 0.7889 | [0.7602, 0.8150] | 0.4952 | [0.4686, 0.5218] | 0.6085 | 0.00 |
| Gitleaks extra | 750 | 179 | 601 | 0.8073 | [0.7807, 0.8314] | 0.5551 | [0.5285, 0.5815] | 0.6579 | 0.00 |

## TEST · Median runtime in seconds

| Tool | Median seconds |
| --- | --- |
| Sentinel | 0.8044 |
| Gitleaks default | 1.0015 |
| Gitleaks extra | 1.0003 |

The negative-line rate uses only annotated negative lines. Total FP can also include duplicates or wrong-type matches at positive locations. The comparison measures selected synthetic formats and contexts. It does not test live validation, evasion resistance, real repository coverage or security features outside secret scanning.

See [full TEST results](results/V3-FINAL-test.md), [TEST errors](results/ERRORS-V3-FINAL-test.md) and [limitations](LIMITATIONS.md).
