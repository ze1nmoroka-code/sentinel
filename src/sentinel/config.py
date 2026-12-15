import json
import os
import re
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field


def state_dir() -> Path:
    return Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state")) / "sentinel"


def config_path() -> Path:
    return Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "sentinel/config.json"


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    max_file_bytes: int = Field(default=1_000_000, ge=1024, le=10_000_000)
    max_total_bytes: int = Field(default=100_000_000, ge=1024, le=1_000_000_000)
    max_download_bytes: int = Field(default=100_000_000, ge=1024, le=1_000_000_000)
    max_files: int = Field(default=20_000, ge=1, le=200_000)
    max_findings: int = Field(default=10_000, ge=1, le=100_000)
    max_tree_depth: int = Field(default=30, ge=1, le=100)
    timeout: int = Field(default=120, ge=5, le=1800)
    minimum_password_length: int = Field(default=8, ge=4, le=128)
    history_depth: int = Field(default=30, ge=1, le=1000)
    excluded: list[str] = Field(
        default_factory=lambda: [".git", "node_modules", ".venv", "venv", "__pycache__", "vendor"]
    )

    @classmethod
    def load(cls) -> "Settings":
        path = config_path()
        return cls.model_validate_json(path.read_text("utf-8")) if path.exists() else cls()


def private_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if path.is_symlink():
        raise ValueError("Refusing to write through a symbolic link")
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        os.chmod(path, 0o600)
        stream.write(content)


def save_report(report) -> None:
    private_write(state_dir() / "reports" / f"{report.id}.json", report.model_dump_json(indent=2))


def load_report(report_id: str):
    from sentinel.models import Report

    if not re.fullmatch(r"[a-f0-9]{32}", report_id):
        raise ValueError("Invalid report ID")
    path = state_dir() / "reports" / f"{report_id}.json"
    if path.is_symlink():
        raise ValueError("Invalid report file")
    report = Report.model_validate_json(path.read_text("utf-8"))
    if report.id != report_id:
        raise ValueError("Report ID mismatch")
    return report


def save_config(settings: Settings) -> None:
    private_write(config_path(), json.dumps(settings.model_dump(), indent=2))
