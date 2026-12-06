import json
import logging
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Annotated

import typer
from pydantic import ValidationError
from rich.console import Console
from rich.table import Table

from sentinel import __version__
from sentinel.config import (
    Settings,
    config_path,
    load_report,
    private_write,
    save_config,
    save_report,
    state_dir,
)
from sentinel.engine import scan as run_scan
from sentinel.models import Report
from sentinel.policy import ScanPolicy, baseline_data, load_baseline, load_ignore, load_rules
from sentinel.reports import render, safe_text

app = typer.Typer(
    no_args_is_help=False,
    help="Static security auditing for GitHub and local repositories.",
    pretty_exceptions_enable=False,
)
console = Console(stderr=True, markup=False, highlight=False)
logger = logging.getLogger("sentinel")


def save_or_warn(report: Report) -> None:
    try:
        save_report(report)
    except (OSError, ValueError):
        console.print("Warning: could not save the report to local state.")


def summary(report: Report, verbose: bool = False, saved: bool = True):
    console.print(f"SENTINEL {__version__}  |  SECURITY REPORT")
    console.print(safe_text(report.target))
    console.print(
        f"Files: {report.files_scanned} · Historical files: {report.history_files_scanned} · {report.seconds}s"
    )
    table = Table("Risk", "Count")
    for severity in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"):
        table.add_row(severity, str(sum(f.severity == severity for f in report.findings)))
    console.print(table)
    console.print(f"Security Score: {report.score}/100 (heuristic)")
    console.print(
        "Status: SCAN INCOMPLETE"
        if report.incomplete
        else "Status: REVIEW REQUIRED"
        if report.requires_attention
        else "Status: NO ATTENTION-LEVEL FINDINGS IN SCANNED SCOPE"
    )
    findings = Table("Risk", "Location", "Finding", "Confidence")
    for f in report.findings[: 200 if verbose else 30]:
        location = f"{f.path}:{f.line}:{f.column}"
        if f.sample_offset:
            location += f" (sample at byte {f.sample_offset})"
        findings.add_row(f.severity, safe_text(location), safe_text(f.title), f"{f.confidence:.0%}")
    if report.findings:
        console.print(findings)
    if len(report.findings) > (200 if verbose else 30):
        console.print(
            "Additional findings are available in the saved report."
            if saved
            else "Additional findings omitted. Use --format json for the full report."
        )
    for warning in report.warnings:
        console.print("Warning: " + safe_text(warning))
    for key, value in report.coverage.items():
        console.print(f"Coverage — {key}: {safe_text(value)}")
    console.print("Report ID: " + report.id)


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    if ctx.invoked_subcommand:
        return
    if not console.is_terminal:
        typer.echo(ctx.get_help())
        return
    interactive(ctx)


def interactive(ctx: typer.Context) -> None:
    scan_command = ctx.command.get_command(ctx, "scan")
    assert scan_command is not None
    console.print(f"Sentinel {__version__} · GitHub secret scanner")
    console.print("Enter /help for commands or paste a GitHub repository URL.")
    while True:
        try:
            entry = input("sentinel> ").strip()
        except (EOFError, KeyboardInterrupt):
            console.print()
            return
        command, _, target = entry.partition(" ")
        target = target.strip()
        if entry.startswith("https://"):
            command, target = "/scan", entry
        if not command:
            continue
        if command == "/exit" and not target:
            return
        if command == "/help" and not target:
            console.print(
                "/scan <GitHub URL or local folder>  Scan current files for potential secrets\n"
                "/demo                              Scan a built-in synthetic example\n"
                "/version                           Show the installed version\n"
                "/exit                              Close Sentinel\n"
                "Example: /scan https://github.com/ze1nmoroka-code/sentinel"
            )
        elif command == "/version" and not target:
            typer.echo(__version__)
        elif command == "/scan" and target:
            scan_interactive(ctx, scan_command, target)
        elif command == "/demo" and not target:
            with TemporaryDirectory(prefix="sentinel-demo-") as directory:
                token = "AKIA" + "0123456789ABCDEF"
                (Path(directory) / "config.py").write_text(f'ACCESS_KEY = "{token}"\n', encoding="utf-8")
                console.print("Synthetic example. Expected: one AWS access-key finding.")
                scan_interactive(ctx, scan_command, directory)
        else:
            console.print("Enter /help for usage. /scan requires a GitHub URL or local folder.")


