# Benchmark

Seed 20261126, 24 physical lines, 5 runs per scanner.

## Sentinel

Median 0.2280 s. FP per 1,000 lines 250.00.

| type | TP | FP | FN | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- | --- |
| aws-access-key | 3 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| database-credentials | 0 | 0 | 1 | — | 0.0000 | 0.0000 |
| github-token | 1 | 0 | 1 | 1.0000 | 0.5000 | 0.6667 |
| gitlab-token | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| google-api-key | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| hardcoded-credential | 0 | 5 | 2 | 0.0000 | 0.0000 | 0.0000 |
| openai-key | 0 | 1 | 0 | 0.0000 | — | 0.0000 |
| stripe-secret | 1 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| telegram-token | 1 | 0 | 1 | 1.0000 | 0.5000 | 0.6667 |
| TOTAL | 8 | 6 | 5 | 0.5714 | 0.6154 | 0.5926 |

## Gitleaks 8.24.3

Median 0.4223 s. FP per 1,000 lines 41.67.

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
