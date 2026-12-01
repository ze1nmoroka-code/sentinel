"""Additional offline provider format checks."""

import base64
import re

# Shape references and limitations are recorded in SECURITY.md.
PREFIXED = {
    "heroku-token": ("HRKU-AA", r"HRKU-AA[A-Za-z0-9_-]{58}"),
    "square-token": ("sq0atp-", r"sq0atp-[A-Za-z0-9_-]{22,60}"),
    "sentry-token": ("sntryu_", r"sntryu_[a-f0-9]{64}"),
    "mailchimp-token": ("-us", r"[a-f0-9]{32}-us[0-9]{1,2}"),
    "linear-token": ("lin_api_", r"lin_api_[A-Za-z0-9]{40}"),
    "notion-token": ("ntn_", r"ntn_[0-9]{11}[A-Za-z0-9]{35}"),
    "dockerhub-token": ("dckr_pat_", r"dckr_pat_[A-Za-z0-9_-]{28}"),
    "atlassian-token": ("ATATT3", r"ATATT3[A-Za-z0-9_=-]{186}"),
    "gcp-oauth-token": ("ya29.", r"ya29\.[A-Za-z0-9_-]{40,256}"),
}

CONTEXT_LITERAL = re.compile(
    r"""(?i)\b(?P<field>[a-z][a-z0-9_]{1,64})["']?\s*[:=]\s*["']?(?P<value>[A-Za-z0-9_+/=-]{16,128})(?![\w+/=-])"""
)
CONTEXT_RULES = {
    "TWILIO_AUTH_TOKEN": ("twilio-secret", r"[a-fA-F0-9]{32}"),
    "TWILIO_API_KEY": ("twilio-secret", r"SK[a-fA-F0-9]{32}"),
    "TWILIO_API_SECRET": ("twilio-secret", r"[a-fA-F0-9]{32}"),
    "HEROKU_API_KEY": ("heroku-token", r"[a-fA-F0-9]{8}(?:-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12}"),
    "CLOUDFLARE_API_TOKEN": ("cloudflare-token", r"[A-Za-z0-9_-]{40}"),
    "CLOUDFLARE_API_KEY": ("cloudflare-token", r"[a-fA-F0-9]{37}"),
    "DD_API_KEY": ("datadog-token", r"[a-fA-F0-9]{32}"),
    "DATADOG_API_KEY": ("datadog-token", r"[a-fA-F0-9]{32}"),
    "DATADOG_APP_KEY": ("datadog-token", r"[a-fA-F0-9]{40}"),
    "MAILGUN_API_KEY": ("mailgun-token", r"key-[a-fA-F0-9]{32}"),
    "AWS_SECRET_ACCESS_KEY": ("aws-secret-key", r"[A-Za-z0-9/+=]{40}"),
}
AWS_ID = re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")
AZURE_KEY = re.compile(r"(?i)\bAccountKey=([A-Za-z0-9+/]{86}==)(?![\w+/=])")
AZURE_SAS = re.compile(r"(?i)\.core\.windows\.net/[^\s\"'<>]{1,1800}")
SAS_SIGNATURE = re.compile(r"(?:\?|&)sig=([A-Za-z0-9%+/_=-]{24,150})(?=&|$)")
PEM_BODY = re.compile(r"[A-Za-z0-9+/=]{16,80}")


def context_candidates(line, near):
    """Require provider field names or storage endpoint context for ambiguous credentials."""
    for match in CONTEXT_LITERAL.finditer(line):
        entry = CONTEXT_RULES.get(match["field"].upper())
        if entry is None or not re.fullmatch(entry[1], match["value"]):
            continue
        rule = entry[0]
        if rule == "aws-secret-key" and not any(AWS_ID.search(item) for item in near):
            continue
        yield rule, match["value"], match.start("value")
    for match in AZURE_KEY.finditer(line):
        if len(base64.b64decode(match[1], validate=True)) == 64:
            yield "azure-storage-key", match[1], match.start(1)
    for match in AZURE_SAS.finditer(line):
        url = match.group()
        sig = SAS_SIGNATURE.search(url)
        if sig and re.search(r"(?:\?|&)sv=\d{4}-\d{2}-\d{2}(?=&|$)", url):
            yield "azure-storage-sas", sig[1], match.start() + sig.start(1)


def has_pem_body(header, lines, index):
    """Require a matching footer and a bounded decodable body for stronger structural evidence."""
    footer = header.replace("BEGIN ", "END ", 1)
    body = []
    for line in lines[index : index + 128]:
        value = line.strip()
        if value == footer and body:
            try:
                return len(base64.b64decode("".join(body), validate=True)) >= 32
            except ValueError:
                return False
        if PEM_BODY.fullmatch(value) is None:
            return False
        body.append(value)
    return False
