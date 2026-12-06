import base64
import codecs
import hashlib
import os
import re
import signal
import stat
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import urlsplit

from sentinel.config import Settings
from sentinel.models import Source
from sentinel.network import request_json


def process_options() -> dict:
    if os.name == "nt":
        return {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
    return {"start_new_session": True}


def stop_process(process: subprocess.Popen) -> None:
    if process.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/PID", str(process.pid), "/T", "/F"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    if process.poll() is None:
        process.kill()
    process.wait()


def github_url(value: str) -> tuple[str, str]:
    parsed = urlsplit(value)
    if parsed.scheme != "https" or parsed.netloc.lower() != "github.com" or parsed.query or parsed.fragment:
        raise ValueError(
            "Use https://github.com/owner/repository without credentials, ports or query parameters"
        )
    parts = parsed.path.strip("/").split("/")
    if len(parts) != 2 or not all(
        re.fullmatch(r"[A-Za-z0-9_.-]{1,100}", p) and p not in (".", "..") for p in parts
    ):
        raise ValueError("Invalid GitHub repository path")
    name = parts[1].removesuffix(".git")
    if not name or name in (".", ".."):
        raise ValueError("Invalid GitHub repository name")
    return parts[0], name


def validate_ref(value: str) -> str:
    if (
        not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_./-]{0,200}", value)
        or any(x in value for x in ("..", "//", "@{"))
        or value.endswith(("/", ".", ".lock"))
    ):
        raise ValueError("Invalid branch or commit reference")
    return value


def git_env(token: str | None = None) -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    if getattr(sys, "frozen", False) and sys.platform.startswith("linux"):
        original = env.pop("LD_LIBRARY_PATH_ORIG", None)
        if original is None:
            env.pop("LD_LIBRARY_PATH", None)
        else:
            env["LD_LIBRARY_PATH"] = original
    env.update(
        GIT_CONFIG_NOSYSTEM="1",
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_TERMINAL_PROMPT="0",
        GIT_NO_REPLACE_OBJECTS="1",
        GIT_LFS_SKIP_SMUDGE="1",
    )
    if token:
        encoded = base64.b64encode(f"x-access-token:{token}".encode()).decode()
        env.update(
            GIT_CONFIG_COUNT="1",
            GIT_CONFIG_KEY_0="http.https://github.com/.extraheader",
            GIT_CONFIG_VALUE_0=f"AUTHORIZATION: basic {encoded}",
        )
    return env


def git_command(root: Path, args: list[str]) -> list[str]:
    return [
        "git",
        "--no-optional-locks",
        "-c",
        "core.hooksPath=" + os.devnull,
        "-c",
        "core.fsmonitor=false",
        "-c",
        "credential.helper=",
        "-c",
        "http.followRedirects=false",
        "-c",
        "protocol.ext.allow=never",
        "-c",
        "protocol.file.allow=never",
        "-C",
        str(root),
        *args,
    ]


@contextmanager
def git_reader(root, args, deadline, *, interactive=False):
    with (
        subprocess.Popen(
            git_command(root, args),
            env=git_env(),
            stdin=subprocess.PIPE if interactive else subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            **process_options(),
        ) as process,
        ThreadPoolExecutor(max_workers=1) as reader,
    ):

        def run(operation):
            return reader.submit(operation).result(timeout=max(0, deadline - time.monotonic()))

        try:
            yield process, run
        finally:
            stop_process(process)


def git(root: Path, args: list[str], settings: Settings, limit: int = 4_000_000, *, deadline=None) -> bytes:
    if deadline is None:
        deadline = time.monotonic() + settings.timeout
    with git_reader(root, args, deadline) as (process, run):
        output = run(lambda: process.stdout.read(limit + 1))
        if len(output) > limit:
            raise GitOutputLimit("Git output exceeded its size limit")
        try:
            returncode = process.wait(timeout=max(0, deadline - time.monotonic()))
        except subprocess.TimeoutExpired as error:
            raise TimeoutError("Git operation timed out") from error
        if returncode:
            raise ValueError("Git operation failed; check repository and revision")
        return output


@contextmanager
def blob_reader(root, deadline):
    with git_reader(root, ["cat-file", "--batch"], deadline, interactive=True) as (process, run):

        def read_blob(oid, size):
            def request():
                process.stdin.write(oid + b"\n")
                process.stdin.flush()
                header = process.stdout.readline(256)
                if header.split() != [oid, b"blob", str(size).encode("ascii")]:
                    raise ValueError("Unexpected Git blob response")
                data = process.stdout.read(size + 1)
                if len(data) != size + 1 or not data.endswith(b"\n"):
                    raise ValueError("Truncated Git blob response")
                return data[:-1]

            return run(request)

        yield read_blob


