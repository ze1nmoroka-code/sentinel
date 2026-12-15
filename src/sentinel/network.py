import json
import re
import ssl
import sys
import urllib.error
import urllib.request
from urllib.parse import urljoin, urlsplit

from sentinel import __version__


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def allowed_github_api(url):
    if url == "https://api.github.com/repos/ze1nmoroka-code/sentinel/releases/latest":
        return True
    parts = urlsplit(url)
    return (
        parts.scheme == "https"
        and parts.netloc == "api.github.com"
        and not parts.query
        and not parts.fragment
        and re.fullmatch(r"/(?:repos/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+|repositories/[0-9]+)", parts.path)
        and all(piece not in (".", "..") for piece in parts.path.split("/"))
    )


def request_json(url: str, data: dict | None = None, token: str | None = None, limit: int = 4_000_000):
    if not (allowed_github_api(url) or url == "https://api.osv.dev/v1/querybatch"):
        raise ValueError("Network endpoint is not allowed")
    headers = {"User-Agent": f"Sentinel/{__version__}", "Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    payload = json.dumps(data).encode() if data is not None else None
    if payload is not None:
        headers["Content-Type"] = "application/json"
    handlers = [NoRedirect]
    if getattr(sys, "frozen", False):
        # Standalone builds may run without the build Python's certificate store.
        import certifi

        context = ssl.create_default_context()
        if not context.get_ca_certs():
            context.load_verify_locations(cafile=certifi.where())
        handlers.append(urllib.request.HTTPSHandler(context=context))
    opener = urllib.request.build_opener(*handlers)
    for _ in range(4):
        request = urllib.request.Request(url, data=payload, headers=headers)
        try:
            with opener.open(request, timeout=20) as response:
                raw = response.read(limit + 1)
                if len(raw) > limit:
                    raise ValueError("Network response exceeded its size limit")
                return json.loads(raw)
        except urllib.error.HTTPError as exc:
            location = exc.headers.get("Location")
            if exc.code in (301, 302, 307, 308) and location and allowed_github_api(url):
                next_url = urljoin(url, location)
                if not allowed_github_api(next_url):
                    raise ValueError("GitHub redirected to a disallowed endpoint") from None
                url = next_url
                continue
            raise ValueError(f"Remote API returned HTTP {exc.code}") from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise ValueError("Remote API could not be reached") from None
        except (UnicodeError, json.JSONDecodeError):
            raise ValueError("Remote API returned invalid JSON") from None
    raise ValueError("GitHub redirect limit reached")
