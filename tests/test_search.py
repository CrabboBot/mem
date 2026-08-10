from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


def _date(days_ago):
    return (datetime.now(ZoneInfo("UTC")) - timedelta(days=days_ago)).strftime("%Y-%m-%d")


def _seed(run_cli):
    run_cli("add", "deployed sift v2", "--project", "sift")
    run_cli("add", "remember to check the pipeline", "--tag", "coding")
    run_cli("add", "deployed agentflow release", "--project", "agentflow")


class TestSearch:
    def test_match_found(self, run_cli, tmp_path, capsys):
        _seed(run_cli)
        assert run_cli("search", "deployed") == 0
        out = capsys.readouterr().out
        assert "daily" in out
        assert "deployed" in out
        assert ":" in out  # file:line format

    def test_searches_memory_md_too(self, run_cli, tmp_path, capsys):
        run_cli("init")
        (tmp_path / "mem" / "MEMORY.md").write_text("# MEMORY.md\n\ncanonical fact here\n", encoding="utf-8")
        assert run_cli("search", "canonical") == 0
        assert "canonical fact here" in capsys.readouterr().out

    def test_no_match(self, run_cli, tmp_path, capsys):
        _seed(run_cli)
        assert run_cli("search", "nonexistenttermxyz") == 0
        assert "no matches" in capsys.readouterr().out.lower()

    def test_missing_memory_dir_is_no_match(self, run_cli, tmp_path, capsys):
        assert run_cli("search", "anything") == 0
        assert "no matches" in capsys.readouterr().out.lower()

    def test_limit_caps_results(self, run_cli, tmp_path, capsys):
        _seed(run_cli)
        assert run_cli("search", "deployed", "--limit", "1") == 0
        out = capsys.readouterr().out
        assert out.strip().count("deployed") == 1
