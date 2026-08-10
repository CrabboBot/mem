import json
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


class TestContextAndJson:
    def _seed_three(self, run_cli):
        run_cli("add", "first line")
        run_cli("add", "deployed sift v2", "--project", "sift")
        run_cli("add", "third line")

    def test_context_lines_around_match(self, run_cli, tmp_path, capsys):
        self._seed_three(run_cli)
        assert run_cli("search", "deployed", "--context", "1") == 0
        out = capsys.readouterr().out
        assert "first line" in out
        assert "third line" in out

    def test_json_shape(self, run_cli, tmp_path, capsys):
        self._seed_three(run_cli)
        assert run_cli("search", "deployed", "--json") == 0
        data = json.loads(capsys.readouterr().out)
        r = data["results"][0]
        assert r["file"].endswith(".md")
        assert isinstance(r["line"], int)
        assert "deployed" in r["text"]
        assert "context" not in r

    def test_json_with_context(self, run_cli, tmp_path, capsys):
        self._seed_three(run_cli)
        assert run_cli("search", "deployed", "--context", "1", "--json") == 0
        data = json.loads(capsys.readouterr().out)
        ctx = data["results"][0]["context"]
        assert any("first line" in c for c in ctx)

    def test_json_no_match(self, run_cli, tmp_path, capsys):
        self._seed_three(run_cli)
        assert run_cli("search", "zzznomatch", "--json") == 0
        data = json.loads(capsys.readouterr().out)
        assert data == {"results": []}
