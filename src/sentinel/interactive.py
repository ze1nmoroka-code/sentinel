"""Local, opt-in report persistence for the interactive CLI."""

import platform
import sys
import webbrowser
from pathlib import Path
from tempfile import TemporaryDirectory

import click
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from sentinel import __version__
from sentinel.config import Settings, config_path, load_report, private_write, save_report, state_dir
from sentinel.engine import scan
from sentinel.network import request_json
from sentinel.reports import render, safe_text

REPO = "https://github.com/ze1nmoroka-code/sentinel"
LATEST = "https://api.github.com/repos/ze1nmoroka-code/sentinel/releases/latest"
COLORS = {"CRITICAL": "bold bright_red", "HIGH": "red", "MEDIUM": "yellow", "LOW": "cyan", "INFO": "blue"}
OPTIONS = [
    ("/demo compare", "Порівняти до і після", "Compare before and after"),
    ("/open", "Вибрати папку", "Choose folder"),
    ("/scan", "Ввести шлях або URL GitHub", "Enter path or GitHub URL"),
    ("/demo", "Знайти тестовий ключ", "Detect a synthetic key"),
    ("/demo clean", "Перевірити чистий приклад", "Scan clean example"),
    ("/demo multiple", "Кілька тестових ключів", "Multiple test keys"),
    ("/demo benchmark", "П’ять запусків і медіана", "Five runs and median"),
    ("/history", "Історія перевірок", "Scan history"),
    ("/export", "Експорт HTML", "Export HTML"),
    ("/save", "Зберегти останній звіт", "Save last report"),
    ("/settings", "Параметри сканування", "Scan settings"),
    ("/info", "Версія та система", "Version and system"),
    ("/update", "Перевірити оновлення", "Check for updates"),
    ("/exit", "Вихід", "Exit"),
]


def folder():
    try:
        import tkinter as tk
        from tkinter.filedialog import askdirectory
    except ImportError:
        return None
    try:
        root = tk.Tk()
        try:
            root.withdraw()
            return askdirectory(parent=root, mustexist=True)
        finally:
            root.destroy()
    except tk.TclError:
        return None


def demo(mode, run):
    with TemporaryDirectory(prefix="sentinel-demo-") as tmp:
        p = Path(tmp)

        def write(fixed):
            for i in range(3 if mode in ("compare", "multiple", "fixed") else 1):
                key = "AKIA" + f"{i + 1:016X}"
                value = (
                    'import os\nACCESS_KEY = os.environ["ACCESS_KEY"]\n'
                    if fixed
                    else f'ACCESS_KEY = "{key}"\n'
                )
                (p / f"config_{i + 1}.py").write_text(value, encoding="utf-8")

        write(mode in ("clean", "fixed"))
        first = run(tmp, "demo/" + ("before" if mode == "compare" else mode))
        if mode == "compare":
            write(True)
            return [first, run(tmp, "demo/after")]
        return [first]


