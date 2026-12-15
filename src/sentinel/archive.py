"""Public default-branch snapshots. Never extract or execute repository files."""

import io
import ssl
import stat
import time
import urllib.request
import zipfile
import zlib

from sentinel.network import NoRedirect
from sentinel.repository import CoverageLimit, decode_source, github_url, record_skip


def download(label, settings, deadline):
    owner, name = github_url("https://github.com/" + label)
    url = f"https://codeload.github.com/{owner}/{name}/zip/HEAD"
    ctx = ssl.create_default_context()
    if not ctx.get_ca_certs():
        import certifi

        ctx.load_verify_locations(cafile=certifi.where())
    opener = urllib.request.build_opener(NoRedirect, urllib.request.HTTPSHandler(context=ctx))
    data = io.BytesIO()
    with opener.open(url, timeout=min(settings.timeout, 30)) as response:
        while chunk := response.read(65536):
            if time.monotonic() >= deadline:
                raise TimeoutError
            if data.tell() + len(chunk) > settings.max_download_bytes:
                raise ValueError("GitHub archive exceeds download limit")
            data.write(chunk)
    return data


def members(archive, settings, warnings, skipped, deadline):
    total = 0
    for n, item in enumerate(archive.infolist()):
        if time.monotonic() >= deadline:
            raise TimeoutError
        if n >= settings.max_files:
            warnings.append(CoverageLimit("Archive entry limit reached"))
            return
        if item.is_dir():
            continue
        path = item.filename.partition("/")[2]
        parts = path.split("/")
        if not path or any(p in ("", ".", "..") for p in parts) or "\\" in path:
            raise ValueError("Invalid GitHub archive path")
        if stat.S_ISLNK(item.external_attr >> 16) or any(p in settings.excluded for p in parts):
            record_skip(path, "Link or excluded path", warnings, skipped)
            continue
        if len(parts) > settings.max_tree_depth or item.file_size > settings.max_file_bytes:
            record_skip(path, "Archive depth or size limit", warnings, skipped, limited=True)
            continue
        total += item.file_size
        if total > settings.max_total_bytes:
            warnings.append(CoverageLimit("Archive content size limit reached"))
            return
        if item.compress_type not in (0, 8) or item.flag_bits & 1:
            raise ValueError("Unsupported GitHub archive format")
        source = decode_source(path, archive.read(item), warnings, skipped=skipped)
        if source:
            yield source


def archive_sources(label, settings, warnings, skipped, deadline):
    try:
        with download(label, settings, deadline) as data, zipfile.ZipFile(data) as archive:
            if not archive.infolist():
                raise ValueError("Empty GitHub archive")
            yield from members(archive, settings, warnings, skipped, deadline)
    except urllib.error.HTTPError as exc:
        raise ValueError(
            f"GitHub archive HTTP {exc.code}. Check the public URL or scan a local folder."
        ) from None
    except (OSError, zipfile.BadZipFile, zlib.error, EOFError) as exc:
        raise ValueError("Cannot read GitHub archive. Check connection or scan a local folder.") from exc
