# External fixture pilot (DEV rerun)
Python 3.12.14 on Linux-6.18.57-x86_64-with-glibc2.41.
| Tool | Version | TP | FP | FN | Wrong type among TP | Precision | Recall | F1 | FP / 1,000 negative lines |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sentinel | 0.1.0 | 1 | 1 | 1 | 0 | 0.5000 | 0.5000 | 0.5000 | 500.0000 |
| gitleaks | 8.30.1 | 1 | 0 | 1 | 0 | 1.0000 | 0.5000 | 0.6667 | 0.0000 |
| trufflehog | trufflehog 3.100.1 | 1 | 0 | 1 | 0 | 1.0000 | 0.5000 | 0.6667 | 0.0000 |
| detect-secrets | 1.5.0 | 1 | 1 | 1 | 0 | 0.5000 | 0.5000 | 0.5000 | 500.0000 |

## Runtime on 50,000 benign files

| Tool | Runs | First run, s | Subsequent median, s | Subsequent range, s | Peak RSS, MiB |
| --- | ---: | ---: | ---: | --- | ---: |
| sentinel | 10 | 2.274 | 2.244 | 2.067–2.686 | 30.6 |
| gitleaks | 10 | 1.599 | 1.357 | 1.224–1.517 | 124.6 |
| trufflehog | 10 | 2.318 | 2.462 | 2.284–2.702 | 299.3 |
| detect-secrets | 10 | 4.020 | 3.469 | 3.235–3.929 | 32.1 |

First run starts a new scanner process. OS caches were not flushed. Every run starts a new process, and subsequent runs can reuse filesystem cache. The first-run results are not equivalent to a controlled cold-cache trial.

Bootstrap intervals by upstream fixture group are in the JSON. With just two groups they are exploratory and cannot establish real-repository accuracy or agreement between reviewers.
