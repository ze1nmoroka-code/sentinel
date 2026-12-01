# Benchmark

Seed 20261126, 24 physical lines, 5 runs per scanner.

## Sentinel

Median 0.2224 s. FP per 1,000 lines 0.00.

| type | TP | FP | FN | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- | --- |
| aws-access-key | 3 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| database-credentials | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| github-token | 1 | 0 | 1 | 1.0000 | 0.5000 | 0.6667 |
| gitlab-token | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| google-api-key | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| hardcoded-credential | 2 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| stripe-secret | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| telegram-token | 2 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| TOTAL | 12 | 0 | 1 | 1.0000 | 0.9231 | 0.9600 |

## Gitleaks 8.24.3

Median 0.4030 s. FP per 1,000 lines 41.67.

| type | TP | FP | FN | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- | --- |
| aws-access-key | 3 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| database-credentials | 0 | 0 | 1 | — | 0.0000 | 0.0000 |
| generic-api-key | 0 | 1 | 0 | 0.0000 | — | 0.0000 |
| github-token | 1 | 0 | 1 | 1.0000 | 0.5000 | 0.6667 |
| gitlab-token | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| google-api-key | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| hardcoded-credential | 1 | 0 | 1 | 1.0000 | 0.5000 | 0.6667 |
| stripe-secret | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| telegram-token | 0 | 0 | 2 | — | 0.0000 | 0.0000 |
| TOTAL | 8 | 1 | 5 | 0.8889 | 0.6154 | 0.7273 |
