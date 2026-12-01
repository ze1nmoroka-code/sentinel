import ast
import re

from sentinel.models import Finding, Severity, Source

RULES = [
    (
        "download-execute",
        r"(?:curl|wget)\b[^\n]{0,1500}\|\s*(?:sudo\s+)?(?:ba)?sh\b",
        Severity.HIGH,
        "A remote response is piped to a shell without a visible verification step.",
    ),
    (
        "encoded-execution",
        r"(?:eval|exec)\s*\([^\n]{0,1000}(?:b64decode|fromBase64|atob|base64)",
        Severity.HIGH,
        "Decoded data is passed directly to a dynamic execution function.",
    ),
    (
        "tls-disabled",
        r"(?:verify\s*=\s*False|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0|curl\s+[^\n]{0,300}--insecure)",
        Severity.MEDIUM,
        "TLS certificate verification is disabled in a network operation.",
    ),
    (
        "credential-exfiltration",
        r"\b(?:requests\.post|fetch|curl)\b[^\n]{0,1000}(?:~/(?:\.ssh|\.aws)\b|\b(?:body|headers|data|json)\s*[:=][^\n]{0,300}\b(?:os\.environ|process\.env|credentials)\b)",
        Severity.HIGH,
        "A request references a sensitive path or passes credential data through a request option.",
    ),
    (
        "system-modification",
        r"(?:chmod\s+777\s+/(?:etc|usr)|(?:>|tee\s+)\s*/etc/(?:sudoers|passwd|shadow)|systemctl\s+(?:stop|disable)\s+(?:auditd|ufw|firewalld))",
        Severity.HIGH,
        "The command changes sensitive system permissions or disables a security service.",
    ),
    (
        "powershell-encoded",
        r"(?i)powershell(?:\.exe)?[^\n]{0,200}-(?:enc|encodedcommand)\s+[A-Za-z0-9+/=]{20,}",
        Severity.MEDIUM,
        "PowerShell is invoked with an encoded command; inspect the decoded content offline.",
    ),
]


class SuspiciousDetector:
    def scan(self, source: Source) -> list[Finding]:
        found = []
        for rule, regex, severity, explanation in RULES:
            for match in re.finditer(regex, source.text):
                found.append(
                    self._finding(
                        source, source.text.count("\n", 0, match.start()) + 1, rule, severity, explanation
                    )
                )
        if source.path.endswith(".py"):
            try:
                tree = ast.parse(source.text)
            except (SyntaxError, ValueError, RecursionError):
                return found
            for node in ast.walk(tree):
                if not isinstance(node, ast.Call):
                    continue
                if isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
                    if node.args and not isinstance(node.args[0], ast.Constant):
                        found.append(
                            self._finding(
                                source,
                                node.lineno,
                                "dynamic-execution",
                                Severity.MEDIUM,
                                "Dynamic execution receives a nonliteral expression; safety depends on its origin.",
                            )
                        )
                if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                    call = (node.func.value.id, node.func.attr)
                    if call == ("os", "system"):
                        found.append(
                            self._finding(
                                source,
                                node.lineno,
                                "shell-execution",
                                Severity.MEDIUM,
                                "os.system runs a shell command. Review the command's input sources.",
                            )
                        )
                    if call == ("pickle", "loads"):
                        found.append(
                            self._finding(
                                source,
                                node.lineno,
                                "pickle-load",
                                Severity.HIGH,
                                "Pickle deserialization requires trusted input.",
                            )
                        )
                if isinstance(node.func, ast.Attribute) and node.func.attr in (
                    "run",
                    "Popen",
                    "call",
                    "check_output",
                    "check_call",
                ):
                    if any(
                        k.arg == "shell" and isinstance(k.value, ast.Constant) and k.value.value is True
                        for k in node.keywords
                    ):
                        found.append(
                            self._finding(
                                source,
                                node.lineno,
                                "shell-execution",
                                Severity.MEDIUM,
                                "A process API uses shell=True; review interpolation and command input sources.",
                            )
                        )
        return found

    @staticmethod
    def _finding(source, line, rule, severity, explanation):
        return Finding(
            rule=f"suspicious/{rule}",
            category="suspicious",
            title=rule.replace("-", " ").title(),
            path=source.path,
            line=line,
            severity=severity,
            confidence=0.8,
            explanation=explanation,
            recommendation="Inspect data flow and intent; remove unnecessary execution or validate and constrain inputs.",
            commit=source.commit,
        )
