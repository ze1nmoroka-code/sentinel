# Sentinel

[**Завантажити для Windows x64 — Sentinel-Setup.exe**](https://github.com/ze1nmoroka-code/sentinel/releases/download/v0.3.0/Sentinel-Setup.exe)

Запустіть інсталятор подвійним клацанням. Відкрийте Sentinel через ярлик на робочому столі або в меню «Пуск». Введіть `/menu` для вибору стрілками або `/demo compare` для демонстрації без інтернету.

**Windows x64** · Run the unsigned installer above, then launch Sentinel from the desktop or Start menu. No ZIP extraction, PowerShell or separate Python installation is needed. Windows may show an unknown publisher warning. Open a new terminal to use `sentinel` from PowerShell.

[**Завантажити для CachyOS / Arch Linux / Ubuntu x64**](https://github.com/ze1nmoroka-code/sentinel/releases/download/v0.3.0/sentinel-0.3.0-linux-x64.tar.gz)

У теці із завантаженим архівом виконайте дві команди без sudo.

```sh
tar -xzf sentinel-0.3.0-linux-x64.tar.gz
sh sentinel-0.3.0-linux-x64/install.sh
```

Відкрийте новий термінал fish, bash або zsh і введіть `sentinel`. Для запуску без перезапуску термінала використайте `~/.local/bin/sentinel`.

[**Download Sentinel for Windows, Linux or macOS**](https://github.com/ze1nmoroka-code/sentinel/releases/latest)

| System | Release archive |
| --- | --- |
| Windows x64 | `sentinel-0.3.0-windows-x64.zip` |
| Linux x64 | `sentinel-0.3.0-linux-x64.tar.gz` |
| macOS Apple Silicon | `sentinel-0.3.0-macos-arm64.tar.gz` |
| macOS Intel | `sentinel-0.3.0-macos-x64.tar.gz` |

**Archive installation** — Extract the archive. On Linux or macOS, run `sh install.sh` from the extracted directory.
On Windows, double-click `Install-Sentinel.cmd` in the extracted folder.
The archive installer adds Sentinel to your user PATH. Open a new terminal and run `sentinel`.
These packages include Python. Interactive public GitHub scans without a configured GITHUB_TOKEN read the default branch ZIP in memory. Archive exclusions may differ from a checkout. Install Git for history, specific revisions or authenticated scans.
The macOS packages have no Developer ID notarization.

## Інтерактивний режим · 0.3.0

Запустіть `sentinel` без аргументів. Усі наведені команди вводьте після запрошення `sentinel>`.

| Команда | Дія |
| --- | --- |
| `/menu`, `/help`, `/clear` | Вибір стрілками ↑ ↓ та Enter, довідка, очищення екрана |
| `/lang uk`, `/lang en` | Змінити мову меню та зберегти вибір |
| `/demo compare` | Два сканування тих самих трьох синтетичних файлів. У другому запуску ключі замінені зверненнями до змінних середовища |
| `/demo clean`, `/demo multiple`, `/demo fixed` | Окремі приклади без справжніх секретів |
| `/demo benchmark` | Медіана п’яти перевірок одного демонстраційного файлу |
| `/open`, `/scan` | Вибрати локальну папку або ввести шлях чи URL. За відсутності графічного діалогу введіть шлях вручну |
| `/history`, `/save`, `/load ID` | Історія поточного сеансу та збережені звіти, запис на диск, відкриття за ID |
| `/export`, `/export open` | HTML у папці Sentinel-Reports домашнього каталогу. Друга команда також відкриває браузер. Для PDF виберіть друк у браузері |
| `/info`, `/settings`, `/update` | Система, поточні параметри, перевірка останнього релізу через GitHub |

Після `/demo compare` команди `/save` і `/export` обробляють обидва звіти. Перевірте шляхи та назви файлів перед публікацією звітів. Висновки стосуються лише перевірених файлів.

```text
sentinel> /help
sentinel> /scan https://github.com/ze1nmoroka-code/sentinel
sentinel> /demo
sentinel> /exit
```

You can also paste a GitHub URL directly. The interactive scan searches for potential
credentials in current files, hides matched values and keeps results in memory unless you use /save or /export.
Use the CLI for Git history, JSON/SARIF output and automation.
`/demo` checks a generated synthetic example in a temporary directory.



Sentinel is a research scanner focused on recall for credentials in generic contexts. External accuracy evaluation is unfinished. The available external data comprises a four-example DEV pilot and 1,039 pooled positions awaiting classification. These figures do not establish precision or recall on unseen repositories. The recorded accuracy and speed comparisons below were measured on the earlier 0.1.0 research build. See the [release DEV rerun](bench/results/release/pilot/external-pilot.md), [pilot reproduction](bench/EXTERNAL.md) and [pool reproduction](bench/HUMAN_REVIEW.md). The synthetic suites are separate [regression studies](bench/README.md).

## External pilot and limits

| Aspect | Sentinel | Gitleaks / TruffleHog |
| --- | --- | --- |
| Provider coverage on the original DEV pilot | Missed the labelled Bedrock and URI examples in the baseline revision. Follow-up DEV tests now cover Bedrock and non-placeholder userinfo. | Gitleaks detected the Bedrock example. TruffleHog detected the URI example. |
| Credential validation | Offline shape, context and selected checksum checks. Live verification is unavailable. | TruffleHog offers verification, which was disabled in the pilot. Reproduce that setting with the linked pilot command. |
| Speed | Median 1.506 s on 50,000 benign files, 1.17× the Gitleaks time in the [10-run release comparison](bench/results/release/timing.json). | Gitleaks median 1.291 s in the same run. TruffleHog median 2.462 s in the earlier [timing trial](bench/results/external-scale-dev/external-pilot.md). |

Run the latest offline timing comparison on Linux:

```sh
python -m pip install -e '.[dev]'
python -m bench.external.release_timing --gitleaks /path/to/gitleaks --tree /tmp/sentinel-benign-tree
```

The launchers measure individual children. With no `cc`, a fresh, small Python process runs `wait4`. Tiny children may inherit that helper’s RSS floor. Neither launcher measures detached descendants. See [limitations](bench/LIMITATIONS.md).

## Install and scan

Download the `.whl` file from [GitHub Releases](https://github.com/ze1nmoroka-code/sentinel/releases).
The same wheel installs on Windows, Linux, and macOS with Python 3.12 or newer.
Run these commands in the download directory. On Windows, use `py -3` if `python` is unavailable.

```sh
python -m pip install sentinel_security_cli-0.3.0-py3-none-any.whl
sentinel version
```

To install from a checkout and try the scanner:

```sh
python -m pip install .
sentinel version
sentinel scan . --secrets-only --offline --no-history --no-save
sentinel scan . --staged --secrets-only --offline --no-save
sentinel scan . --diff "$(git rev-parse HEAD^)..HEAD" --secrets-only --offline --no-save
sentinel scan . --secrets-only --offline --no-history --no-save --format sarif --output sentinel.sarif
```

Staged scans read Git index blobs. Diff scans inspect changed blobs from the right-hand revision. Both scan whole changed blobs, which can include unchanged lines. Exit codes are 0 for no findings requiring attention, 1 for findings requiring attention, 2 for a command or input error, and 3 for an incomplete scan. Exercise these paths with `python -m pytest -q tests/test_git_scopes.py tests/test_cli_reports.py`.

## Operator-controlled policy

```sh
sentinel scan . --offline --no-history --no-save --write-baseline baseline.json
sentinel scan . --offline --no-history --no-save --baseline baseline.json \
  --ignore-file .sentinelignore --inline-suppressions --rules rules.toml
```

Load only policy files you trust. These options are explicit, including the ignore file. Its syntax is one case-sensitive glob per line over relative paths. An inline directive uses `# sentinel:ignore secret/your-rule -- reason for the exception` with an exact rule and a reason. The baseline hashes rule and position metadata without credential values. A different value at the same position can still be suppressed. Re-create a baseline only after reviewing the findings it will hide.

Example `rules.toml`:

```toml
[[rules]]
id = "internal"
prefix = "internal_"
pattern = "[A-Za-z0-9]{24,32}"
```

Custom rules accept one literal prefix and one bounded character class. Nested repetition, alternatives, lookarounds and backreferences are outside this syntax. Reproduce policy checks with `python -m pytest -q tests/test_scan_policy.py`. Reproduce provider-format, checksum, redaction and rotation guidance checks with `python -m pytest -q tests/test_provider_expansion.py tests/test_provider_release.py tests/test_release_runtime.py`.

## CI integration

The [pre-commit hook definition](.pre-commit-hooks.yaml) scans the index. The [composite action](action.yml) runs the offline scan and writes `sentinel.sarif`. Pin Sentinel to a reviewed commit in your CI. SARIF creation can be checked with the CLI command above and the local tests. A hosted action run and SARIF upload are unverified.

GitLab example for a checkout with both revisions fetched and Sentinel installed:

```yaml
secret_scan:
  script:
    - sentinel scan . --diff "${CI_MERGE_REQUEST_DIFF_BASE_SHA}..${CI_COMMIT_SHA}" --secrets-only --offline --no-save --format sarif --output sentinel.sarif
  artifacts:
    when: always
    paths: [sentinel.sarif]
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
```

## Local validation

```sh
python -m pytest -q
ruff check .
ruff format --check .
python -m build
```

See [VALIDATION.md](VALIDATION.md) for measured Linux checks, the platform-specific dependency lock and the audit and SBOM commands.
