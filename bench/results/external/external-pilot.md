# External fixture pilot
Python 3.12.14 on Linux-6.18.57-x86_64-with-glibc2.41.
| Tool | Version | TP | FP | FN | Wrong type among TP | Precision | Recall | F1 | FP / 1,000 negative lines |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sentinel | 0.1.0 | 0 | 1 | 2 | 0 | 0.0000 | 0.0000 | 0.0000 | 500.0000 |
| gitleaks | 8.30.1 | 1 | 0 | 1 | 0 | 1.0000 | 0.5000 | 0.6667 | 0.0000 |
| trufflehog | trufflehog 3.100.1 | 1 | 0 | 1 | 0 | 1.0000 | 0.5000 | 0.6667 | 0.0000 |
| detect-secrets | 1.5.0 | 1 | 1 | 1 | 0 | 0.5000 | 0.5000 | 0.5000 | 500.0000 |

## Runtime on 50,000 benign files

| Tool | Runs | First run, s | Subsequent median, s | Subsequent range, s | Peak RSS, MiB |
| --- | ---: | ---: | ---: | --- | ---: |
| sentinel | 10 | 3.810 | 3.545 | 3.385–3.989 | 30.5 |
| gitleaks | 10 | 1.555 | 1.222 | 1.149–1.410 | 128.0 |
| trufflehog | 10 | 2.249 | 2.373 | 2.231–2.650 | 306.2 |
| detect-secrets | 10 | 3.439 | 3.748 | 3.419–4.465 | 30.5 |

First run starts a new scanner process. OS caches were not flushed. Every run starts a new process, and subsequent runs can reuse filesystem cache. The first-run results are not equivalent to a controlled cold-cache trial.

Bootstrap intervals by upstream fixture group are in the JSON. With just two groups they are exploratory and cannot establish real-repository accuracy or agreement between reviewers.
