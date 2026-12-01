import base64
import json
import math
import re
from collections import Counter
from pathlib import PurePosixPath
from urllib.parse import unquote, urlsplit
from zlib import crc32

from sentinel.detectors.provider_formats import PREFIXED, context_candidates, has_pem_body
from sentinel.models import Finding, Severity, Source


def urlsafe_pattern(body: str) -> str:
    """Require boundaries outside the full URL-safe alphabet, including a final hyphen."""
    return rf"(?<![\w-])(?:{body})(?![\w-])"


PATTERNS = {
    "github-token": r"\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{60,255})\b",
    "gitlab-token": urlsafe_pattern(r"glpat-[A-Za-z0-9_-]{20,100}"),
    "aws-access-key": r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "google-api-key": urlsafe_pattern(r"AIza[A-Za-z0-9_-]{35}"),
    "telegram-token": urlsafe_pattern(r"[0-9]{6,12}:[A-Za-z0-9_-]{35}"),
    "discord-token": r"\b(?:M[ATN][A-Za-z0-9_-]{20,30}\.[A-Za-z0-9_-]{6}\.[A-Za-z0-9_-]{25,110}|mfa\.[A-Za-z0-9_-]{80,100})\b",
    "openai-key": urlsafe_pattern(r"sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,200}"),
    "anthropic-key": urlsafe_pattern(r"sk-ant-[A-Za-z0-9_-]{20,200}"),
    "stripe-secret": r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,200}\b",
    "private-key": r"-----BEGIN (?:(?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY|PGP PRIVATE KEY BLOCK)-----",
    "database-credentials": r"""\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp)://[^\s:/@"']*:[^\s/?#"']+@[^\s/?#@"']+""",
    # Shape from the Gitleaks Bedrock rule: cmd/generate/config/rules/aws.go (v8.30.1).
    "aws-bedrock-key": r"(?<![\w+/])ABSK[A-Za-z0-9+/]{109,269}={0,2}(?![\w+/=])",
    "basic-auth": r"""\b[A-Za-z][A-Za-z0-9+.-]{0,31}://[^\s:/?#@"']{1,256}:[^\s/?#@"']{1,1024}@[^\s/?#@"']{1,512}(?![^\s/?#@"'])""",
    "jwt": urlsafe_pattern(r"eyJ[A-Za-z0-9_-]{5,1000}\.[A-Za-z0-9_-]{5,4000}\.[A-Za-z0-9_-]{10,1000}"),
}


def provider_patterns():
    """Use distinctive provider prefixes and bounded token segments to limit accidental matches."""
    return {
        # https://docs.slack.dev/authentication/tokens/
        "slack-token": r"(?<![\w-])xox[abprs]-(?:[0-9]{6,20}-){1,3}[A-Za-z0-9]{12,100}(?![\w-])",
        # https://www.twilio.com/docs/sendgrid/ui/account-and-settings/api-keys
        "sendgrid-token": r"(?<![\w-])SG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}(?![\w-])",
        # https://github.blog/security/announcing-npms-new-access-token-format/
        "npm-token": r"\bnpm_[A-Za-z0-9]{36}\b",
        # Length and alphabet follow the corresponding Gitleaks v8.30.1 rule fixtures.
        # https://github.com/gitleaks/gitleaks/tree/v8.30.1/cmd/generate/config/rules
        "huggingface-token": urlsafe_pattern(r"hf_[A-Za-z]{34}"),
        "shopify-token": urlsafe_pattern(r"(?:shpat|shpca|shpss|shppa)_[a-fA-F0-9]{32}"),
        "digitalocean-token": urlsafe_pattern(r"do[por]_v1_[a-f0-9]{64}"),
        "databricks-token": urlsafe_pattern(r"dapi[a-f0-9]{32}(?:-[0-9])?"),
        # https://pypi.org/help/#apitoken
        "pypi-token": r"(?<![\w-])pypi-AgEI[A-Za-z0-9_-]{40,5000}(?![\w-])",
    }


