import json
import re
from pathlib import PurePosixPath

import yaml

from sentinel.models import Finding, Severity, Source


class ConfigurationDetector:
    def scan(self, source: Source) -> list[Finding]:
        path = source.path.lower()
        name = PurePosixPath(path).name
        found = []

        def add(rule, title, severity, explanation, line=1, confidence=0.85, column=1):
            found.append(
                Finding(
                    rule="config/" + rule,
                    category="configuration",
                    title=title,
                    path=source.path,
                    line=line,
                    column=column,
                    severity=severity,
                    confidence=confidence,
                    explanation=explanation,
                    recommendation="Apply least privilege, pin trusted sources and enable security controls.",
                    commit=source.commit,
                )
            )

        if name == ".env":
            add(
                "published-env",
                "Environment file in scan scope",
                Severity.LOW,
                "An environment file is present; verify whether it is tracked or published. Presence alone does not prove exposure.",
            )
        config_like = name.startswith(".env") or name.endswith(
            (".env", ".yaml", ".yml", ".ini", ".cfg", ".conf", ".properties", ".json", ".toml")
        )
        for number, raw in enumerate(source.text.split("\n"), 1):
            line = re.split(r"\s+#|^\s*#", raw, maxsplit=1)[0]
            if config_like and re.search(
                r"""(?i)^\s*["']?(?:debug["']?\s*[:=]\s*(?:true|1)\b|ssl_verify\s*[:=]\s*(?:false|0)|rejectUnauthorized\s*:\s*false)""",
                line,
            ):
                add(
                    "security-disabled",
                    "Security-sensitive setting",
                    Severity.MEDIUM,
                    "Debugging is enabled or certificate verification is disabled; production context requires review.",
                    number,
                )
            image = re.match(r"(?i)\s*FROM\s+(?:--platform=\S+\s+)?(\S+)", line)
            if name.startswith("dockerfile") and image:
                reference = image[1]
                tag = reference.rsplit("/", 1)[-1]
                if (
                    reference.lower() != "scratch"
                    and "@" not in reference
                    and (":" not in tag or tag.endswith(":latest"))
                ):
                    add(
                        "floating-image",
                        "Floating Docker image tag",
                        Severity.LOW,
                        "An omitted or latest tag is mutable.",
                        number,
                    )
            if ".github/workflows/" in path:
                if re.search(r"permissions:\s*write-all", line):
                    add(
                        "workflow-write-all",
                        "Workflow has broad write permissions",
                        Severity.HIGH,
                        "All available token permissions are granted write access.",
                        number,
                    )
                if re.search(
                    r"\$\{\{\s*github\.(?:head_ref\b|event\.(?:issue|pull_request|comment|head_commit))", line
                ) and ("run:" in line or line.startswith(" ")):
                    add(
                        "workflow-expression",
                        "Untrusted event expression",
                        Severity.MEDIUM,
                        "An event field is interpolated in workflow text; check whether it reaches a run script.",
                        number,
                        0.65,
                    )
                if re.search(r"uses:\s*[^./\s][^\s]*@", line) and not re.search(
                    r"@[a-fA-F0-9]{40}\s*(?:#.*)?$", line
                ):
                    add(
                        "unpinned-action",
                        "Action is not pinned to a full commit",
                        Severity.LOW,
                        "A mutable action reference can change without a workflow change.",
                        number,
                    )
            if name.endswith(".tf") and re.search(r"(?:0\.0\.0\.0/0|::/0)", line):
                add(
                    "terraform-public",
                    "Unrestricted network range",
                    Severity.MEDIUM,
                    "A globally routable CIDR is configured; review the associated ingress or egress rule.",
                    number,
                    0.7,
                )
            if name == "requirements.txt" and re.search(
                r"(?:--extra-index-url|--trusted-host|git\+http:|http://)", line
            ):
                add(
                    "python-source",
                    "Nondefault package source",
                    Severity.MEDIUM,
                    "An additional or insecure package source can introduce dependency confusion or transport risks.",
                    number,
                )
            if name == "gemfile" and re.search(r"(?:source\s+['\"]http:|git:\s*['\"])", line):
                add(
                    "ruby-source",
                    "Custom Ruby dependency source",
                    Severity.LOW,
                    "Dependencies use a custom source; review transport and revision pinning.",
                    number,
                )
        if name.startswith("dockerfile"):
            users = re.findall(r"(?im)^\s*USER\s+(\S+)", source.text)
            if not users or users[-1] in ("root", "0", "0:0"):
                add(
                    "docker-root",
                    "No explicit non-root final user",
                    Severity.MEDIUM,
                    "The final stage does not declare a non-root user; the base image may supply one.",
                    confidence=0.65,
                )
            if re.search(r"(?im)^\s*ADD\s+https?://", source.text):
                add(
                    "docker-remote-add",
                    "Remote Docker ADD",
                    Severity.MEDIUM,
                    "A remote resource is added during the image build; verify integrity and origin.",
                )
        if name == "package.json":
            try:
                data = json.loads(source.text)
                for hook in ("preinstall", "install", "postinstall", "prepare"):
                    command = data.get("scripts", {}).get(hook)
                    if command:
                        risky = bool(re.search(r"(?:\b(?:curl|wget|eval|base64)\b|https?://)", str(command)))
                        add(
                            "npm-install-hook",
                            "Package install hook",
                            Severity.HIGH if risky else Severity.LOW,
                            "An install lifecycle script can run on consumers' systems; inspect its intent and sources.",
                        )
                for section in ("dependencies", "devDependencies", "optionalDependencies"):
                    for value in data.get(section, {}).values():
                        if re.match(r"(?:https?:|git\+|github:|file:)", str(value)):
                            add(
                                "npm-source",
                                "Dependency uses a custom source",
                                Severity.LOW,
                                "A dependency bypasses normal registry version resolution.",
                            )
            except (ValueError, AttributeError):
                add(
                    "invalid-manifest",
                    "Invalid package manifest",
                    Severity.LOW,
                    "The JSON manifest could not be interpreted.",
                )
        if name.endswith((".yaml", ".yml")) and "{{" not in source.text:
            try:
                visited = set()
                for document in yaml.compose_all(source.text, Loader=yaml.SafeLoader):
                    pending = [document]
                    while pending:
                        node = pending.pop()
                        if node in visited:
                            continue
                        visited.add(node)
                        if node is not None and node.tag not in yaml.SafeLoader.yaml_constructors:
                            raise ValueError("Unsupported YAML tag")
                        if len(visited) > 10000:
                            raise ValueError("YAML structure limit")
                        if isinstance(node, yaml.SequenceNode):
                            pending.extend(reversed(node.value))
                        if not isinstance(node, yaml.MappingNode):
                            continue
                        pending.extend(value for _, value in reversed(node.value))
                        for key, value in node.value:
                            if not isinstance(key, yaml.ScalarNode) or not isinstance(value, yaml.ScalarNode):
                                continue
                            location = {"line": key.start_mark.line + 1, "column": key.start_mark.column + 1}
                            if (
                                key.value
                                in ("privileged", "hostNetwork", "hostPID", "allowPrivilegeEscalation")
                                and value.tag == "tag:yaml.org,2002:bool"
                                and value.value.lower() in ("true", "yes", "on")
                            ):
                                add(
                                    "privileged-container",
                                    "Container isolation weakened",
                                    Severity.HIGH,
                                    "A configuration enables a privileged or host-level capability.",
                                    **location,
                                )
                            if key.value == "runAsUser" and value.tag == "tag:yaml.org,2002:int":
                                if re.fullmatch(r"[-+]?0(?:[box])?[0_]*", value.value):
                                    add(
                                        "container-root",
                                        "Container explicitly runs as root",
                                        Severity.MEDIUM,
                                        "The workload sets runAsUser to zero.",
                                        **location,
                                    )
                            if key.value == "kind" and value.value == "Secret":
                                add(
                                    "kubernetes-secret",
                                    "Kubernetes Secret manifest",
                                    Severity.LOW,
                                    "Secret manifests may contain reversible base64 data.",
                                    **location,
                                )
            except (yaml.YAMLError, RecursionError, ValueError):
                add(
                    "invalid-yaml",
                    "YAML could not be safely parsed",
                    Severity.LOW,
                    "Configuration checks on this YAML document are incomplete.",
                )
        return found
