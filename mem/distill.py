"""Propose MEMORY.md additions from recent daily notes."""
from __future__ import annotations

import re

from .config import Config
from .notes import now
from .summary import day_from_filename, day_range

TIMESTAMP_RE = re.compile(r"^- \d{4}-\d{2}-\d{2}T[^ ]+ - ")
LIST_MARKER_RE = re.compile(r"^[-*+]\s+")


def _keyword_re(keywords):
    return re.compile(r"\b(" + "|".join(re.escape(k) for k in keywords) + r")\b", re.IGNORECASE)


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().casefold()


def candidates(cfg: Config, last: int | None = None, since: str | None = None):
    start, end = day_range(cfg, last, since)
    kw_re = _keyword_re(cfg.distill_keywords)
    try:
        mem_content = cfg.memory_file.read_text(encoding="utf-8") if cfg.memory_file.exists() else ""
    except OSError:
        mem_content = ""
    mem_norm = _normalize(mem_content)

    found = []
    seen = set()
    if cfg.daily_dir.is_dir():
        for path in sorted(cfg.daily_dir.rglob("*.md")):
            d = day_from_filename(path)
            if d is None or not (start <= d <= end):
                continue
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except OSError:
                continue
            for line in lines:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if not kw_re.search(line):
                    continue
                body = TIMESTAMP_RE.sub("", line).strip()
                body = LIST_MARKER_RE.sub("", body).strip()
                norm = _normalize(body)
                if norm in mem_norm or norm in seen:
                    continue
                seen.add(norm)
                found.append((path, body))
    return found


def apply(cfg: Config, found) -> bool:
    if not found:
        return False
    section = f"## {now(cfg).strftime('%Y-%m-%d')}"
    content = cfg.memory_file.read_text(encoding="utf-8") if cfg.memory_file.exists() else ""
    additions = [f"- {body}" for _, body in found]

    lines = content.splitlines()
    idx = next((i for i, l in enumerate(lines) if l.strip() == section), None)
    if idx is None:
        if content and not content.endswith("\n"):
            content += "\n"
        content += f"\n{section}\n" + "\n".join(additions) + "\n"
    else:
        insert_at = idx + 1
        while insert_at < len(lines) and not lines[insert_at].startswith("##"):
            insert_at += 1
        lines[insert_at:insert_at] = additions
        content = "\n".join(lines) + "\n"
    cfg.memory_file.write_text(content, encoding="utf-8")
    return True