PATTERNS.update(provider_patterns())
PATTERNS.update({rule: urlsafe_pattern(shape) for rule, (_, shape) in PREFIXED.items()})
COMPILED = {name: re.compile(pattern) for name, pattern in PATTERNS.items()}
# These literals are required by the patterns. Skip regex scans when none occurs in the source.
REQUIRED_MARKERS = {
    "github-token": ("gh", "github_pat_"),
    "gitlab-token": ("glpat-",),
    "aws-access-key": ("AKIA", "ASIA"),
    "google-api-key": ("AIza",),
    "telegram-token": (":",),
    "discord-token": ("MA", "MT", "MN", "mfa."),
    "openai-key": ("sk-",),
    "anthropic-key": ("sk-ant-",),
    "stripe-secret": ("sk_", "rk_"),
    "private-key": ("-----BEGIN ",),
    "database-credentials": ("://",),
    "basic-auth": ("://",),
    "aws-bedrock-key": ("ABSK",),
    "jwt": ("eyJ",),
    "slack-token": ("xox",),
    "sendgrid-token": ("SG.",),
    "npm-token": ("npm_",),
    "pypi-token": ("pypi-AgEI",),
    "huggingface-token": ("hf_",),
    "shopify-token": ("shpat_", "shpca_", "shpss_", "shppa_"),
    "digitalocean-token": ("dop_v1_", "doo_v1_", "dor_v1_"),
    "databricks-token": ("dapi",),
}
REQUIRED_MARKERS.update({rule: (prefix,) for rule, (prefix, _) in PREFIXED.items()})
CONTEXT_MARKERS = ("accountkey=", ".core.windows.net")
PROVIDER_MARKER = re.compile(
    "|".join(
        re.escape(marker)
        for marker in dict.fromkeys(
            marker for markers in REQUIRED_MARKERS.values() for marker in markers if marker != ":"
        )
    )
)
NUMERIC_COLON = re.compile(r"[0-9]:")
FIELD_TERMS = r"password|passwd|pwd|secret|api_?key|token|smtp_?pass|private_?key"
FIELD = rf"(?:[a-z0-9_]*(?:{FIELD_TERMS})[a-z0-9_]*)"
FIELD_MARKER = re.compile(FIELD_TERMS, re.IGNORECASE)
# A quoted literal ends at its own unescaped delimiter.
ASSIGNMENT = re.compile(
    rf"""(?ix)["']?\b({FIELD})["']?\s*(?::\s*[\w.]+\s*=|[:=])\s*(["'])((?:\\[^\r\n]|(?!\2)[^\\\r\n]){{4,512}})\2"""
)
BARE_ASSIGNMENT = re.compile(
    rf"""(?ix)^\s*(?:export\s+)?({FIELD})\s*[:=]\s*([^\s"'#$}}{{][^\s"'#]{{3,511}})\s*(?:\#.*)?$"""
)
CONFIG_ASSIGNMENT = re.compile(
    rf"""(?ix)^\s*({FIELD})\s*[:=]\s*([^\s"'\#;][$\w !@%^&*()+=.,:/?~_\-]{{3,511}}?)\s*(?:\s[\#;].*)?$"""
)
DOCKER_ASSIGNMENT = re.compile(
    rf"""(?ix)^\s*(?:ENV|ARG)\s+({FIELD})(?:=|\s+)(?:"([^"]+)"|'([^']+)'|([^\s#]+))"""
)
COMPOSE_ASSIGNMENT = re.compile(rf"""(?ix)^\s*-\s*({FIELD})=([^\s"'#$}}{{][^\s"'#]{{3,511}})\s*(?:\#.*)?$""")
PLACEHOLDER = re.compile(r"(?i)(?:your[_ -][\w -]+|replace[_ -][\w -]+|<[^>]+>|\$\{.*\}|\{\{.*\}\})")
NON_SECRET_FIELD = re.compile(
    r"(?i)(?:_(?:label|help|text|message|description|prompt|url|name|id|hash|hasher|type|path|checksum|commit|etag|digest|sha[0-9]*|md5)|passwordhasher)$"
)
UUID = re.compile(r"(?i)[\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12}")
HEX = re.compile(r"(?i)[\da-f]+")


