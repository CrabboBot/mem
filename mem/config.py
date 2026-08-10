"""Path and config resolution for the mem tool."""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path

DEFAULT_KEYWORDS = [
    "remember",
    "lesson",
    "decision",
    "merged",
    "released",
    "launched",
    "important",
]
DEFAULT_MEMORY_DIR = "~/.local/share/mem"
CONFIG_FILENAME = "config.json"


@dataclass
class Config:
    memory_dir: Path
    daily_dir: Path
    memory_file: Path
    distill_keywords: list = field(default_factory=lambda: list(DEFAULT_KEYWORDS))
    timezone: str = "UTC"
    config_file: Path | None = None


def _read_config(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def resolve(flag: str | None = None, env: dict | None = None) -> Config:
    """Resolve the memory layout: flag > MEM_DIR env > config file > default."""
    env = os.environ if env is None else env
    if flag:
        mem_dir = Path(flag).expanduser()
    elif env.get("MEM_DIR"):
        mem_dir = Path(env["MEM_DIR"]).expanduser()
    else:
        mem_dir = Path(DEFAULT_MEMORY_DIR).expanduser()

    cfg = _read_config(mem_dir / CONFIG_FILENAME)
    if cfg.get("memory_dir") and not flag and not env.get("MEM_DIR"):
        mem_dir = Path(str(cfg["memory_dir"])).expanduser()
        cfg = _read_config(mem_dir / CONFIG_FILENAME)

    daily_dir = Path(str(cfg.get("daily_dir", "daily"))).expanduser()
    if not daily_dir.is_absolute():
        daily_dir = mem_dir / daily_dir

    memory_file = Path(str(cfg.get("memory_file", "MEMORY.md"))).expanduser()
    if not memory_file.is_absolute():
        memory_file = mem_dir / memory_file

    return Config(
        memory_dir=mem_dir,
        daily_dir=daily_dir,
        memory_file=memory_file,
        distill_keywords=list(cfg.get("distill_keywords") or DEFAULT_KEYWORDS),
        timezone=str(cfg.get("timezone", "UTC")),
        config_file=mem_dir / CONFIG_FILENAME,
    )
