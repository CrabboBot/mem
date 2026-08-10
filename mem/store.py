"""Layout creation and status reporting."""
from __future__ import annotations

import json

from .config import DEFAULT_KEYWORDS, Config

MEMORY_HEADING = "# MEMORY.md"


def _rel(path, base):
    try:
        return str(path.relative_to(base))
    except ValueError:
        return str(path)


def init(cfg: Config) -> None:
    cfg.memory_dir.mkdir(parents=True, exist_ok=True)
    cfg.daily_dir.mkdir(parents=True, exist_ok=True)
    if not cfg.memory_file.exists():
        cfg.memory_file.write_text(MEMORY_HEADING + "\n", encoding="utf-8")
    if not cfg.config_file.exists():
        defaults = {
            "memory_dir": str(cfg.memory_dir),
            "daily_dir": _rel(cfg.daily_dir, cfg.memory_dir),
            "memory_file": _rel(cfg.memory_file, cfg.memory_dir),
            "distill_keywords": DEFAULT_KEYWORDS,
            "timezone": cfg.timezone,
        }
        cfg.config_file.write_text(json.dumps(defaults, indent=2) + "\n", encoding="utf-8")


def status_lines(cfg: Config) -> list:
    items = [
        ("memory_dir", cfg.memory_dir),
        ("daily_dir", cfg.daily_dir),
        ("memory_file", cfg.memory_file),
        ("config", cfg.config_file),
    ]
    return [f"{label}: {path.resolve()} ({'present' if path.exists() else 'missing'})" for label, path in items]