def entropy(value: str) -> float:
    return -sum((n / len(value)) * math.log2(n / len(value)) for n in Counter(value).values()) if value else 0


DUMMY_VALUES = frozenset(
    "example placeholder changeme dummy fake sample test password secret qwerty "
    "12345678 password123 qwerty123 admin123 letmein replace_me".split()
)


def is_placeholder(value: str) -> bool:
    """Match known whole dummy values and literal template references."""
    return value.lower() in DUMMY_VALUES or bool(PLACEHOLDER.fullmatch(value))


BASE62 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def legacy_checksum(rule: str, token: str) -> bool:
    """Recognize the documented six-character CRC32 suffix on legacy token shapes."""
    if (
        rule not in {"github-token", "npm-token"}
        or len(token) != 40
        or (rule == "github-token" and not token.startswith(("ghp_", "gho_", "ghu_", "ghs_", "ghr_")))
    ):
        return False
    number = 0
    for digit in token[-6:]:
        if digit not in BASE62:
            return False
        number = number * 62 + BASE62.index(digit)
    return number == crc32(token[4:-6].encode("ascii"))


ROTATION = {
    "aws-access-key": "Review the IAM access key and replace it if active. Disable the old key after migration.",
    "aws-secret-key": "Rotate the paired IAM access key in AWS and review its recent usage.",
    "aws-bedrock-key": "Revoke the Bedrock API key in AWS and update its consumers.",
    "linear-token": "Revoke the affected Linear API key and create a replacement with limited scope.",
    "github-token": "Revoke the token in GitHub settings and rotate it in dependent CI jobs.",
    "shopify-token": "Rotate or revoke the credential in the Shopify app settings.",
    "azure-storage-key": "Rotate the affected Azure Storage account key and update connections.",
    "azure-storage-sas": "Revoke or expire the Azure SAS and issue a scoped replacement.",
    "basic-auth": "Change the affected account password and remove credentials from URL strings.",
    "private-key": "Replace the private key and revoke or remove its previous public trust entry.",
}


def basic_auth_candidate(value: str) -> bool:
    """Require a host and reject documented user/password example pairs."""
    try:
        url = urlsplit(value)
        user = unquote(url.username or "").casefold()
        password = unquote(url.password or "").casefold()
        return bool(url.hostname) and not (
            user in {"user", "username", "your-user", "your_username"}
            and (is_placeholder(password) or password in {"pass", "your_password"})
        )
    except ValueError:
        return False


def valid_jwt(value: str) -> bool:
    try:
        header = value.split(".")[0]
        obj = json.loads(base64.urlsafe_b64decode(header + "=" * (-len(header) % 4)))
        return isinstance(obj, dict) and isinstance(obj.get("alg"), str)
    except (ValueError, UnicodeError):
        return False


PASSWORD_FIELD = re.compile(r"(?i)password|passwd|pwd|smtp_?pass")
STOP_WORDS = frozenset("a an and are choose enter for is of or please the to your with".split())


def plausible_passphrase(field: str, value: str) -> bool:
    """Keep multiword passwords while filtering sentences that look like instructions."""
    words = re.split(r"[ _-]+", value.lower())
    return (
        len(value) >= 12
        and len(words) >= 3
        and (PASSWORD_FIELD.search(field) is not None or "secret" in field.lower())
        and STOP_WORDS.isdisjoint(words)
    )


def plausible_slash_base64(value: str) -> bool:
    """Distinguish a leading Base64 slash from a path using the full alphabet and shape."""
    return (
        len(value) >= 24
        and len(value) % 4 == 0
        and re.fullmatch(r"[A-Za-z0-9+/]+={0,2}", value) is not None
        and value.count("/") <= 2
        and re.search(r"[A-Z]", value) is not None
        and re.search(r"[0-9]", value) is not None
        and entropy(value) >= 4
    )