def session(c, english_summary):
    pref = config_path().with_name("language.txt")
    try:
        uk = pref.read_text().strip() != "en"
    except (OSError, UnicodeError):
        uk = True

    def tr(a, b):
        return a if uk else b

    def banner():
        c.print(
            Panel(
                Text(
                    f"◆  SENTINEL    {__version__}    /    " + tr("Пошук секретів", "Secret scanner"),
                    style="bold cyan",
                ),
                subtitle="/menu  /help  /demo compare  /lang uk|en",
                border_style="cyan",
                width=min(62, c.width),
            )
        )

    def menu():
        index = 0
        if not sys.stdin.isatty():
            return "/help"
        while True:
            row = OPTIONS[index]
            c.print(
                Text(
                    f"↑ ↓   {index + 1}/{len(OPTIONS)}    {row[1 if uk else 2]}    {row[0]}   · Enter / Esc",
                    style="bold cyan",
                ),
                end="",
            )
            key = click.getchar()
            c.file.write("\r" + " " * max(1, c.width - 1) + "\r")
            if key in ("\r", "\n"):
                return row[0]
            if key in ("q", "\x1b"):
                return ""
            if key in ("\x1b[A", "\xe0H", "k"):
                index = (index - 1) % len(OPTIONS)
            if key in ("\x1b[B", "\xe0P", "j"):
                index = (index + 1) % len(OPTIONS)

    def run(path, label=None):
        with c.status(tr("Перевірка…", "Scanning…")) as bar:

            def progress(stage, count, hits):
                bar.update(tr(f"Файлів {count} · Збігів {hits}", f"{count} files · {hits} findings"))

            r = scan(
                path,
                Settings.load(),
                history=False,
                dependencies=False,
                offline=True,
                secrets_only=True,
                progress=progress,
            )
        if label:
            r.target = label
        return r

    def show(r):
        if not uk:
            english_summary(r, saved=False)
        else:
            c.print(Text(safe_text(r.target), style="bold cyan"))
            c.print(f"Файлів {r.files_scanned}   ·   Збігів {len(r.findings)}   ·   {r.seconds} с")
            table = Table("Ризик", "Файл · рядок · позиція", "Тип", "Впевненість")
            for f in r.findings[:30]:
                table.add_row(
                    f.severity.value,
                    safe_text(f"{f.path}:{f.line}:{f.column}"),
                    safe_text(f.title),
                    f"{f.confidence:.0%}",
                    style=COLORS[f.severity],
                )
            if r.findings:
                c.print(table)
            if len(r.findings) > 30:
                c.print("Перші 30 збігів. Повний звіт — /export")
            c.print(
                "Перевірка неповна"
                if r.incomplete
                else "Перегляньте збіги"
                if r.findings
                else "Збігів у перевірених файлах немає",
                style="yellow" if r.incomplete or r.findings else "green",
            )
            c.print("Евристична оцінка " + str(r.score) + "/100 · " + safe_text(str(r.coverage)))
            for warning in r.warnings:
                c.print(safe_text(warning))
        if r.findings:
            c.print(
                tr(
                    "Перевірте знахідки. Якщо ключ справжній і розкритий, відкличте його та замініть. Зберігайте секрети поза кодом.",
                    "Review matches. Revoke and replace exposed real keys. Keep secrets outside code.",
                )
            )

    recent = []
    last = []
    banner()
    while True:
        try:
            entry = input("sentinel> ").strip()
            if entry == "/menu":
                entry = menu()
            if not entry:
                continue
            cmd, _, arg = entry.partition(" ")
            arg = arg.strip()
            if entry.startswith("https://"):
                cmd, arg = "/scan", entry
            if entry == "/exit":
                return
            if entry == "/help":
                for key, a, b in OPTIONS:
                    c.print(f"{key:19} {tr(a, b)}")
                c.print("/menu  /clear  /lang uk|en  /version  /demo fixed  /export open  /load ID")
                c.print("/scan " + REPO)
            elif entry == "/clear":
                c.clear()
                banner()
            elif entry == "/version":
                print(__version__)
            elif entry == "/info":
                c.print(
                    f"Sentinel {__version__} · {platform.system()} {platform.release()} · {platform.machine()}"
                )
            elif entry in ("/lang uk", "/lang en"):
                uk = arg == "uk"
                banner()
                private_write(pref, arg)
            elif entry == "/settings":
                c.print(Settings.load().model_dump_json(indent=2))
            elif entry == "/update":
                data = request_json(LATEST)
                tag = data.get("tag_name") if isinstance(data, dict) else None
                if not isinstance(tag, str):
                    raise ValueError("Missing release tag")
                c.print(
                    tr("Встановлено", "Installed"),
                    __version__,
                    tr("Останній реліз", "Latest release"),
                    safe_text(tag),
                    REPO + "/releases/latest",
                )
            elif cmd in ("/demo", "/scan", "/open"):
                last = []
                if cmd == "/demo":
                    mode = arg or "single"
                    if mode not in ("single", "clean", "fixed", "multiple", "compare", "benchmark"):
                        c.print("/help")
                        continue
                    c.print(
                        tr("Синтетичний приклад · без справжніх ключів", "Synthetic example · no real keys")
                    )
                    if mode == "benchmark":
                        import statistics

                        trials = [demo(mode, run)[0] for _ in range(5)]
                        c.print(
                            tr("Медіана 5 перевірок одного файлу", "Median of 5 single-file scans"),
                            statistics.median(r.seconds for r in trials),
                            "s",
                        )
                        last = trials[-1:]
                    else:
                        last = demo(mode, run)
                else:
                    path = folder() if cmd == "/open" else arg
                    if cmd == "/open" and path == "":
                        continue
                    if not path:
                        path = input(tr("Шлях або URL > ", "Path or URL > ")).strip()
                    if not path:
                        continue
                    if len(path) > 1 and path[0] == path[-1] and path[0] in ("'", '"'):
                        path = path[1:-1]
                    last = [run(path)]
                for r in last:
                    recent.append((r.created, r.target, len(r.findings)))
                    recent = recent[-25:]
                    show(r)
                if len(last) == 2:
                    c.print(
                        tr(
                            "До → після заміни ключів на змінні середовища",
                            "Before → after moving keys to environment variables",
                        ),
                        f"{len(last[0].findings)} → {len(last[1].findings)}",
                        style="bold cyan",
                    )
                c.print(
                    tr(
                        "/export — HTML · /save — записати звіт на диск",
                        "/export for HTML · /save to persist reports",
                    )
                )
            elif entry == "/history":
                c.print(tr("Поточний сеанс", "Current session"))
                for stamp, name, n in reversed(recent):
                    c.print(stamp[:19], safe_text(name), str(n))
                c.print(tr("Збережені звіти · /load ID", "Saved reports · /load ID"))
                for p in (state_dir() / "reports").glob("*.json"):
                    try:
                        r = load_report(p.stem)
                    except (ValueError, OSError):
                        continue
                    c.print(p.stem, r.created[:19], safe_text(r.target), str(len(r.findings)))
            elif cmd == "/load":
                last = [load_report(arg)]
                show(last[0])
            elif entry in ("/save", "/export", "/export open"):
                if not last:
                    c.print(tr("Спочатку виконайте /demo", "Run /demo first"))
                    continue
                for r in last:
                    if entry == "/save":
                        save_report(r)
                        c.print(r.id)
                    else:
                        path = Path.home() / "Sentinel-Reports" / f"Sentinel-{r.id}.html"
                        private_write(path, render(r, "html"))
                        c.print(safe_text(str(path)))
                        if entry == "/export open":
                            webbrowser.open(path.as_uri())
            else:
                c.print("/help")
        except (EOFError, KeyboardInterrupt):
            return
        except (OSError, ValueError, RuntimeError) as exc:
            c.print(tr("Помилка", "Error"), safe_text(str(exc))[:230], style="yellow")
