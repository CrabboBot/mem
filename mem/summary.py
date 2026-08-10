"""Summarize notes over a day range, with tag/project breakdown."""
from __future__ import annotations

import re
from datetime import date, timedelta

from .config import Config
from .notes import now

TAG_RE = re.compile(r"\[tag:([^\]]+)\]")
PROJECT_RE = re.compile(r"\[project:([^\]]+)\]")
DAY_RE = re.compile(r"(\d{4}-\d{2}-\d{2})\.md$")


def day_from_filename(path) -> date | None:
    m = DAY_RE.match(path.name)
    if not m:
        return None
    try:
        return date.fromisoformat(m.group(1))
    except ValueError:
        return None


def day_range(cfg: Config, last: int | None, since: str | None):
    today = now(cfg).date()
    if last is not None and since is None:
        if last < 1:
            raise ValueError("--last must be >= 1")
        return today - timedelta(days=last - 1), today
    if since is not None:
        try:
            start = date.fromisoformat(since)
        except ValueError:
            raise ValueError(f"invalid --since date: {since!r} (expected YYYY-MM-DD)")
        return start, today
    raise ValueError("one of --last or --since is required")


def collect(cfg: Config, last: int | None = None, since: str | None = None):
    start, end = day_range(cfg, last, since)
    days = {}
    breakdown = {"tags": {}, "projects": {}}
    if cfg.daily_dir.is_dir():
        for path in sorted(cfg.daily_dir.rglob("*.md")):
            d = day_from_filename(path)
            if d is None or not (start <= d <= end):
                continue
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except OSError:
                continue
            notes = []
            for line in lines:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                notes.append(line)
                for tag in TAG_RE.findall(line):
                    breakdown["tags"][tag] = breakdown["tags"].get(tag, 0) + 1
                for proj in PROJECT_RE.findall(line):
                    breakdown["projects"][proj] = breakdown["projects"].get(proj, 0) + 1
            if notes:
                days[d.isoformat()] = notes
    return days, breakdown


def render_text(days, breakdown) -> str:
    out = []
    for d, notes in days.items():
        out.append(f"## {d}")
        for n in notes:
            out.append(n if n.startswith("- ") else f"- {n}")
    if breakdown["tags"] or breakdown["projects"]:
        out.append("## Breakdown")
        for tag, count in sorted(breakdown["tags"].items()):
            out.append(f"tag {tag}: {count}")
        for proj, count in sorted(breakdown["projects"].items()):
            out.append(f"project {proj}: {count}")
    return "\n".join(out)
