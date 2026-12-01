import ast
import re

from sentinel.models import Finding, Severity, Source


class PlaceholderDetector:
    def __init__(self, pedantic=False):
        self.pedantic = pedantic

    def scan(self, source: Source) -> list[Finding]:
        found = []

        def add(line, rule, title, severity, explanation, confidence=0.8):
            found.append(
                Finding(
                    rule=f"placeholder/{rule}",
                    category="placeholder",
                    title=title,
                    path=source.path,
                    line=line,
                    severity=severity,
                    confidence=confidence,
                    explanation=explanation,
                    recommendation="Review intent and implement or document the expected behavior.",
                    commit=source.commit,
                )
            )

        for number, line in enumerate(source.text.split("\n"), 1):
            if re.search(r"(?:#|//|/\*|<!--)\s*(?:TODO|FIXME|XXX|HACK)\b", line):
                add(
                    number,
                    "marker",
                    "Maintenance marker",
                    Severity.INFO,
                    "An explicit maintenance marker was found; it is not itself a vulnerability.",
                )
        if not source.path.endswith(".py"):
            return found
        try:
            tree = ast.parse(source.text)
        except (SyntaxError, ValueError, RecursionError):
            return found
        protocol_methods = {
            child
            for node in ast.walk(tree)
            if isinstance(node, ast.ClassDef)
            and any(
                isinstance(base, ast.Name)
                and base.id == "Protocol"
                or isinstance(base, ast.Attribute)
                and base.attr == "Protocol"
                for base in node.bases
            )
            for child in node.body
        }
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                body = [
                    n
                    for n in node.body
                    if not (
                        isinstance(n, ast.Expr)
                        and isinstance(n.value, ast.Constant)
                        and isinstance(n.value.value, str)
                    )
                ]
                abstract = any(
                    isinstance(d, ast.Name)
                    and d.id in ("abstractmethod", "overload")
                    or isinstance(d, ast.Attribute)
                    and d.attr in ("abstractmethod", "overload")
                    for d in node.decorator_list
                )
                if abstract or node in protocol_methods or node.name.startswith("__"):
                    continue
                if not body or all(
                    isinstance(n, ast.Pass)
                    or isinstance(n, ast.Expr)
                    and isinstance(n.value, ast.Constant)
                    and n.value.value is Ellipsis
                    for n in body
                ):
                    add(
                        node.lineno,
                        "empty-function",
                        "Function has no implementation",
                        Severity.LOW,
                        "The function contains only a docstring, pass or ellipsis; abstract methods are excluded.",
                    )
                elif (
                    self.pedantic
                    and len(body) == 1
                    and isinstance(body[0], ast.Return)
                    and isinstance(body[0].value, ast.Constant)
                ):
                    add(
                        node.lineno,
                        "constant-return",
                        "Constant return requires review",
                        Severity.INFO,
                        "This function returns one constant. This can be intentional and is not proof of a stub.",
                        0.4,
                    )
            elif isinstance(node, ast.ExceptHandler) and all(isinstance(n, ast.Pass) for n in node.body):
                if isinstance(node.type, ast.Name) and node.type.id in ("ImportError", "ModuleNotFoundError"):
                    continue
                add(
                    node.lineno,
                    "swallowed-exception",
                    "Exception is silently ignored",
                    Severity.LOW,
                    "The exception handler contains only pass, potentially concealing a failure.",
                )
            elif isinstance(node, ast.Raise) and node.exc is not None:
                name = node.exc.func if isinstance(node.exc, ast.Call) else node.exc
                if isinstance(name, ast.Name) and name.id == "NotImplementedError":
                    add(
                        node.lineno,
                        "not-implemented",
                        "Explicitly unimplemented behavior",
                        Severity.LOW,
                        "Execution of this path raises NotImplementedError; verify the contract.",
                    )
        return found
