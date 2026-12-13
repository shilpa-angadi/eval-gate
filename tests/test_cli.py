"""CLI exit codes and output over real files."""

from __future__ import annotations

import json
from pathlib import Path

from evalgate.cli import main


def _write(tmp: Path, results: dict, thresholds: dict) -> tuple[str, str]:
    r = tmp / "results.json"
    t = tmp / "thresholds.json"
    r.write_text(json.dumps(results))
    t.write_text(json.dumps(thresholds))
    return str(r), str(t)


def test_exit_zero_on_pass(tmp_path: Path, capsys) -> None:
    r, t = _write(tmp_path, {"acc": 0.9}, {"acc": {"min": 0.8}})
    assert main(["check", "--results", r, "--thresholds", t]) == 0
    assert "GATE PASSED" in capsys.readouterr().out


def test_exit_one_on_fail(tmp_path: Path, capsys) -> None:
    r, t = _write(tmp_path, {"acc": 0.5}, {"acc": {"min": 0.8}})
    assert main(["check", "--results", r, "--thresholds", t]) == 1
    assert "GATE FAILED" in capsys.readouterr().out


def test_json_output(tmp_path: Path, capsys) -> None:
    r, t = _write(tmp_path, {"acc": 0.9}, {"acc": {"min": 0.8}})
    main(["check", "--results", r, "--thresholds", t, "--json"])
    payload = json.loads(capsys.readouterr().out)
    assert payload["passed"] is True
    assert payload["checks"][0]["metric"] == "acc"


def test_bundled_example_passes(tmp_path: Path) -> None:
    # the examples shipped in the repo should pass their own thresholds
    root = Path(__file__).resolve().parent.parent / "examples"
    assert main(["check", "--results", str(root / "results.json"), "--thresholds", str(root / "thresholds.json")]) == 0