def directory_size(root):
    size = 0
    for path in root.rglob("*"):
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISREG(info.st_mode):
            size += info.st_size
    return size


@contextmanager
def repository(target: str, settings: Settings, branch: str | None, commit: str | None, depth: int):
    if branch:
        validate_ref(branch)
    if commit and not re.fullmatch(r"[a-fA-F0-9]{7,40}", commit):
        raise ValueError("Commit must be a hexadecimal Git object ID")
    if "://" not in target:
        root = Path(target).resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Local target must be a directory")
        revision = commit or branch
        if revision:
            revision = git(root, ["rev-parse", "--verify", revision + "^{commit}"], settings).decode().strip()
        yield root, revision, str(root)
        return
    owner, name = github_url(target)
    if commit and len(commit) != 40:
        raise ValueError("Remote commits require the full 40-character SHA")
    token = os.environ.get("GITHUB_TOKEN")
    info = request_json(f"https://api.github.com/repos/{owner}/{name}", token=token)
    if not isinstance(info, dict) or not isinstance(info.get("default_branch"), str):
        raise ValueError("GitHub returned invalid repository metadata")
    canonical = info.get("full_name")
    if canonical is not None:
        if not isinstance(canonical, str):
            raise ValueError("GitHub returned an invalid repository name")
        owner, name = github_url("https://github.com/" + canonical)
    ref = commit or branch or info.get("default_branch", "main")
    validate_ref(ref)
    with tempfile.TemporaryDirectory(prefix="sentinel-") as temporary:
        root = Path(temporary)
        git(root, ["init", "--bare", "--quiet"], settings)
        args = [
            "fetch",
            "--quiet",
            "--no-tags",
            "--no-recurse-submodules",
            f"--depth={depth}",
            f"https://github.com/{owner}/{name}.git",
            ref,
        ]
        with subprocess.Popen(
            git_command(root, args),
            env=git_env(token),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            **process_options(),
        ) as process:
            start = time.monotonic()
            try:
                while process.poll() is None:
                    size = directory_size(root)
                    if size > settings.max_download_bytes or time.monotonic() - start > settings.timeout:
                        raise ValueError("Repository download exceeded size or time limit")
                    try:
                        process.wait(timeout=0.25)
                    except subprocess.TimeoutExpired:
                        pass
                if process.returncode:
                    raise ValueError("GitHub fetch failed; check access and revision")
                if directory_size(root) > settings.max_download_bytes:
                    raise ValueError("Repository download exceeded size limit")
            finally:
                if process.poll() is None:
                    stop_process(process)
        revision = git(root, ["rev-parse", "--verify", "FETCH_HEAD^{commit}"], settings).decode().strip()
        yield root, revision, f"{owner}/{name}"


class CoverageLimit(str):
    """Distinguish lost coverage from exclusions that define the scan scope."""


class GitOutputLimit(ValueError):
    """Git output could not be read within the configured size bound."""


def record_skip(path, reason, warnings, skipped, *, limited=False):
    if skipped is None or len(skipped) < 25:
        message = f"{reason}: {path}"
        warnings.append(CoverageLimit(message) if limited else message)
    elif limited:
        summary = CoverageLimit("Additional unreadable or resource-limited paths were skipped")
        if not warnings or warnings[-1] != summary:
            warnings.append(summary)
    if skipped is not None:
        skipped.append(path)


