import json
import re
import tomllib
from dataclasses import dataclass
from pathlib import PurePosixPath

from packaging.requirements import InvalidRequirement, Requirement

from sentinel.models import Finding, Severity, Source
from sentinel.network import request_json


@dataclass(frozen=True)
class Dependency:
    ecosystem: str
    name: str
    version: str
    path: str


def safe_dependency(ecosystem: str, name: str, version: str, path: str) -> Dependency | None:
    patterns = {
        "PyPI": r"[A-Za-z0-9][A-Za-z0-9_.-]{0,150}",
        "npm": r"(?:@[a-z0-9_.-]+/)?[a-z0-9][a-z0-9_.-]{0,150}",
        "crates.io": r"[A-Za-z0-9][A-Za-z0-9_-]{0,150}",
        "Go": r"[A-Za-z0-9][A-Za-z0-9_.~/-]{0,200}",
        "Packagist": r"[a-z0-9_.-]+/[a-z0-9_.-]+",
        "RubyGems": r"[A-Za-z0-9][A-Za-z0-9_.-]{0,150}",
    }
    if not re.fullmatch(patterns[ecosystem], name) or not re.fullmatch(
        r"v?\d[0-9A-Za-z.+_-]{0,100}", version
    ):
        return None
    if ecosystem in ("npm", "crates.io", "Packagist") and not re.fullmatch(
        r"v?\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.+_-]+)?", version
    ):
        return None
    return Dependency(ecosystem, name, version, path)


def parse_dependencies(source: Source) -> tuple[list[Dependency], list[str]]:
    name = PurePosixPath(source.path).name.lower()
    deps = []
    warnings = []

    def add(ecosystem, package, version):
        dep = safe_dependency(ecosystem, str(package), str(version), source.path)
        if dep:
            deps.append(dep)
        else:
            warnings.append("Dependency with nonexact version or unsafe metadata was not sent to OSV")

    def python_requirement(text):
        try:
            requirement = Requirement(text)
            specs = list(requirement.specifier)
            if (
                not requirement.url
                and len(specs) == 1
                and specs[0].operator == "=="
                and "*" not in specs[0].version
            ):
                add("PyPI", requirement.name, specs[0].version)
            else:
                warnings.append("Python dependency range or direct URL not resolved for OSV")
        except InvalidRequirement:
            warnings.append("A Python requirement could not be parsed")

    try:
        if name == "requirements.txt":
            for line in source.text.splitlines():
                line = line.split(" #", 1)[0].strip()
                if not line or line.startswith("#"):
                    continue
                if line.startswith("-"):
                    warnings.append("Requirements directive was not followed")
                else:
                    python_requirement(line.split(" --hash", 1)[0])
        elif name == "pyproject.toml":
            obj = tomllib.loads(source.text)
            for req in obj.get("project", {}).get("dependencies", []):
                python_requirement(req)
            for group in obj.get("project", {}).get("optional-dependencies", {}).values():
                for req in group:
                    python_requirement(req)
            poetry = obj.get("tool", {}).get("poetry", {}).get("dependencies", {})
            for package, version in poetry.items():
                if package != "python":
                    add("PyPI", package, version)
        elif name == "poetry.lock":
            for package in tomllib.loads(source.text).get("package", []):
                add("PyPI", package["name"], package["version"])
        elif name == "package.json":
            obj = json.loads(source.text)
            for section in ("dependencies", "devDependencies", "optionalDependencies"):
                for package, version in obj.get(section, {}).items():
                    add("npm", package, version)
        elif name == "package-lock.json":
            obj = json.loads(source.text)
            if "packages" in obj:
                for path, package in obj["packages"].items():
                    if "node_modules/" in path and "version" in package:
                        add(
                            "npm", package.get("name", path.rsplit("node_modules/", 1)[1]), package["version"]
                        )
            else:

                def npm_walk(packages):
                    for package, value in packages.items():
                        if "version" in value:
                            add("npm", package, value["version"])
                        npm_walk(value.get("dependencies", {}))

                npm_walk(obj.get("dependencies", {}))
        elif name in ("cargo.toml", "cargo.lock"):
            obj = tomllib.loads(source.text)
            if name == "cargo.lock":
                for package in obj.get("package", []):
                    if str(package.get("source", "")).startswith("registry+"):
                        add("crates.io", package["name"], package["version"])
            else:
                for section in ("dependencies", "dev-dependencies", "build-dependencies"):
                    for package, version in obj.get(section, {}).items():
                        raw = version.get("version", "") if isinstance(version, dict) else version
                        if str(raw).startswith("="):
                            add("crates.io", package, str(raw)[1:].strip())
                        else:
                            warnings.append("Cargo dependency range requires a lockfile for exact OSV checks")
        elif name == "go.mod":
            for package, version in re.findall(
                r"(?m)^\s*(?:require\s+)?([\w./~-]+)\s+(v\d[\w.+-]*)", source.text
            ):
                add("Go", package, version)
            if re.search(r"(?m)^\s*replace\s", source.text):
                warnings.append("Go replacement directives require manual review; OSV names may differ")
        elif name == "composer.json":
            obj = json.loads(source.text)
            for section in ("require", "require-dev"):
                for package, version in obj.get(section, {}).items():
                    if "/" in package:
                        add("Packagist", package, str(version).removeprefix("="))
        elif name == "composer.lock":
            obj = json.loads(source.text)
            for package in obj.get("packages", []) + obj.get("packages-dev", []):
                add("Packagist", package["name"], package["version"].removeprefix("v"))
        elif name == "gemfile":
            for package, version in re.findall(
                r"""gem\s+['"]([^'"]+)['"]\s*,\s*['"]([^'"]+)['"]""", source.text
            ):
                add("RubyGems", package, version.removeprefix("= "))
        elif name == "gemfile.lock":
            for package, version in re.findall(r"(?m)^    ([\w.-]+) \((\d[\w.+-]*)\)$", source.text):
                add("RubyGems", package, version)
    except (ValueError, TypeError, KeyError, AttributeError, RecursionError):
        warnings.append("Dependency manifest could not be fully parsed")
    return deps, warnings


