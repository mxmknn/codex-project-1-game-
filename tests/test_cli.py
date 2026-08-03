import io
import json
from pathlib import Path

import pytest

from operation_skyshield.app import AppResult
from operation_skyshield.cli import CLIError, HELP_BYTES, VERSION_BYTES, main, parse_args
from operation_skyshield.input_pygame import LiveClock
from operation_skyshield.simulation import initial_state


ROOT = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures"


def test_help_and_version_are_frozen_bytes() -> None:
    assert HELP_BYTES == (ROOT / "cli/help.txt").read_bytes()
    assert VERSION_BYTES == (ROOT / "cli/version.txt").read_bytes()
    for argv, expected in ((["--help"], HELP_BYTES), (["--version"], VERSION_BYTES)):
        stdout, stderr = io.BytesIO(), io.BytesIO()
        assert main(argv, stdout=stdout, stderr=stderr) == 0
        assert stdout.getvalue() == expected and stderr.getvalue() == b""


def test_frozen_cli_rejection_matrix() -> None:
    cases = json.loads((ROOT / "cli/rejection-matrix.json").read_bytes())["cases"]
    for case in cases:
        with pytest.raises(CLIError) as caught:
            parse_args(case["argv"])
        assert caught.value.code == case["code"]


def test_frozen_valid_cli_modes() -> None:
    cases = json.loads((ROOT / "cli/valid-matrix.json").read_bytes())["cases"]
    for case in cases[:6]:
        parsed = parse_args(case["argv"])
        assert parsed.mode == case["mode"]


def test_headless_stdout_matches_frozen_gameplay() -> None:
    stdout, stderr = io.BytesIO(), io.BytesIO()
    status = main(
        [
            "--headless",
            "--trace",
            str(ROOT / "traces/accepted-start-exit-esc.jsonl"),
            "--ticks",
            "0",
        ],
        stdout=stdout,
        stderr=stderr,
    )
    assert status == 0
    assert stdout.getvalue() == (ROOT / "gameplay/start-exit-shared.jsonl").read_bytes()
    assert stderr.getvalue() == b""


def test_headless_file_output_is_atomic(tmp_path: Path) -> None:
    destination = tmp_path / "gameplay.jsonl"
    status = main(
        [
            "--headless",
            "--trace",
            str(ROOT / "traces/accepted-start-exit-esc.jsonl"),
            "--ticks",
            "0",
            "--gameplay-output",
            str(destination),
        ],
        stdout=io.BytesIO(),
        stderr=io.BytesIO(),
    )
    assert status == 0
    assert destination.read_bytes() == (ROOT / "gameplay/start-exit-shared.jsonl").read_bytes()
    assert not tuple(tmp_path.glob(".*.tmp"))


def test_interactive_file_gameplay_and_stdout_summary(monkeypatch, tmp_path: Path) -> None:
    import operation_skyshield.app as app

    gameplay = b"{\"test\":true}\n"

    def fake_run(config, *, event_sink=None, **_kwargs):
        if event_sink is not None:
            event_sink(gameplay)
        empty_counts = (("bomb", 0), ("bomber", 0), ("helicopter", 0), ("parachutist", 0), ("projectile", 0), ("total", 0))
        child_denials = (("bomb_global_cap", 0), ("bomb_subtype_cap", 0), ("parachutist_global_cap", 0), ("parachutist_subtype_cap", 0))
        return AppResult(0, initial_state(config), 1, "0" * 64, 0, LiveClock.started(0), 0, None, None, empty_counts, empty_counts, child_denials, 1)

    monkeypatch.setattr(app, "run_app", fake_run)
    destination = tmp_path / "interactive.jsonl"
    stdout, stderr = io.BytesIO(), io.BytesIO()
    status = main(
        ["--interactive", "--gameplay-output", str(destination), "--diagnostic-summary", "-"],
        stdout=stdout,
        stderr=stderr,
    )
    assert status == 0 and stderr.getvalue() == b""
    assert destination.read_bytes() == gameplay
    assert json.loads(stdout.getvalue())["mode"] == "interactive"
