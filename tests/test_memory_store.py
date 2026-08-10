import json

from mem.config import DEFAULT_KEYWORDS


def _write_config(memdir, **kw):
    memdir.mkdir(parents=True, exist_ok=True)
    cfg = {"memory_dir": str(memdir), "daily_dir": "daily", "memory_file": "MEMORY.md",
           "distill_keywords": DEFAULT_KEYWORDS, "timezone": "UTC"}
    cfg.update(kw)
    (memdir / "config.json").write_text(json.dumps(cfg), encoding="utf-8")


class TestResolution:
    def test_flag_wins_over_env(self, run_cli, tmp_path, monkeypatch):
        a, b = tmp_path / "a", tmp_path / "b"
        monkeypatch.setenv("MEM_DIR", str(b))
        assert run_cli("--memory-dir", str(a), "status") == 0
        import os
        from mem.config import resolve
        from mem.store import status_lines
        cfg = resolve(flag=str(a), env=os.environ)
        assert cfg.memory_dir == a
        assert cfg.daily_dir == a / "daily"
        assert cfg.memory_file == a / "MEMORY.md"

    def test_env_beats_config(self, run_cli, tmp_path, monkeypatch):
        env_dir, cfg_dir = tmp_path / "env", tmp_path / "cfg"
        monkeypatch.setenv("MEM_DIR", str(env_dir))
        _write_config(cfg_dir)
        from mem.config import resolve
        import os
        cfg = resolve(flag=None, env=os.environ)
        assert cfg.memory_dir == env_dir

    def test_config_used_when_no_override(self, run_cli, tmp_path, monkeypatch):
        monkeypatch.setenv("HOME", str(tmp_path / "h"))
        _write_config(tmp_path / "h" / ".local" / "share" / "mem", memory_dir=str(tmp_path / "cfg"))
        from mem.config import resolve
        cfg = resolve(flag=None, env={})
        assert cfg.memory_dir == tmp_path / "cfg"

    def test_default_when_nothing_set(self, tmp_path, monkeypatch):
        monkeypatch.setenv("HOME", str(tmp_path / "h"))
        monkeypatch.delenv("MEM_DIR", raising=False)
        from mem.config import resolve
        cfg = resolve(flag=None, env={})
        assert cfg.memory_dir == tmp_path / "h" / ".local" / "share" / "mem"


class TestInit:
    def test_init_creates_layout(self, run_cli, tmp_path):
        assert run_cli("init") == 0
        d = tmp_path / "mem"
        assert d.is_dir()
        assert (d / "daily").is_dir()
        assert (d / "MEMORY.md").is_file()
        assert (d / "config.json").is_file()
        cfg = json.loads((d / "config.json").read_text())
        assert cfg["memory_dir"] == str(d)
        assert cfg["distill_keywords"] == DEFAULT_KEYWORDS

    def test_init_idempotent(self, run_cli, tmp_path):
        assert run_cli("init") == 0
        (tmp_path / "mem" / "MEMORY.md").write_text("# MEMORY.md\n\nmy precious note\n", encoding="utf-8")
        assert run_cli("init") == 0
        assert (tmp_path / "mem" / "MEMORY.md").read_text() == "# MEMORY.md\n\nmy precious note\n"


class TestStatus:
    def test_status_after_init(self, run_cli, tmp_path, capsys):
        assert run_cli("init") == 0
        assert run_cli("status") == 0
        out = capsys.readouterr().out
        for label in ("memory_dir", "daily_dir", "memory_file", "config"):
            assert label in out
        assert out.count("present") >= 4

    def test_status_before_init(self, run_cli, tmp_path, capsys):
        assert run_cli("status") == 0
        out = capsys.readouterr().out
        assert "missing" in out


class TestStatusNormalization:
    def test_status_normalizes_paths(self, tmp_path, monkeypatch, capsys):
        monkeypatch.setenv("HOME", str(tmp_path / "h"))
        monkeypatch.delenv("MEM_DIR", raising=False)
        memdir = tmp_path / "h" / ".local" / "share" / "mem"
        memdir.mkdir(parents=True)
        (memdir / "config.json").write_text(
            '{"memory_dir": "%s", "daily_dir": "daily", "memory_file": "../MEMORY.md"}' % memdir,
            encoding="utf-8",
        )
        (memdir / "daily").mkdir()
        from mem.cli import main
        assert main([]) != 0  # no command -> usage error; just to exercise parse
        code = main(["--memory-dir", str(memdir), "status"])
        assert code == 0
        out = capsys.readouterr().out
        assert ".." not in out
        assert str((memdir.parent / "MEMORY.md").resolve()) in out
