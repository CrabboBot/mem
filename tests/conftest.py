import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mem.cli import main  # noqa: E402


@pytest.fixture
def run_cli(tmp_path, monkeypatch):
    """Return a helper that invokes the CLI with a fixed memory dir and no env/config interference."""
    monkeypatch.delenv("MEM_DIR", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))

    def _run(*argv):
        args = list(argv)
        if "--memory-dir" not in args and not any(a.startswith("--memory-dir=") for a in args):
            args = ["--memory-dir", str(tmp_path / "mem")] + args
        return main(args)

    return _run


@pytest.fixture
def memdir(run_cli):
    """An initialized memory directory."""
    assert run_cli("init") == 0
    return run_cli
