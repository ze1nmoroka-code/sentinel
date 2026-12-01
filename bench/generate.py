"""Write seeded corpora of synthetic credentials and hard negatives."""

import argparse
import base64
import json
import random
import string
from pathlib import Path

SEEDS = {"dev": tuple(range(1101, 1106)), "test": tuple(range(9101, 9106))}
ALNUM = string.ascii_letters + string.digits
URLSAFE = ALNUM + "_-"
HEX = string.hexdigits[:16]


def credentials(rng):
    """Return generators for fictional values with realistic shapes."""

    def chars(n, alphabet=ALNUM):
        return "".join(rng.choices(alphabet, k=n))

    def encoded(raw):
        return base64.urlsafe_b64encode(raw).decode().rstrip("=")

    return {
        "aws": lambda: rng.choice(("AKIA", "ASIA")) + chars(16, string.ascii_uppercase + string.digits),
        "github": lambda: rng.choice(("ghp_" + chars(36), "github_pat_" + chars(82, ALNUM + "_"))),
        "gitlab": lambda: "glpat-" + chars(20, URLSAFE),
        "google": lambda: "AIza" + chars(35, URLSAFE),
        "stripe": lambda: "sk_live_" + chars(24),
        "telegram": lambda: chars(10, string.digits) + ":A" + chars(34, URLSAFE),
        "slack": lambda: (
            rng.choice(("xoxb-", "xoxp-"))
            + chars(12, string.digits)
            + "-"
            + chars(12, string.digits)
            + "-"
            + chars(24)
        ),
        "sendgrid": lambda: "SG." + chars(22, URLSAFE) + "." + chars(43, URLSAFE),
        "npm": lambda: "npm_" + chars(36),
        "pypi": lambda: "pypi-AgEI" + chars(96, URLSAFE),
        "openai": lambda: "sk-proj-" + chars(86, URLSAFE),
        "anthropic": lambda: "sk-ant-api03-" + chars(80, URLSAFE),
        "jwt": lambda: ".".join(
            (encoded(b'{"alg":"HS256"}'), encoded(chars(24).encode()), encoded(rng.randbytes(32)))
        ),
        "private-key": lambda: (
            "-----BEGIN "
            + rng.choice(("RSA PRIVATE KEY", "OPENSSH PRIVATE KEY", "PGP PRIVATE KEY BLOCK"))
            + "-----"
        ),
        "database": lambda: (
            rng.choice(("redis://:", "postgres://worker:", "mysql://user:", "mongodb://app:"))
            + chars(10)
            + rng.choice(("", "@", "%40", "!$"))
            + "@db.invalid"
        ),
        "generic-hex": lambda: chars(rng.choice((32, 40, 64)), HEX),
        "generic-base64": lambda: base64.b64encode(rng.randbytes(24)).decode(),
        "random-password": lambda: chars(18) + "!8",
        "passphrase": lambda: "-".join(
            rng.sample(("spruce", "saddle", "planet", "dock", "winter", "anchor"), 3)
        ),
        "low-entropy": lambda: rng.choice(("moss2", "mint7", "red2", "fog8")) * 2,
    }


def positive(rng, style, field, value):
    """Place a value in a syntactically plausible single-line context."""
    key = field.upper()
    quoted = json.dumps(value)
    variants = {
        "plain": (".txt", value),
        "typed": (".py", f"{field}: str = {quoted}"),
        "json": (".json", json.dumps({field: value})),
        "yaml": (".yaml", f"{field}: {quoted}"),
        "env": (".env", f"{key}={quoted}"),
        "shell": (".sh", f"export {key}={quoted}"),
        "docker": (
            "Dockerfile",
            rng.choice((f"ENV {key}={quoted}", f"ARG {key}={quoted}", f"ENV {key} {quoted}")),
        ),
        "ini": (rng.choice((".ini", ".properties", ".cfg", ".conf")), f"{field} = {value}  # local"),
        "terraform": (".tf", f"{field} = {quoted}"),
        "kubernetes": (".yaml", f"  {field}: {quoted}"),
        "javascript": (rng.choice((".js", ".ts")), f"const {field} = {quoted};"),
        "comment": (".py", f"# example of a saved value: {value}"),
        "compose": (".yaml", f"      - {key}={value}"),
        "crlf": (".ini", f"{field} = {value}"),
        "utf16": (".env", f"{key}={quoted}"),
        "cp1251": (".env", f"{key}={quoted} # примітка"),
        "same-line": (".json", json.dumps({field: value})[:-1]),
    }
    return variants[style]


