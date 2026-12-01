# Error review

Category describes the fixture context. Confirm the cause by hand.

## Sentinel

| Error | File | Line | Type | Category | Cause notes |
| --- | --- | --- | --- | --- | --- |
| FN | encoded.py | 1 | github-token | base64-split | |

## Gitleaks 8.24.3

| Error | File | Line | Type | Category | Cause notes |
| --- | --- | --- | --- | --- | --- |
| FN | bot.ini | 1 | telegram-token | ini | |
| FN | db.properties | 1 | database-credentials | empty-user | |
| FN | encoded.py | 1 | github-token | base64-split | |
| FP | metadata.json | 3 | generic-api-key | metadata | |
| FN | typed.py | 1 | hardcoded-credential | typed | |
| FN | wide.env | 1 | telegram-token | utf16 | |
