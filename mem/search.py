"""Search across daily notes and MEMORY.md."""
from __future__ import annotations

from pathlib import Path

from .config import Config


def iter_memory_files(cfg: Config):
    if cfg.daily_dir.is_dir():
        yield from sorted(cfg.daily_dir.rglob("*.md"))
    if cfg.memory_file.is_file():
        yield cfg.memory_file


def search(cfg: Config, query: str, limit: int | None = None):
    q = query.lower()
    results = []
    for path in iter_memory_files(cfg):
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        for lineno, line in enumerate(lines, 1):
            if q in line.lower():
                results.append((path, lineno, line))
                if limit is not None and len(results) >= limit:
                    return results
    return results


def render(results, base_dir: Path) -> list:
    out = []
    for path, lineno, line in results:
        try:
            rel = path.relative_to(base_dir)
        except ValueError:
            rel = path
        out.append(f"{rel}:{lineno}: {line}")
    return out
