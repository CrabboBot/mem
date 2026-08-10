from datetime import datetime
from zoneinfo import ZoneInfo


def _today():
    return datetime.now(ZoneInfo("UTC")).strftime("%Y-%m-%d")


def _seed_note(run_cli, text):
    run_cli("add", text)


class TestDistill:
    def test_keyword_line_becomes_candidate(self, run_cli, tmp_path, capsys):
        run_cli("init")
        _seed_note(run_cli, "remember to check the pipeline")
        _seed_note(run_cli, "ordinary note with no keyword")
        assert run_cli("distill", "--last", "1") == 0
        out = capsys.readouterr().out
        assert "remember to check the pipeline" in out
        assert "ordinary note" not in out

    def test_existing_content_not_reproposed(self, run_cli, tmp_path, capsys):
        run_cli("init")
        _seed_note(run_cli, "remember to check the pipeline")
        assert run_cli("distill", "--last", "1", "--apply") == 0
        out = capsys.readouterr().out
        assert "No candidates" in out or "no candidates" in out.lower() or "remember to check the pipeline" not in out

    def test_dry_run_writes_nothing(self, run_cli, tmp_path, capsys):
        run_cli("init")
        _seed_note(run_cli, "remember to check the pipeline")
        before = (tmp_path / "mem" / "MEMORY.md").read_text()
        assert run_cli("distill", "--last", "1") == 0
        after = (tmp_path / "mem" / "MEMORY.md").read_text()
        assert before == after

    def test_apply_appends_dated_section(self, run_cli, tmp_path, capsys):
        run_cli("init")
        _seed_note(run_cli, "remember to check the pipeline")
        assert run_cli("distill", "--last", "1", "--apply") == 0
        content = (tmp_path / "mem" / "MEMORY.md").read_text()
        assert f"## {_today()}" in content
        assert "remember to check the pipeline" in content

    def test_second_apply_noop(self, run_cli, tmp_path, capsys):
        run_cli("init")
        _seed_note(run_cli, "remember to check the pipeline")
        run_cli("distill", "--last", "1", "--apply")
        first = (tmp_path / "mem" / "MEMORY.md").read_text()
        run_cli("distill", "--last", "1", "--apply")
        second = (tmp_path / "mem" / "MEMORY.md").read_text()
        assert first == second
        assert second.count("remember to check the pipeline") == 1


class TestDistillPolish:
    def test_duplicate_bodies_collapsed(self, run_cli, tmp_path, capsys):
        run_cli("init")
        _seed_note(run_cli, "remember the pipeline")
        _seed_note(run_cli, "remember the pipeline")
        assert run_cli("distill", "--last", "1") == 0
        out = capsys.readouterr().out
        assert out.count("remember the pipeline") == 1

    def test_bullet_marker_stripped(self, run_cli, tmp_path, capsys):
        run_cli("init")
        # write a plain bullet line WITHOUT the timestamp prefix, as hand-edited notes have
        (tmp_path / "mem" / "daily" / f"{_today()}.md").write_text(
            f"# {_today()}\n- remember the pipeline\n", encoding="utf-8"
        )
        assert run_cli("distill", "--last", "1") == 0
        out = capsys.readouterr().out
        assert "- remember the pipeline" in out
        assert "- - remember" not in out

    def test_timestamped_lines_still_stripped(self, run_cli, tmp_path, capsys):
        run_cli("init")
        _seed_note(run_cli, "remember to check the pipeline")
        assert run_cli("distill", "--last", "1") == 0
        out = capsys.readouterr().out
        assert "remember to check the pipeline" in out
        assert not out.lstrip().startswith("- - ")