def generate(root: Path, seed: int, split="dev", positives=300, negatives=600):
    """Build a fresh corpus and keep its annotations outside the scanned tree."""
    root.mkdir(parents=True, exist_ok=False)
    data = root / "data"
    data.mkdir()
    rng = random.Random(seed)
    values = credentials(rng)
    categories = list(values)
    styles = (
        "plain",
        "typed",
        "json",
        "yaml",
        "env",
        "shell",
        "docker",
        "ini",
        "terraform",
        "kubernetes",
        "javascript",
        "comment",
        "compose",
        "crlf",
        "utf16",
        "cp1251",
        "same-line",
    )
    truth = []
    contexts = {}
    negative_locations = []

    def write(number, suffix, lines, category, encoding="utf-8", crlf=False):
        file = f"sample-{number:04d}/{suffix if suffix == 'Dockerfile' else 'record' + suffix}"
        path = data / file
        path.parent.mkdir()
        ending = "\r\n" if crlf else "\n"
        path.write_bytes((ending.join(lines) + ending).encode(encoding))
        contexts[file] = category
        return file

    def choose_style(kind):
        choices = styles
        if kind in categories[-5:]:
            choices = tuple(style for style in styles if style not in ("plain", "comment"))
        return rng.choice(choices)

    remaining = positives
    index = 0
    while remaining:
        kind = rng.choice(categories)
        style = choose_style(kind)
        field = (
            rng.choice(("api_key", "refresh_token", "client_secret"))
            if kind in categories[-5:-2]
            else "password"
        )
        value = values[kind]()
        suffix, line = positive(rng, style, field, value)
        planted = [(kind, value)]
        if style == "same-line":
            if remaining > 1:
                second_kind = rng.choice(categories)
                second = values[second_kind]()
                second_field = (
                    "backup_password" if second_kind in ("low-entropy", "passphrase") else "backup_secret"
                )
                line += ", " + json.dumps(second_field) + ": " + json.dumps(second)
                planted.append((second_kind, second))
            line += "}"
        if style == "kubernetes":
            prefix = ["apiVersion: v1", "kind: Secret", "stringData:"]
        elif style == "compose":
            prefix = ["services:", "  app:", "    environment:"]
        elif suffix == ".json":
            prefix = [""] * rng.randrange(4)
        else:
            marker = "//" if suffix in (".js", ".ts") else "#"
            prefix = [f"{marker} {rng.choice(('runtime', 'service', 'local'))} setting"] * rng.randrange(4)
        file = write(
            index,
            suffix,
            [*prefix, line],
            style,
            {"utf16": "utf-16", "cp1251": "cp1251"}.get(style, "utf-8"),
            style == "crlf",
        )
        position = 0
        for label, secret in planted:
            position = line.index(secret, position)
            truth.append({"file": file, "line": len(prefix) + 1, "column": position + 1, "type": label})
            position += len(secret)
        remaining -= len(planted)
        index += 1

    negative = {
        "uuid": (".yaml", 'secret_id: "550e8400-e29b-41d4-a716-446655440000"'),
        "git-sha": (".ini", "commit = " + "".join(rng.choices(HEX, k=40))),
        "checksum": (".conf", "checksum = " + "".join(rng.choices(HEX, k=64))),
        "md5": (".properties", "etag = " + "".join(rng.choices(HEX, k=32))),
        "css": (".css", ".sk-fading-circle-container-wrapper{display:block}"),
        "i18n": (".py", 'password_label = "Choose a password for your account"'),
        "import": (".py", 'PASSWORD_HASHER = "django.contrib.auth.hashers.PBKDF2PasswordHasher"'),
        "url": (".ini", "password_reset_url = https://login.invalid/reset"),
        "placeholder": (
            ".env",
            rng.choice(("TOKEN=changeme", "TOKEN=<your-key>", "TOKEN=${VAR}", "TOKEN=********")),
        ),
        "template": (".yaml", "token: {{ .Values.x }}"),
        "env-lookup": (".py", 'token = os.environ["SERVICE_TOKEN"]'),
        "js-env": (".js", "const token = process.env.API_TOKEN;"),
        "empty": (".env", "TOKEN="),
        "lockfile": (
            ".json",
            json.dumps({"integrity": "sha512-" + base64.b64encode(rng.randbytes(64)).decode()}),
        ),
        "minified": (".js", "(()=>{const token=get_token();return token})()"),
        "image": (
            ".css",
            "background:url(data:image/png;base64," + base64.b64encode(rng.randbytes(80)).decode() + ")",
        ),
        "docs": (".md", 'To get started, set token = "<your-key>".'),
        "input": (".py", 'password = input("Password: ")'),
        "shell-prompt": (".sh", "read -s password"),
        "uri-query": (".env", 'DATABASE_URL="postgres://database.invalid:5432?contact=ops@team.invalid"'),
        "embedded-css": (".css", ".icon-sk-active-pane-custom-theme{display:inline}"),
        "metadata-description": (".json", '{"token_description":"Request authentication from the service."}'),
        "reference": (".sh", 'export API_TOKEN="$SESSION_TOKEN"'),
        "function": (".py", "token = get_token()"),
    }
    for offset in range(negatives):
        category = rng.choice(list(negative))
        suffix, line = negative[category]
        file = write(index + offset, suffix, [line], category)
        negative_locations.append({"file": file, "line": 1, "category": category})
    payload = {
        "split": split,
        "seed": seed,
        "items": truth,
        "contexts": contexts,
        "negative_lines": negative_locations,
    }
    (root / "ground_truth.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--split", choices=SEEDS, required=True)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--positives", type=int, default=300)
    parser.add_argument("--negatives", type=int, default=600)
    args = parser.parse_args()
    if args.seed is not None and args.seed not in SEEDS[args.split]:
        parser.error("seed must belong to the selected split")
    if min(args.positives, args.negatives) < 0:
        parser.error("counts must be nonnegative")
    for seed in (args.seed,) if args.seed is not None else SEEDS[args.split]:
        generate(args.directory / str(seed), seed, args.split, args.positives, args.negatives)