def local_sources(root: Path, settings: Settings, warnings: list[str], skipped: list[str] | None = None):
    total = count = 0
    start = time.monotonic()
    stack = [(root, "", 0)]
    while stack:
        directory, prefix, depth = stack.pop()
        try:
            entries = os.scandir(directory)
        except OSError:
            record_skip(
                prefix or ".",
                "Directory unreadable",
                warnings,
                skipped,
                limited=True,
            )
            continue
        with entries:
            for entry in entries:
                if time.monotonic() - start > settings.timeout:
                    raise TimeoutError("File traversal timed out")
                count += 1
                if count > settings.max_files:
                    warnings.append(CoverageLimit("Filesystem entry limit reached"))
                    return
                path = prefix + "/" + entry.name if prefix else entry.name
                if entry.name in settings.excluded:
                    if entry.name != ".git":
                        record_skip(path, "Path excluded", warnings, skipped)
                    continue
                try:
                    if entry.is_symlink() or getattr(entry, "is_junction", lambda: False)():
                        record_skip(path, "Symbolic link or junction skipped", warnings, skipped)
                        continue
                    if entry.is_dir(follow_symlinks=False):
                        if depth < settings.max_tree_depth:
                            stack.append((entry.path, path, depth + 1))
                        else:
                            record_skip(
                                path, "Directory depth limit reached", warnings, skipped, limited=True
                            )
                        continue
                    if not entry.is_file(follow_symlinks=False):
                        record_skip(path, "Special file skipped", warnings, skipped)
                        continue
                    fd = os.open(
                        entry.path,
                        os.O_RDONLY
                        | getattr(os, "O_NOFOLLOW", 0)
                        | getattr(os, "O_NONBLOCK", 0)
                        | getattr(os, "O_BINARY", 0),
                    )
                    with os.fdopen(fd, "rb") as stream:
                        info = os.fstat(stream.fileno())
                        if not stat.S_ISREG(info.st_mode):
                            record_skip(path, "Special file skipped", warnings, skipped)
                            continue
                        if info.st_size <= settings.max_file_bytes:
                            data = stream.read(settings.max_file_bytes + 1)
                            if len(data) > settings.max_file_bytes:
                                record_skip(
                                    path, "Growing oversized file skipped", warnings, skipped, limited=True
                                )
                                continue
                            samples = [(None, data)]
                        else:
                            record_skip(
                                path,
                                "Oversized file sampled (middle skipped)",
                                warnings,
                                skipped,
                                limited=True,
                            )
                            stream.seek(0)
                            size = min(64 * 1024, settings.max_file_bytes // 2)
                            head = stream.read(size)
                            offset = max(size, info.st_size - size)
                            # Keep the tail aligned with UTF-16 and UTF-32 code units.
                            offset = (offset + 3) // 4 * 4
                            stream.seek(offset)
                            samples = [(0, head), (offset, stream.read(size))]
                    total += sum(len(data) for _, data in samples)
                    if total > settings.max_total_bytes:
                        warnings.append(CoverageLimit("Total content size limit reached"))
                        return
                    signature = next(
                        (
                            bom
                            for bom in (
                                codecs.BOM_UTF32_LE,
                                codecs.BOM_UTF32_BE,
                                codecs.BOM_UTF16_LE,
                                codecs.BOM_UTF16_BE,
                                codecs.BOM_UTF8,
                            )
                            if samples[0][1].startswith(bom)
                        ),
                        b"",
                    )
                    for offset, data in samples:
                        source = decode_source(
                            path, (signature if offset else b"") + data, warnings, skipped=skipped
                        )
                        if source:
                            if offset is not None:
                                source.sample_offset = offset
                                source.content_id = None
                            yield source
                except OSError:
                    record_skip(path, "A file could not be read", warnings, skipped, limited=True)


def decode_source(path: str, data: bytes, warnings: list[str], commit=None, *, skipped=None):
    def source(text):
        identity = hashlib.sha256(data).hexdigest()
        return Source(path=path, text=text, commit=commit, content_id=identity)

    for markers, encoding in (
        ((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE), "utf-32"),
        ((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE), "utf-16"),
        ((codecs.BOM_UTF8,), "utf-8-sig"),
    ):
        if data.startswith(markers):
            text = data.decode(encoding, errors="replace")
            if not text:
                record_skip(path, "Empty BOM-only file skipped", warnings, skipped)
                return None
            return source(text)
    if b"\0" in data:
        record_skip(path, "Binary file skipped", warnings, skipped)
        return None
    for encoding in ("utf-8", "cp1251", "cp1252", "latin-1"):
        try:
            return source(data.decode(encoding))
        except UnicodeDecodeError:
            continue
    raise AssertionError("Latin-1 decoding accepts every byte")


def git_sources(
    root: Path,
    revision: str,
    settings: Settings,
    warnings: list[str],
    skipped: list[str] | None = None,
    *,
    blob_ids: dict[tuple[bytes, str], str | None] | None = None,
    read_blob=None,
    deadline=None,
):
    if deadline is None:
        deadline = time.monotonic() + settings.timeout
    if read_blob is None:
        with blob_reader(root, deadline) as reader:
            yield from git_sources(
                root,
                revision,
                settings,
                warnings,
                skipped,
                blob_ids=blob_ids,
                read_blob=reader,
                deadline=deadline,
            )
        return
    tree = git(
        root, ["ls-tree", "-rlz", revision], settings, limit=settings.max_files * 1024, deadline=deadline
    )
    count = total = 0
    if blob_ids is None:
        blob_ids = {}
    for entry in tree.split(b"\0"):
        if not entry:
            continue
        count += 1
        if count > settings.max_files:
            warnings.append(CoverageLimit("Git tree file limit reached"))
            return
        meta, path_bytes = entry.split(b"\t", 1)
        mode, kind, oid, size = meta.split()
        path = path_bytes.decode("utf-8", "replace")
        if mode not in (b"100644", b"100755") or kind != b"blob":
            record_skip(path, "Git symlink or submodule skipped", warnings, skipped)
            continue
        parts = path.split("/")
        if len(parts) > settings.max_tree_depth:
            record_skip(path, "Git path depth limit reached", warnings, skipped, limited=True)
            continue
        if any(p in settings.excluded for p in parts):
            record_skip(path, "Git path excluded by traversal settings", warnings, skipped)
            continue
        if int(size) > settings.max_file_bytes:
            record_skip(path, "Oversized Git blob skipped", warnings, skipped, limited=True)
            continue
        key = (oid, path)
        if key in blob_ids:
            identity = blob_ids[key]
            if identity is not None:
                yield Source(path=path, text="", commit=revision, content_id=identity)
            continue
        total += int(size)
        if total > settings.max_total_bytes:
            warnings.append(CoverageLimit("Git content size limit reached"))
            return
        data = read_blob(oid, int(size))
        source = decode_source(path, data, warnings, revision, skipped=skipped)
        blob_ids[key] = source.content_id if source else None
        if source:
            yield source


def changed_git_sources(root, settings, warnings, skipped, *, diff, deadline):
    """Read changed regular blobs from the index or a resolved right-hand revision."""
    prefix = git(root, ["rev-parse", "--show-prefix"], settings, deadline=deadline)
    if prefix.strip():
        raise ValueError("Run a changed-files scan from the repository root")
    revisions = ["--cached"]
    revision = None
    if diff is not None:
        refs = diff.split("..")
        if len(refs) != 2:
            raise ValueError("Use --diff A..B with two commit references")
        revisions = [
            git(root, ["rev-parse", "--verify", validate_ref(ref) + "^{commit}"], settings, deadline=deadline)
            .decode()
            .strip()
            for ref in refs
        ]
        revision = revisions[-1]
    raw = git(
        root,
        ["diff", "--raw", "-z", "--no-abbrev", "--no-renames", "--no-ext-diff", *revisions, "--"],
        settings,
        limit=settings.max_files * 1024,
        deadline=deadline,
    )
    entries = raw.split(b"\0")
    if len(entries) // 2 > settings.max_files:
        warnings.append(CoverageLimit("Changed file limit reached"))
        return
    total = 0
    with git_reader(root, ["cat-file", "--batch-check"], deadline, interactive=True) as (process, run):
        with blob_reader(root, deadline) as read_blob:
            for metadata, path_bytes in zip(entries[:-1:2], entries[1:-1:2], strict=True):
                _, mode, _, oid, status = metadata.split()
                path = path_bytes.decode("utf-8", "replace")
                if status == b"U":
                    record_skip(path, "Unmerged path skipped", warnings, skipped, limited=True)
                    continue
                if mode not in (b"100644", b"100755"):
                    continue
                parts = path.split("/")
                if len(parts) > settings.max_tree_depth:
                    record_skip(path, "Git path depth limit reached", warnings, skipped, limited=True)
                    continue
                if any(part in settings.excluded for part in parts):
                    record_skip(path, "Git path excluded by traversal settings", warnings, skipped)
                    continue

                def size_header(oid):
                    process.stdin.write(oid + b"\n")
                    process.stdin.flush()
                    return process.stdout.readline(256).split()

                info = run(lambda: size_header(oid))
                if len(info) != 3 or info[:2] != [oid, b"blob"]:
                    record_skip(path, "Changed blob unavailable", warnings, skipped, limited=True)
                    continue
                size = int(info[2])
                if size > settings.max_file_bytes:
                    record_skip(path, "Oversized Git blob skipped", warnings, skipped, limited=True)
                    continue
                total += size
                if total > settings.max_total_bytes:
                    warnings.append(CoverageLimit("Changed file content size limit reached"))
                    return
                source = decode_source(path, read_blob(oid, size), warnings, revision, skipped=skipped)
                if source is not None:
                    yield source
