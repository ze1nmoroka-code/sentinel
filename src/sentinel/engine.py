import ast
import os
import time
from collections.abc import Callable
from contextlib import ExitStack, closing, nullcontext

from sentinel.archive import archive_sources
from sentinel.config import Settings
from sentinel.detectors import default_detectors
from sentinel.detectors.secrets import SecretDetector
from sentinel.models import Report
from sentinel.policy import ScanPolicy, fingerprint, inline_ignored
from sentinel.repository import (
    CoverageLimit,
    GitOutputLimit,
    blob_reader,
    changed_git_sources,
    git,
    git_sources,
    github_url,
    local_sources,
    repository,
)
from sentinel.risk import assess


def scan(
    target: str,
    settings: Settings,
    branch: str | None = None,
    commit: str | None = None,
    depth: int | None = None,
    history: bool = True,
    dependencies: bool = True,
    offline: bool = False,
    progress: Callable[[str, int, int], None] | None = None,
    *,
    secrets_only: bool = False,
    include_vendor: bool = False,
    pedantic: bool = False,
    show_hint: bool = False,
    staged: bool = False,
    diff: str | None = None,
    policy: ScanPolicy | None = None,
) -> Report:
    changed = staged or diff is not None
    if changed and ("://" in target or branch or commit or (staged and diff is not None)):
        raise ValueError("Choose one local Git scope. Changed scans cannot use --branch or --commit.")
    if changed:
        history = False
    start = time.monotonic()
    deadline = start + settings.timeout
    if include_vendor:
        excluded = [name for name in settings.excluded if name not in ("vendor", "node_modules")]
        settings = settings.model_copy(update={"excluded": excluded})
    depth = depth or settings.history_depth
    if not 1 <= depth <= 1000:
        raise ValueError("History depth must be between 1 and 1000")
    detectors = (
        [SecretDetector(show_hint=show_hint, minimum_password_length=settings.minimum_password_length)]
        if secrets_only
        else default_detectors(
            pedantic=pedantic, show_hint=show_hint, minimum_password_length=settings.minimum_password_length
        )
    )
    if policy and policy.rules:
        detectors.extend(policy.rules)
    dependencies = dependencies and not secrets_only
    if dependencies:
        from sentinel.dependencies import audit_dependencies, parse_dependencies
    report = Report(target=target)
    deps = []
    seen = set()
    historical_bytes = 0
    content_findings = {}
    blob_ids = {}
    suppressed = 0

    def consume(source, historical=False):
        nonlocal historical_bytes, suppressed
        if time.monotonic() >= deadline:
            raise TimeoutError("Scan time limit exceeded")
        if policy and policy.ignore and policy.ignores(source.path):
            return True
        identity = (source.path, source.content_id) if source.content_id else None
        if identity in content_findings:
            for finding in content_findings[identity]:
                finding.first_commit = source.commit or finding.first_commit
                finding.last_commit = finding.last_commit or source.commit
            return True
        findings_before = len(report.findings)
        if historical:
            historical_bytes += len(source.text.encode("utf-8"))
            if (
                historical_bytes > settings.max_total_bytes
                or report.history_files_scanned >= settings.max_files
            ):
                return False
            report.history_files_scanned += 1
        else:
            report.files_scanned += 1
        if not secrets_only and source.path.endswith(".py"):
            try:
                ast.parse(source.text)
            except (SyntaxError, ValueError, RecursionError):
                report.warnings.append(
                    "A Python source could not be parsed; AST-based checks were skipped for that file"
                )
        inline_lines = (
            source.text.split("\n") if policy and policy.inline and "sentinel:ignore" in source.text else []
        )
        for detector in detectors:
            for finding in detector.scan(source):
                key = (
                    finding.rule,
                    finding.path,
                    finding.line,
                    finding.column,
                    finding.commit,
                    source.sample_offset,
                )
                if key in seen:
                    continue
                seen.add(key)
                finding.sample_offset = source.sample_offset
                finding.first_commit = finding.last_commit = source.commit
                if policy and (
                    (policy.baseline and fingerprint(finding) in policy.baseline)
                    or (
                        finding.line <= len(inline_lines)
                        and inline_ignored(inline_lines[finding.line - 1], finding.rule)
                    )
                ):
                    suppressed += 1
                    continue
                report.findings.append(finding)
                if len(report.findings) >= settings.max_findings:
                    report.warnings.append("Finding limit reached; analysis is incomplete")
                    return False
        if identity is not None and history:
            content_findings[identity] = report.findings[findings_before:]
        if not historical and dependencies:
            parsed, warnings = parse_dependencies(source)
            deps.extend(parsed)
            report.warnings.extend(warnings)
        if progress:
            progress(
                "History" if historical else "Sources",
                report.files_scanned + report.history_files_scanned,
                len(report.findings),
            )
        return True

    public = "://" in target and not (history or branch or commit or os.getenv("GITHUB_TOKEN"))
    context = (
        nullcontext((None, None, "/".join(github_url(target))))
        if public
        else repository(target, settings, branch, commit, depth)
    )
    with context as (root, revision, label), ExitStack() as stack:
        reader = None

        def snapshot(revision):
            nonlocal reader
            if reader is None:
                reader = stack.enter_context(blob_reader(root, deadline))
            return git_sources(
                root,
                revision,
                settings,
                report.warnings,
                report.skipped_files,
                blob_ids=blob_ids,
                read_blob=reader,
                deadline=deadline,
            )

        def history_git(args):
            return git(root, args, settings, deadline=deadline)

        report.target, report.revision = label, revision
        if public:
            sources = archive_sources(label, settings, report.warnings, report.skipped_files, deadline)
            report.coverage["scope"] = "GitHub default branch archive (no history)"
        elif changed:
            sources = changed_git_sources(
                root, settings, report.warnings, report.skipped_files, diff=diff, deadline=deadline
            )
            report.coverage["scope"] = (
                "staged changed blobs" if staged else "changed blobs at right-hand revision"
            )
        else:
            sources = (
                snapshot(revision)
                if revision
                else local_sources(root, settings, report.warnings, report.skipped_files)
            )
        complete = True
        try:
            for source in sources:
                if not consume(source):
                    complete = False
                    break
            source_limited = any(isinstance(warning, CoverageLimit) for warning in report.warnings)
            report.coverage["sources"] = "completed" if complete and not source_limited else "limited"
        except TimeoutError:
            complete = False
            report.warnings.append("Source scan timed out")
            report.coverage["sources"] = "limited (timeout)"
        except GitOutputLimit as error:
            complete = False
            report.warnings.append(str(error))
            report.coverage["sources"] = "limited (Git output size)"
        finally:
            sources.close()
        if history and complete:
            try:
                tip = revision or history_git(["rev-parse", "--verify", "HEAD^{commit}"]).decode().strip()
                commits = history_git(["rev-list", f"--max-count={depth + 1}", tip]).decode().splitlines()
                total = len(commits)
                if total > depth:
                    total = int(history_git(["rev-list", "--count", tip]).strip())
                shallow = history_git(["rev-parse", "--is-shallow-repository"]).strip() == b"true"
                history_warning_start = len(report.warnings)
                for old in commits[:depth]:
                    if old == revision:
                        continue
                    with closing(snapshot(old)) as historical_sources:
                        for source in historical_sources:
                            if not consume(source, True):
                                report.warnings.append("History resource or finding limit reached")
                                complete = False
                                break
                    if not complete:
                        break
                history_limited = any(
                    isinstance(warning, CoverageLimit) for warning in report.warnings[history_warning_start:]
                )
                if not complete or history_limited:
                    report.coverage["history"] = "limited (resource limit)"
                elif shallow and len(commits) < depth:
                    report.coverage["history"] = (
                        f"limited (shallow history, {len(commits)} commits available)"
                    )
                elif shallow:
                    report.coverage["history"] = (
                        f"last {min(depth, len(commits))} commits (shallow repository)"
                    )
                else:
                    report.coverage["history"] = f"last {min(depth, len(commits))} of {total} commits"
            except TimeoutError:
                report.warnings.append("Git history timed out")
                report.coverage["history"] = "limited (timeout)"
            except ValueError as error:
                report.warnings.append("Git history incomplete: " + str(error))
                report.coverage["history"] = (
                    "unavailable" if not (root / ".git").exists() and not revision else "limited (Git error)"
                )
        else:
            report.coverage["history"] = "disabled" if not history else "skipped after limit"
        if dependencies and not offline and not report.incomplete:
            if progress:
                progress("OSV", report.files_scanned, len(report.findings))
            findings, warnings = audit_dependencies(deps)
            room = settings.max_findings - len(report.findings)
            report.findings.extend(findings[:room])
            if len(findings) > room:
                report.warnings.append("Dependency finding limit reached")
            report.warnings.extend(warnings)
            report.coverage["dependencies"] = (
                f"OSV queried for {len(set(deps))} exact-version records"
                if not warnings and len(findings) <= room
                else "limited (see warnings)"
            )
        else:
            report.coverage["dependencies"] = (
                "offline; OSV not queried" if offline and dependencies else "disabled"
            )
    if len(report.skipped_files) > 25:
        report.warnings.append(f"+{len(report.skipped_files) - 25} more skipped paths")
    report.skipped_files = list(dict.fromkeys(report.skipped_files))
    report.warnings = list(dict.fromkeys(report.warnings))
    report.seconds = round(time.monotonic() - start, 3)
    if policy:
        report.coverage["policy"] = f"{suppressed} findings suppressed"
    assess(report)
    return report