def audit_dependencies(dependencies: list[Dependency]) -> tuple[list[Finding], list[str]]:
    findings = []
    warnings = []
    unique = list(dict.fromkeys(dependencies))
    if len(unique) > 1000:
        warnings.append("OSV dependency query limit reached; only the first 1000 records were checked")
        unique = unique[:1000]
    for start in range(0, len(unique), 100):
        batch = unique[start : start + 100]
        try:
            response = request_json(
                "https://api.osv.dev/v1/querybatch",
                {
                    "queries": [
                        {"package": {"ecosystem": d.ecosystem, "name": d.name}, "version": d.version}
                        for d in batch
                    ]
                },
            )
            results = response["results"]
            if len(results) != len(batch):
                raise ValueError("Incomplete response")
            for dep, result in zip(batch, results):
                if result.get("next_page_token"):
                    warnings.append("OSV response was paginated; additional advisories were not retrieved")
                for vuln in result.get("vulns", []):
                    advisory = vuln.get("id", "")
                    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}", advisory):
                        continue
                    findings.append(
                        Finding(
                            rule="dependency/osv",
                            category="dependency",
                            title=f"{dep.name} {dep.version}: {advisory}",
                            path=dep.path,
                            line=1,
                            severity=Severity.MEDIUM,
                            confidence=0.95,
                            explanation=f"OSV reports this package version as affected ({advisory}). Advisory severity was not returned by the batch API; MEDIUM is a review priority, not CVSS.",
                            recommendation="Review the advisory at https://osv.dev/vulnerability/"
                            + advisory
                            + " and upgrade to a fixed version.",
                        )
                    )
        except (ValueError, KeyError, TypeError, AttributeError):
            warnings.append(
                "OSV checks unavailable or incomplete; no clean dependency conclusion can be made"
            )
            break
    return findings, warnings
