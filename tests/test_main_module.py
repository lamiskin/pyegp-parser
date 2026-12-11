"""Smoke tests for `python -m pyegp_parser` (parity with pydtsx-parser)."""

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "real_world" / "eg81_process_flows.egp"


def _run_module(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "pyegp_parser", *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def test_module_help():
    result = _run_module("--help")
    assert result.returncode == 0
    assert "usage" in result.stdout.lower()


def test_module_no_args_prints_help():
    result = _run_module()
    assert result.returncode == 0
    assert "usage" in result.stdout.lower()


def test_module_parse_fixture(tmp_path: Path):
    result = _run_module("parse", str(FIXTURE), "--output-dir", str(tmp_path))
    assert result.returncode == 0
    assert (tmp_path / "project.json").is_file()