def scan_interactive(ctx: typer.Context, command, target: str) -> None:
    if len(target) >= 2 and target[0] == target[-1] and target[0] in ('"', "'"):
        target = target[1:-1]
    try:
        arguments = ["--secrets-only", "--no-history", "--offline", "--no-save", "--", target]
        with command.make_context("scan", arguments, parent=ctx) as scan_ctx:
            command.invoke(scan_ctx)
    except typer.Exit:
        # Scan status is already printed. Keep the session open for the next command.
        pass


@app.command()
def scan(
    target: Annotated[str, typer.Argument(help="HTTPS GitHub URL or local directory")],
    branch: Annotated[str | None, typer.Option()] = None,
    commit: Annotated[str | None, typer.Option()] = None,
    depth: Annotated[int | None, typer.Option(min=1, max=1000)] = None,
    baseline: Annotated[Path | None, typer.Option("--baseline")] = None,
    write_baseline: Annotated[Path | None, typer.Option("--write-baseline")] = None,
    ignore_file: Annotated[Path | None, typer.Option("--ignore-file")] = None,
    inline_suppressions: Annotated[bool, typer.Option("--inline-suppressions")] = False,
    rules: Annotated[Path | None, typer.Option("--rules")] = None,
    staged: Annotated[bool, typer.Option("--staged")] = False,
    diff: Annotated[str | None, typer.Option(help="Scan changed blobs at B for A..B")] = None,
    no_history: Annotated[bool, typer.Option("--no-history")] = False,
    no_dependencies: Annotated[bool, typer.Option("--no-dependencies")] = False,
    offline: Annotated[
        bool, typer.Option(help="Disable OSV queries; use local targets for fully offline scans")
    ] = False,
    format: Annotated[str | None, typer.Option(help="json, html or sarif")] = None,
    output: Annotated[Path | None, typer.Option()] = None,
    show_hint: Annotated[bool, typer.Option("--show-hint")] = False,
    pedantic: Annotated[bool, typer.Option("--pedantic")] = False,
    include_vendor: Annotated[bool, typer.Option("--include-vendor")] = False,
    secrets_only: Annotated[bool, typer.Option("--secrets-only")] = False,
    no_save: Annotated[bool, typer.Option("--no-save")] = False,
    quiet: Annotated[bool, typer.Option("--quiet", "-q")] = False,
    verbose: Annotated[bool, typer.Option("--verbose", "-v")] = False,
):
    if format not in (None, "json", "html", "sarif") or branch and commit:
        console.print("Choose a supported format and only one of --branch or --commit.")
        raise typer.Exit(2)
    try:
        settings = Settings.load()
        policy = (
            ScanPolicy(
                baseline=load_baseline(baseline) if baseline else frozenset(),
                ignore=load_ignore(ignore_file) if ignore_file else (),
                inline=inline_suppressions,
                rules=load_rules(rules) if rules else (),
            )
            if baseline or ignore_file or inline_suppressions or rules
            else None
        )
        if baseline and write_baseline:
            raise ValueError("Select either --baseline or --write-baseline.")
        with (
            console.status("Scanning sources…", spinner="dots")
            if not quiet and console.is_terminal
            else _NullStatus() as status
        ):

            def progress(stage, count, findings):
                if status:
                    status.update(f"{stage} · {count} files · {findings} findings")

            result = run_scan(
                target,
                settings,
                branch,
                commit,
                depth,
                not no_history,
                not no_dependencies,
                offline,
                progress,
                secrets_only=secrets_only,
                include_vendor=include_vendor,
                pedantic=pedantic,
                show_hint=show_hint,
                staged=staged,
                diff=diff,
                policy=policy,
            )
        if write_baseline:
            if result.incomplete:
                raise typer.Exit(result.exit_code)
            private_write(write_baseline, baseline_data(result.findings))
        if not no_save:
            save_or_warn(result)
        if format or output:
            content = render(result, format or "json")
            if output:
                private_write(output, content)
            else:
                typer.echo(content)
        if not quiet:
            summary(result, verbose, saved=not no_save)
    except KeyboardInterrupt:
        console.print("Scan interrupted.")
        raise typer.Exit(2)
    except ValidationError:
        console.print("Configuration validation failed; correct the config file before retrying.")
        raise typer.Exit(2)
    except ValueError as error:
        console.print("Scan failed: " + safe_text(str(error)))
        raise typer.Exit(2)
    except (OSError, RuntimeError) as error:
        logger.debug("Scan failed with a handled execution or configuration error")
        console.print(
            f"Scan failed: {type(error).__name__}; check filesystem permissions and Git availability."
        )
        raise typer.Exit(2)
    raise typer.Exit(result.exit_code)