def plausible_literal(field: str, value: str, minimum_password_length: int = 8) -> bool:
    """Require credential context and entropy for hex, since length alone cannot distinguish keys from hashes."""
    if NON_SECRET_FIELD.search(field):
        return False
    if UUID.fullmatch(value):
        return re.search(r"(?i)(?:^|_)(?:api_?key|token)$", field) is not None
    if value.startswith("/"):
        return plausible_slash_base64(value)
    if value.startswith(("http://", "https://", "os.environ", "process.env")):
        return False
    if re.fullmatch(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+", value):
        return False
    if re.fullmatch(r"[A-Za-z]+(?:[ _-][A-Za-z]+)+", value):
        return plausible_passphrase(field, value)
    password_field = PASSWORD_FIELD.search(field) is not None
    if not password_field and HEX.fullmatch(value):
        return len(value) >= 12 and entropy(value) >= 2.5
    if len(value) < (minimum_password_length if password_field else 8):
        return False
    if password_field:
        classes = sum(
            any(check(char) for char in value)
            for check in (
                str.islower,
                str.isupper,
                str.isdigit,
                lambda char: not char.isalnum() and not char.isspace(),
            )
        )
        if classes >= 2:
            return True
    return entropy(value) >= 3


def kubernetes_fields(source):
    """Use YAML node locations to distinguish plaintext Secret fields from encoded data."""
    plain = {}
    encoded = set()
    if not source.path.lower().endswith((".yaml", ".yml")) or "Secret" not in source.text:
        return plain, encoded

    import yaml

    def mapping(node):
        if not isinstance(node, yaml.MappingNode):
            return {}
        return {key.value: value for key, value in node.value if isinstance(key, yaml.ScalarNode)}

    try:
        for document in yaml.compose_all(source.text, Loader=yaml.SafeLoader):
            fields = mapping(document)
            kind = fields.get("kind")
            if not isinstance(kind, yaml.ScalarNode) or kind.value != "Secret":
                continue
            for field, value in mapping(fields.get("stringData")).items():
                if (
                    isinstance(value, yaml.ScalarNode)
                    and value.tag == "tag:yaml.org,2002:str"
                    and value.start_mark.line == value.end_mark.line
                ):
                    line = value.start_mark.line + 1
                    column = value.start_mark.column + 1 + bool(value.style)
                    plain.setdefault(line, []).append((field, value.value, column))
            for value in mapping(fields.get("data")).values():
                encoded.update(range(value.start_mark.line + 1, value.end_mark.line + 2))
    except (yaml.YAMLError, RecursionError):
        pass
    return plain, encoded


def literal_candidates(filename, line):
    """Recognize assignments in source code and literal-bearing configuration syntax."""
    for match in ASSIGNMENT.finditer(line):
        yield match[1], match[3], match.start(3) + 1
    if filename.startswith("dockerfile"):
        match = DOCKER_ASSIGNMENT.match(line)
        if match:
            group = match.lastindex
            yield match[1], match[group], match.start(group) + 1
    if filename.endswith((".yaml", ".yml")):
        for match in COMPOSE_ASSIGNMENT.finditer(line):
            yield match[1], match[2], match.start(2) + 1
    if filename.endswith((".ini", ".properties", ".conf", ".cfg", ".toml")):
        pattern = CONFIG_ASSIGNMENT
    elif filename.startswith(".env") or filename.endswith(
        (".env", ".yaml", ".yml", ".cfg", ".conf", ".sh", ".bash", ".zsh")
    ):
        pattern = BARE_ASSIGNMENT
    else:
        return
    for match in pattern.finditer(line):
        yield match[1], match[2], match.start(2) + 1


SPLIT_LITERAL = re.compile(
    r"""["']([A-Za-z0-9_+/=.-]{2,128})["'](?:[ \t]{0,32}\+[ \t]{0,32}(?:\n[ \t]{0,32})?|\n[ \t]{1,32})["']([A-Za-z0-9_+/=.-]{8,256})["']"""
)
ENCODED_SHAPE = re.compile(r"[A-Za-z0-9+/_-]+={0,2}")


def recovered_provider(value):
    """Recognize an entire bounded token, without recursively searching decoded text."""
    for rule, pattern in COMPILED.items():
        if rule in {
            "github-token",
            "gitlab-token",
            "google-api-key",
            "slack-token",
            "npm-token",
            "huggingface-token",
            "shopify-token",
            "digitalocean-token",
            "databricks-token",
        }:
            if pattern.fullmatch(value):
                return rule
    return None


def decode_provider(raw):
    """Decode a single credential literal with a strict output alphabet and size limit."""
    if not 24 <= len(raw) <= 384 or ENCODED_SHAPE.fullmatch(raw) is None:
        return None
    try:
        if HEX.fullmatch(raw) and len(raw) % 2 == 0:
            data = bytes.fromhex(raw)
        else:
            data = base64.b64decode(raw + "=" * (-len(raw) % 4), altchars=b"-_", validate=True)
        value = data.decode("ascii")
    except (ValueError, UnicodeError):
        return None
    rule = recovered_provider(value)
    return (value, rule) if rule else None


class SecretDetector:
    def __init__(self, show_hint=False, minimum_password_length=8):
        self.show_hint = show_hint
        self.minimum_password_length = minimum_password_length

    def scan(self, source: Source) -> list[Finding]:
        findings = []
        telegram_candidate = NUMERIC_COLON.search(source.text) is not None
        has_providers = telegram_candidate or PROVIDER_MARKER.search(source.text) is not None
        has_generic_fields = FIELD_MARKER.search(source.text) is not None
        kubernetes_plain, kubernetes_encoded = kubernetes_fields(source)
        has_context = has_generic_fields or any(marker in source.text.lower() for marker in CONTEXT_MARKERS)
        if not has_providers and not has_context and not kubernetes_plain:
            return findings
        example_context = any(
            x in source.path.lower().split("/") for x in ("tests", "test", "fixtures", "docs", "examples")
        )
        filename = PurePosixPath(source.path).name.lower()
        patterns = (
            [
                (rule, pattern)
                for rule, pattern in COMPILED.items()
                if (
                    telegram_candidate
                    if rule == "telegram-token"
                    else any(marker in source.text for marker in REQUIRED_MARKERS[rule])
                )
            ]
            if has_providers
            else []
        )
        lines = source.text.split("\n")
        for number, line in enumerate(lines, 1):
            if number in kubernetes_encoded and number not in kubernetes_plain:
                continue
            occupied = []
            if has_context and ("=" in line or ":" in line):
                for rule, value, start in context_candidates(line, lines[max(0, number - 4) : number + 2]):
                    findings.append(
                        self._finding(
                            source,
                            number,
                            start + 1,
                            value,
                            rule,
                            Severity.HIGH,
                            0.88,
                            "Credential shape and provider context match.",
                        )
                    )
                    occupied.append((start, start + len(value)))
            for rule, pattern in patterns:
                for match in pattern.finditer(line):
                    value = match.group()
                    if any(start <= match.start() < end for start, end in occupied):
                        continue
                    if rule == "openai-key" and (
                        value.startswith("sk-ant-")
                        or re.fullmatch(r"[a-z]+(?:-[a-z]+)+", value)
                        or entropy(value) < 3.5
                    ):
                        continue
                    if rule in {"basic-auth", "database-credentials"}:
                        if any(start <= match.start() < end for start, end in occupied):
                            continue
                        if not basic_auth_candidate(value):
                            occupied.append(match.span())
                            continue
                    if rule == "jwt" and not valid_jwt(value):
                        continue
                    placeholder = (
                        is_placeholder(value)
                        or len(set(value)) < 4
                        or (rule == "aws-access-key" and value.endswith("EXAMPLE"))
                    ) and rule != "private-key"
                    severity = Severity.LOW if placeholder or "_test_" in value else Severity.HIGH
                    if rule == "private-key":
                        severity = Severity.CRITICAL
                    confidence = 0.35 if placeholder else (0.75 if example_context else 0.95)
                    checksum_ok = not placeholder and legacy_checksum(rule, value)
                    if checksum_ok:
                        confidence = 0.99
                    if rule == "private-key" and has_pem_body(value, lines, number):
                        confidence = 0.99
                    findings.append(
                        self._finding(
                            source,
                            number,
                            match.start() + 1,
                            value,
                            rule,
                            severity,
                            confidence,
                            "Known credential format; authenticity was not checked online."
                            + (" CRC32 suffix matches." if checksum_ok else "")
                            + (
                                " Example or placeholder characteristics lower confidence."
                                if placeholder or example_context
                                else ""
                            ),
                        )
                    )
                    occupied.append(match.span())
            if has_providers and ("+" in line or number < len(lines)) and ('"' in line or "'" in line):
                next_line = lines[number] if number < len(lines) else ""
                # Inspect each join only where its first literal originally appeared.
                for match in SPLIT_LITERAL.finditer(line + "\n" + next_line):
                    if match.start() >= len(line):
                        break
                    value = match[1] + match[2]
                    rule = recovered_provider(value)
                    if rule and not any(start <= match.start(1) < end for start, end in occupied):
                        findings.append(
                            self._finding(
                                source,
                                number,
                                match.start(1) + 1,
                                value,
                                rule,
                                Severity.HIGH,
                                0.85,
                                "Known format recovered from adjacent string literals.",
                            )
                        )
                        occupied.append(match.span())
            generic = []
            if has_generic_fields:
                generic.extend(
                    (field, value, col, False) for field, value, col in literal_candidates(filename, line)
                )
            generic.extend(
                (field, value, col, True) for field, value, col in kubernetes_plain.get(number, ())
            )
            columns = set()
            for field, raw, column, plaintext in generic:
                if column in columns or any(start <= column - 1 < end for start, end in occupied):
                    continue
                value = raw.strip()
                if value.lower() in ("none", "null", "true", "false"):
                    continue
                if is_placeholder(value) or value.startswith(("http://localhost", "${", "{{", "$")):
                    continue
                decoded = None if NON_SECRET_FIELD.search(field) else decode_provider(value)
                if decoded is not None:
                    _, rule = decoded
                    findings.append(
                        self._finding(
                            source,
                            number,
                            column,
                            value,
                            rule,
                            Severity.HIGH,
                            0.85,
                            "Known format recovered from one level of encoding.",
                        )
                    )
                    columns.add(column)
                    continue
                if not plausible_literal(field, value, self.minimum_password_length) and not (
                    plaintext and plausible_literal("password", value, self.minimum_password_length)
                ):
                    continue
                columns.add(column)
                findings.append(
                    self._finding(
                        source,
                        number,
                        column,
                        value,
                        "hardcoded-credential",
                        Severity.HIGH,
                        0.65 if example_context else 0.85,
                        "A credential-named field contains a literal value; entropy and field context were considered.",
                    )
                )
        return findings

    def _finding(self, source, number, column, value, rule, severity, confidence, explanation):
        evidence = "[REDACTED]"
        if self.show_hint and len(value) > 4:
            ends = re.sub(r"[^a-zA-Z0-9]", "?", value[:2] + value[-2:])
            evidence = f"{ends[:2]}…{ends[2:]} ({len(value)} chars)"
        return Finding(
            rule=f"secret/{rule}",
            category="secret",
            title=rule.replace("-", " ").title(),
            path=source.path,
            line=number,
            column=column,
            severity=severity,
            confidence=confidence,
            explanation=explanation,
            recommendation=ROTATION.get(rule, "Revoke or rotate the affected credential if it is active."),
            evidence=evidence,
            commit=source.commit,
        )
