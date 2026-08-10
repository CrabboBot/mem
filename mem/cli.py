"""Command-line entry point."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date

from . import __version__
from . import distill as distill_mod
from . import notes, search as search_mod, store, summary as summary_mod
from .config import resolve


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="mem",
        description="Manage plain-Markdown memory: daily notes, search, summaries, MEMORY.md distillation.",
    )
    p.add_argument("--memory-dir", "-d", help="memory directory (overrides MEM_DIR and config)")
    p.add_argument("--version", action="version", version=f"mem {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="create the memory directory layout")
    sub.add_parser("status", help="show resolved paths and whether they exist")

    pa = sub.add_parser("add", help="append a timestamped note to today's file")
    pa.add_argument("text", nargs="?", help="note text (or read from stdin)")
    pa.add_argument("--tag", action="append", default=[], help="tag (repeatable)")
    pa.add_argument("--project", help="project name")
    pa.add_argument("--date", help="target date YYYY-MM-DD (default: today)")

    sub.add_parser("today", help="print today's daily file")

    ps = sub.add_parser("search", help="search daily notes and MEMORY.md")
    ps.add_argument("query")
    ps.add_argument("--limit", type=int, help="maximum number of results")
    ps.add_argument("--context", type=int, help="lines of context per match")
    ps.add_argument("--json", action="store_true", help="machine-readable output")

    pm = sub.add_parser("summary", help="summarize notes over a day range")
    pm.add_argument("--last", type=int, help="number of days back, inclusive")
    pm.add_argument("--since", help="start date YYYY-MM-DD")
    pm.add_argument("--json", action="store_true", help="machine-readable output")

    pd = sub.add_parser("distill", help="propose MEMORY.md additions from recent notes")
    pd.add_argument("--last", type=int, help="number of days back, inclusive")
    pd.add_argument("--since", help="start date YYYY-MM-DD")
    pd.add_argument("--apply", action="store_true", help="append candidates to MEMORY.md")
    return p


def main(argv=None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:  # --help / usage errors
        return int(exc.code or 0)

    try:
        cfg = resolve(flag=args.memory_dir)

        if args.command == "init":
            store.init(cfg)
            return 0

        if args.command == "status":
            print("\n".join(store.status_lines(cfg)))
            return 0

        if args.command == "add":
            text = args.text
            if text is None:
                text = sys.stdin.read()
            target = None
            if args.date:
                try:
                    target = date.fromisoformat(args.date)
                except ValueError:
                    print(f"error: invalid --date {args.date!r} (expected YYYY-MM-DD)", file=sys.stderr)
                    return 2
            notes.add(cfg, text, tags=args.tag, project=args.project, date=target)
            return 0

        if args.command == "today":
            print(notes.today(cfg), end="")
            return 0

        if args.command == "search":
            ctx = args.context or 0
            results = search_mod.search(cfg, args.query, limit=args.limit, context=ctx)
            if not results:
                if args.json:
                    print(json.dumps({"results": []}, indent=2))
                else:
                    print("no matches found")
                return 0
            if args.json:
                print(search_mod.render_json(results, cfg.memory_dir, include_context=ctx > 0))
            else:
                print("\n".join(search_mod.render(results, cfg.memory_dir)))
            return 0

        if args.command == "summary":
            days, breakdown = summary_mod.collect(cfg, last=args.last, since=args.since)
            if args.json:
                payload = {
                    "days": [{"date": d, "notes": n} for d, n in days.items()],
                    "breakdown": breakdown,
                }
                print(json.dumps(payload, indent=2))
            else:
                text = summary_mod.render_text(days, breakdown)
                print(text if text else "no notes in range")
            return 0

        if args.command == "distill":
            found = distill_mod.candidates(cfg, last=args.last, since=args.since)
            if args.apply:
                if distill_mod.apply(cfg, found):
                    print(f"applied {len(found)} candidate(s) to {cfg.memory_file}")
                else:
                    print("No candidates to apply.")
            elif found:
                for path, body in found:
                    print(f"- {body}  ({path.name})")
            else:
                print("No candidates found.")
            return 0
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 2


def entry() -> None:
    sys.exit(main())
