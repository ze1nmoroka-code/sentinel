"""Explicit operator-controlled scan policy."""

import hashlib
import json
import re
import tomllib
from dataclasses import dataclass
from fnmatch import fnmatchcase
from pathlib import Path

from sentinel.models import Finding, Severity

INLINE = re.compile(r"\s#\s*sentinel:ignore\s+([\w/-]{1,80})\s+--\s+(\S[^\r\n]{5,200})$")
SAFE_FRAGMENT = re.compile(r"\[([A-Za-z0-9_+./=-]{1,64})\]\{([0-9]{1,3}),([0-9]{1,3})\}")


def read_policy(path: Path, limit: int) -> str:
    with path.open("rb") as stream:
        content = stream.read(limit + 1)
    if len(content) > limit:
        raise ValueError("Policy exceeds the maximum size.")
    return content.decode("utf-8")


def fingerprint(finding: Finding) -> str:
    """Identify a report position without hashing its candidate or evidence."""
    position = [
        finding.rule,
        finding.path,
        finding.line,
        finding.column,
        finding.sample_offset,
        finding.commit,
    ]
    return hashlib.sha256(json.dumps(position, separators=(",", ":")).encode()).hexdigest()


def baseline_data(findings: list[Finding]) -> str:
    return json.dumps({"version": 1, "fingerprints": sorted({fingerprint(f) for f in findings})}, indent=2)


def load_baseline(path: Path) -> frozenset[str]:
    data = json.loads(read_policy(path, 8_000_000))
    if not isinstance(data, dict) or data.get("version") != 1:
        raise ValueError("Unsupported baseline version.")
    items = data.get("fingerprints")
    if not isinstance(items, list) or not all(
        isinstance(item, str) and re.fullmatch(r"[0-9a-f]{64}", item) for item in items
    ):
        raise ValueError("Invalid baseline fingerprint.")
    return frozenset(items)


def load_ignore(path: Path) -> tuple[str, ...]:
    return tuple(
        line
        for raw in read_policy(path, 16_000).splitlines()
        if (line := raw.strip()) and not line.startswith("#")
    )


def inline_ignored(line: str, rule: str) -> bool:
    match = INLINE.search(line)
    if match is None or match[1] != rule:
        return False
    # A hash inside a quoted literal does not start an inline directive.
    prefix = line[: match.start()]
    return len(re.findall(r"""(?<!\\)['"]""", prefix)) % 2 == 0


@dataclass(frozen=True)
class CustomRule:
    id: str
    prefix: str
    pattern: re.Pattern

    def scan(self, source):
        if self.prefix not in source.text:
            return
        for number, line in enumerate(source.text.split("\n"), 1):
            for match in self.pattern.finditer(line):
                yield Finding(
                    rule=f"secret/custom-{self.id}",
                    category="secret",
                    title="Custom credential format",
                    path=source.path,
                    line=number,
                    column=match.start() + 1,
                    commit=source.commit,
                    severity=Severity.HIGH,
                    confidence=0.85,
                    explanation="Matches an explicitly loaded rule.",
                    recommendation="Revoke or rotate the matching credential if it is active.",
                    evidence="[REDACTED]",
                )


def load_rules(path: Path) -> tuple[CustomRule, ...]:
    rows = tomllib.loads(read_policy(path, 32_000)).get("rules")
    if not isinstance(rows, list) or len(rows) > 32:
        raise ValueError("Expected at most 32 custom rules.")
    rules = []
    ids = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"id", "prefix", "pattern"}:
            raise ValueError("Each custom rule requires id, prefix and pattern.")
        identifier, prefix, pattern = (row[key] for key in ("id", "prefix", "pattern"))
        if not all(isinstance(item, str) for item in (identifier, prefix, pattern)):
            raise ValueError("Custom rule fields must be strings.")
        shape = SAFE_FRAGMENT.fullmatch(pattern)
        if (
            not re.fullmatch(r"[a-z][a-z0-9-]{0,39}", identifier)
            or identifier in ids
            or not re.fullmatch(r"[A-Za-z0-9_.-]{3,32}", prefix)
            or shape is None
            or not 1 <= int(shape[2]) <= int(shape[3]) <= 256
        ):
            raise ValueError("Custom pattern must be one bounded character class with a literal prefix.")
        try:
            compiled = re.compile(rf"(?<![\w-]){re.escape(prefix)}{pattern}(?![\w-])")
        except re.error as error:
            raise ValueError("Invalid custom character class.") from error
        ids.add(identifier)
        rules.append(CustomRule(identifier, prefix, compiled))
    return tuple(rules)


@dataclass(frozen=True)
class ScanPolicy:
    baseline: frozenset[str] = frozenset()
    ignore: tuple[str, ...] = ()
    inline: bool = False
    rules: tuple[CustomRule, ...] = ()

    def ignores(self, path: str) -> bool:
        return any(fnmatchcase(path, pattern) for pattern in self.ignore)
