from datetime import UTC, datetime
from enum import StrEnum
from typing import Protocol
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator

from sentinel import __version__


class Severity(StrEnum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    INFO = "INFO"


class Finding(BaseModel):
    rule: str
    category: str
    title: str
    path: str
    line: int = Field(ge=1)
    column: int = Field(default=1, ge=1)
    sample_offset: int | None = Field(default=None, ge=0)
    severity: Severity
    confidence: float = Field(ge=0, le=1)
    explanation: str
    recommendation: str
    evidence: str | None = None
    commit: str | None = None
    first_commit: str | None = None
    last_commit: str | None = None


class Source(BaseModel):
    path: str
    text: str
    content_id: str | None = None
    sample_offset: int | None = None
    commit: str | None = None

    @field_validator("text")
    @classmethod
    def normalize_newlines(cls, value: str) -> str:
        return value.replace("\r\n", "\n").replace("\r", "\n")


class Detector(Protocol):
    def scan(self, source: Source) -> list[Finding]: ...


class Report(BaseModel):
    id: str = Field(default_factory=lambda: uuid4().hex)
    version: str = __version__
    created: str = Field(default_factory=lambda: datetime.now(UTC).isoformat())
    target: str
    revision: str | None = None
    files_scanned: int = 0
    history_files_scanned: int = 0
    seconds: float = 0
    findings: list[Finding] = Field(default_factory=list)
    skipped_files: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    coverage: dict[str, str] = Field(default_factory=dict)
    score: int = 100
    score_explanation: str = ""

    @property
    def requires_attention(self) -> bool:
        return any(f.severity in (Severity.CRITICAL, Severity.HIGH, Severity.MEDIUM) for f in self.findings)

    @property
    def incomplete(self) -> bool:
        return any(value.startswith("limited") for value in self.coverage.values())

    @property
    def exit_code(self) -> int:
        return 3 if self.incomplete else int(self.requires_attention)