class _NullStatus:
    def __enter__(self):
        return None

    def __exit__(self, *args):
        return False


@app.command()
def history():
    """List saved scan reports."""
    directory = state_dir() / "reports"
    table = Table("ID", "Date", "Target", "Findings")
    reports = []
    for path in directory.glob("*.json"):
        try:
            result = load_report(path.stem)
            reports.append(result)
        except (OSError, ValueError):
            console.print("Warning: unreadable report skipped")
    for result in sorted(reports, key=lambda item: item.created, reverse=True):
        table.add_row(result.id, result.created, safe_text(result.target), str(len(result.findings)))
    console.print(table)


@app.command()
def report(
    id: Annotated[str, typer.Argument()],
    format: Annotated[str | None, typer.Option()] = None,
    output: Annotated[Path | None, typer.Option()] = None,
    category: Annotated[str | None, typer.Option(help="Filter findings by category")] = None,
    path: Annotated[str | None, typer.Option(help="Filter findings by path substring")] = None,
):
    """View or export a saved report."""
    try:
        result = load_report(id)
        if category:
            result.findings = [f for f in result.findings if f.category == category]
        if path:
            result.findings = [f for f in result.findings if path in f.path]
        if format or output:
            content = render(result, format or "json")
            if output:
                private_write(output, content)
            else:
                typer.echo(content)
        else:
            summary(result, True)
    except (OSError, ValueError):
        console.print("Unable to read or export report.")
        raise typer.Exit(2)


@app.command()
def config(
    key: Annotated[str | None, typer.Option(help="Setting name")] = None,
    value: Annotated[str | None, typer.Option(help="JSON-encoded setting value")] = None,
):
    """Display settings or persist a validated setting."""
    try:
        settings = Settings.load()
        if key is not None or value is not None:
            if key is None or value is None:
                raise ValueError("Both key and value are required")
            data = settings.model_dump()
            data[key] = json.loads(value)
            settings = Settings.model_validate(data)
            save_config(settings)
        typer.echo(settings.model_dump_json(indent=2))
        console.print("Configuration: " + safe_text(str(config_path())))
    except (OSError, ValueError):
        console.print("Invalid configuration or setting value.")
        raise typer.Exit(2)


@app.command()
def version():
    """Display installed version."""
    typer.echo(__version__)


@app.command()
def update():
    """Display update instructions."""
    console.print(
        "OSV advisories are queried live on every online scan.\nUpdate Sentinel through the package source used to install it.\nLocal checkout: python -m pip install .\nArch package: rebuild the current release with makepkg -si.\nNo AUR release is claimed by this command."
    )
