import html
import json
import unicodedata
from urllib.parse import quote

from sentinel.models import Report


def safe_text(value: str) -> str:
    return "".join(char for char in value if unicodedata.category(char) not in ("Cc", "Cf"))


def render(report: Report, format: str) -> str:
    if format == "json":
        return report.model_dump_json(indent=2)
    if format == "sarif":
        rules = {f.rule: f for f in report.findings}
        return json.dumps(
            {
                "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
                "version": "2.1.0",
                "runs": [
                    {
                        "tool": {
                            "driver": {
                                "name": "Sentinel",
                                "version": report.version,
                                "rules": [
                                    {
                                        "id": rule,
                                        "shortDescription": {"text": f.title},
                                        "help": {"text": f.recommendation},
                                    }
                                    for rule, f in rules.items()
                                ],
                            }
                        },
                        "results": [
                            {
                                "ruleId": f.rule,
                                "level": "error"
                                if f.severity in ("HIGH", "CRITICAL")
                                else "note"
                                if f.severity in ("LOW", "INFO")
                                else "warning",
                                "message": {"text": f.explanation},
                                "locations": [
                                    {
                                        "physicalLocation": {
                                            "artifactLocation": {"uri": quote(f.path, safe="/")},
                                            **(
                                                {}
                                                if f.sample_offset
                                                else {
                                                    "region": {"startLine": f.line, "startColumn": f.column}
                                                }
                                            ),
                                        }
                                    }
                                ],
                                "properties": {
                                    "severity": f.severity,
                                    "confidence": f.confidence,
                                    "commit": f.commit,
                                    "sampleOffset": f.sample_offset,
                                    "sampleLine": f.line if f.sample_offset else None,
                                },
                            }
                            for f in report.findings
                        ],
                        "invocations": [
                            {
                                "executionSuccessful": not report.incomplete,
                                "toolExecutionNotifications": [
                                    {"level": "warning", "message": {"text": w}} for w in report.warnings
                                ],
                            }
                        ],
                        "properties": {
                            "coverage": report.coverage,
                            "score": report.score,
                            "scoreExplanation": report.score_explanation,
                        },
                    }
                ],
            },
            indent=2,
        )
    if format != "html":
        raise ValueError("Supported formats: json, html, sarif")

    def esc(value):
        return html.escape(safe_text(str(value)), quote=True)

    def location(finding):
        loc = f"{finding.path}:{finding.line}:{finding.column}"
        if finding.sample_offset:
            loc += f" (sample-relative line, byte offset {finding.sample_offset})"
        return esc(loc)

    rows = "".join(
        f'<tr class="{f.severity.lower()}"><td>{esc(f.severity)}</td><td>{esc(f.category)}</td>'
        f"<td><strong>{esc(f.title)}</strong><p>{esc(f.explanation)}</p><p>{esc(f.recommendation)}</p></td>"
        f"<td>{location(f)}<p>{esc(f.commit or 'working tree')}</p></td><td>{f.confidence:.0%}</td></tr>"
        for f in report.findings
    )
    warnings = "".join(f"<li>{esc(w)}</li>" for w in report.warnings)
    coverage = "".join(f"<li>{esc(k)}: {esc(v)}</li>" for k, v in report.coverage.items())
    bars = ""
    for level, color in zip(
        ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"),
        ("#fb7185", "#ffa96e", "#f9da78", "#65d9cd", "#80baff"),
        strict=True,
    ):
        n = sum(f.severity == level for f in report.findings)
        width = 100 * n / max(1, len(report.findings))
        bars += f'<div class="bar"><b>{level}</b><div><i style="width:{width:.2f}%;background:{color}"></i></div><strong>{n}</strong></div>'
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'">
<title>Sentinel security report</title><style>
:root{{color-scheme:dark}}body{{font:16px system-ui;background:#111820;color:#dee5ed;max-width:1400px;margin:3rem auto;padding:0 2rem}}
h1{{letter-spacing:.08em}}.meta,p,li{{color:#aab9c9;line-height:1.6}}.score{{font-size:3rem;color:#74d6b0}}
table{{width:100%;border-collapse:collapse;font-size:14px}}th,td{{text-align:left;padding:1rem;border-bottom:1px solid #32404e;vertical-align:top;overflow-wrap:anywhere}}
th{{color:#9fb2c8}}.critical td:first-child,.high td:first-child{{color:#ff8a8a}}.medium td:first-child{{color:#f3ce77}}td p{{margin:.5rem 0}}code{{overflow-wrap:anywhere}}
.bar{{display:grid;grid-template-columns:6em 1fr 4em;gap:1em;align-items:center;margin:.75em 0;font:14px monospace;max-width:820px}}.bar div{{background:#293846;border-radius:8px}}.bar i{{display:block;height:10px;border-radius:8px}}
@media print{{body,p,li,th,.meta,.score{{background:white;color:black}}body{{margin:0;padding:0}}tr{{break-inside:avoid}}.bar{{print-color-adjust:exact}}}}
</style></head><body><h1>SENTINEL</h1><p class="meta">Static security review · {esc(report.created)} · v{esc(report.version)}</p>
<h2>{esc(report.target)}</h2><div class="score">{report.score}/100</div><p>{esc(report.score_explanation)}</p>
<p>{report.files_scanned} current files · {report.history_files_scanned} historical files · {len(report.findings)} findings · {report.seconds}s</p>
{bars}<h2>Coverage</h2><ul>{coverage}</ul><h2>Warnings</h2><ul>{warnings or "<li>None</li>"}</ul>
<h2>Findings</h2><table><thead><tr><th>Risk</th><th>Category</th><th>Review</th><th>Location</th><th>Confidence</th></tr></thead>
<tbody>{rows or '<tr><td colspan="5">No findings within the reported scan scope.</td></tr>'}</tbody></table></body></html>"""
