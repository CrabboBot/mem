"""Capture: appending notes to today's daily file."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from .config import Config


def now(cfg: Config) -> datetime:
    return datetime.now(ZoneInfo(cfg.timezone))


def today_iso(cfg: Config) -> str:
    return now(cfg).strftime("%Y-%m-%d")


def today_file(cfg: Config) -> Path:
    return cfg.daily_dir / f"{today_iso(cfg)}.md"


def _ensure_daily_file(cfg: Config, path: Path, day: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(f"# {day}\n", encoding="utf-8")


def add(cfg: Config, text: str, tags=(), project: str | None = None, date=None) -> str:
    text = (text or "").strip()
    if not text:
        raise ValueError("note text is empty")
    day = (date or now(cfg).date()).isoformat()
    path = cfg.daily_dir / f"{day}.md"
    _ensure_daily_file(cfg, path, day)
    ts = now(cfg).isoformat(timespec="seconds")
    line = f"- {ts} - {text}"
    for tag in tags or []:
        line += f" [tag:{tag}]"
    if project:
        line += f" [project:{project}]"
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


def today(cfg: Config) -> str:
    path = today_file(cfg)
    _ensure_daily_file(cfg, path, today_iso(cfg))
    return path.read_text(encoding="utf-8")
