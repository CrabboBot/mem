import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


def _date(days_ago):
    return (datetime.now(ZoneInfo("UTC")) - timedelta(days=days_ago)).strftime("%Y-%m-%d")


def _seed(run_cli, days_ago_list):
    for d in days_ago_list:
        f = run_cli.__self__ if hasattr(run_cli, "__self__") else None
        # write directly into the daily dir for exact date control
        import pathlib
        daily = pathlib.Path(_resolve_memdir()) / "daily"
        daily.mkdir(parents=True, exist_ok=True)
        (daily / f"{_date(d)}.md").write_text(
            f"# {_date(d)}\n- 09:00:00 - note on day {d} [tag:coding] [project:sift]\n", encoding="utf-8"
        )


def _resolve_memdir():
    import os
    return os.environ.get("_TEST_MEMDIR") or "/tmp/nonexistent"


class TestSummary:
    def test_summary_groups_by_day(self, run_cli, tmp_path, capsys, monkeypatch):
        monkeypatch.setenv("_TEST_MEMDIR", str(tmp_path / "mem"))
        _seed(run_cli, [0, 1])
        assert run_cli("summary", "--since", _date(2)) == 0
        out = capsys.readouterr().out
        assert _date(0) in out and _date(1) in out
        assert "note on day 1" in out

    def test_summary_last_days(self, run_cli, tmp_path, capsys, monkeypatch):
        monkeypatch.setenv("_TEST_MEMDIR", str(tmp_path / "mem"))
        _seed(run_cli, [0, 5])
        assert run_cli("summary", "--last", "3") == 0
        out = capsys.readouterr().out
        assert _date(0) in out
        assert _date(5) not in out

    def test_missing_range_errors(self, run_cli, tmp_path, capsys):
        code = run_cli("summary")
        assert code != 0

    def test_breakdown_counts_tags(self, run_cli, tmp_path, capsys, monkeypatch):
        monkeypatch.setenv("_TEST_MEMDIR", str(tmp_path / "mem"))
        _seed(run_cli, [0, 0])
        assert run_cli("summary", "--last", "1") == 0
        out = capsys.readouterr().out
        assert "coding" in out and "2" in out

    def test_json_output(self, run_cli, tmp_path, capsys, monkeypatch):
        monkeypatch.setenv("_TEST_MEMDIR", str(tmp_path / "mem"))
        _seed(run_cli, [0])
        assert run_cli("summary", "--last", "1", "--json") == 0
        data = json.loads(capsys.readouterr().out)
        assert data["days"]
        assert data["days"][0]["date"] == _date(0)
        assert "breakdown" in data
