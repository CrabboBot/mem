import io
import sys
from datetime import datetime
from zoneinfo import ZoneInfo


def _today():
    return datetime.now(ZoneInfo("UTC")).strftime("%Y-%m-%d")


class TestAdd:
    def test_add_creates_today_file(self, run_cli, tmp_path):
        assert run_cli("add", "deployed sift v2") == 0
        f = tmp_path / "mem" / "daily" / f"{_today()}.md"
        lines = f.read_text(encoding="utf-8").splitlines()
        assert lines[0] == f"# {_today()}"
        assert "deployed sift v2" in lines[1]
        assert lines[1].startswith("- ")

    def test_add_appends_in_order(self, run_cli, tmp_path):
        run_cli("add", "first note")
        run_cli("add", "second note")
        lines = (tmp_path / "mem" / "daily" / f"{_today()}.md").read_text().splitlines()
        assert "first note" in lines[1]
        assert "second note" in lines[2]

    def test_add_tags_and_project(self, run_cli, tmp_path):
        run_cli("add", "fixed bug", "--tag", "coding", "--project", "sift")
        line = (tmp_path / "mem" / "daily" / f"{_today()}.md").read_text().splitlines()[1]
        assert "[tag:coding]" in line
        assert "[project:sift]" in line

    def test_add_reads_stdin(self, run_cli, tmp_path, monkeypatch):
        monkeypatch.setattr(sys, "stdin", io.StringIO("remember this"))
        assert run_cli("add") == 0
        content = (tmp_path / "mem" / "daily" / f"{_today()}.md").read_text()
        assert "remember this" in content


class TestToday:
    def test_today_prints_existing(self, run_cli, tmp_path, capsys):
        run_cli("add", "hello world")
        assert run_cli("today") == 0
        out = capsys.readouterr().out
        assert f"# {_today()}" in out
        assert "hello world" in out

    def test_today_creates_when_missing(self, run_cli, tmp_path, capsys):
        assert run_cli("today") == 0
        f = tmp_path / "mem" / "daily" / f"{_today()}.md"
        assert f.is_file()
        assert f.read_text().strip() == f"# {_today()}"


class TestAddBackfill:
    def test_backfill_creates_past_file(self, run_cli, tmp_path):
        assert run_cli("add", "merged tala PR", "--date", "2026-08-09") == 0
        f = tmp_path / "mem" / "daily" / "2026-08-09.md"
        lines = f.read_text(encoding="utf-8").splitlines()
        assert lines[0] == "# 2026-08-09"
        assert "merged tala PR" in lines[1]
        assert not (tmp_path / "mem" / "daily" / f"{_today()}.md").exists()

    def test_backfill_appends_to_existing(self, run_cli, tmp_path):
        run_cli("add", "first", "--date", "2026-08-09")
        run_cli("add", "second", "--date", "2026-08-09")
        content = (tmp_path / "mem" / "daily" / "2026-08-09.md").read_text()
        assert "first" in content and "second" in content

    def test_invalid_date_rejected(self, run_cli, tmp_path, capsys):
        code = run_cli("add", "note", "--date", "2026-13-99")
        assert code != 0
        assert "error" in capsys.readouterr().err.lower()
        assert not (tmp_path / "mem" / "daily" / "2026-13-99.md").exists()
