"""Search across daily notes and MEMORY.md."""
from __future__ import annotations

import json
from pathlib import Path

from .config import Config


def iter_memory_files(cfg: Config):
    if cfg.daily_dir.is_dir():
        yield from sorted(cfg.daily_dir.rglob("*.md"))
    if cfg.memory_file.is_file():
        yield cfg.memory_file


def search(cfg: Config, query: str, limit: int | None = None, context: int = 0):
    q = query.lower()
    results = []
    for path in iter_memory_files(cfg):
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        for lineno, line in enumerate(lines, 1):
            if q in line.lower():
                start = max(0, lineno - 1 - context)
                end = min(len(lines), lineno + context)
                results.append({
                    "path": path,
                    "line": lineno,
                    "text": line,
                    "before": lines[start:lineno - 1],
                    "after": lines[lineno:end],
                })
                if limit is not None and len(results) >= limit:
                    return results
    return results


def _rel(path: Path, base_dir: Path):
    try:
        return path.relative_to(base_dir)
    except ValueError:
        return path


def render(results, base_dir: Path) -> list:
    out = []
    for r in results:
        for line in r["before"]:
            out.append(f"  {line}")
        out.append(f"{_rel(r['path'], base_dir)}:{r['line']}: {r['text']}")
        for line in r["after"]:
            out.append(f"  {line}")
    return out


def render_json(results, base_dir: Path, include_context: bool = False) -> str:
    items = []
    for r in results:
        item = {"file": str(_rel(r["path"], base_dir)), "line": r["line"], "text": r["text"]}
        if include_context:
            item["context"] = r["before"] + r["after"]
        items.append(item)
    return json.dumps({"results": items}, indent=2)
