from pathlib import Path

from operation_skyshield.config import load_default_config
from operation_skyshield.headless import run_headless
from operation_skyshield.input_trace import parse_trace_bytes
from operation_skyshield.model import AppState


ROOT = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures"


def test_short_replay_matches_frozen_gameplay() -> None:
    trace = parse_trace_bytes((ROOT / "traces/accepted-one-session-eof-playing.jsonl").read_bytes(), ticks=1)
    result = run_headless(trace, ticks=1, config=load_default_config())
    assert result.state.app_state is AppState.PLAYING
    frozen_lines = (ROOT / "gameplay/full-replay-short.jsonl").read_bytes().splitlines(keepends=True)
    assert result.gameplay_bytes == b"".join(frozen_lines[:3])
    assert result.playing_calls == 1


def test_start_exit_is_clean_and_import_path_has_no_pygame() -> None:
    import sys

    trace = parse_trace_bytes((ROOT / "traces/accepted-start-exit-esc.jsonl").read_bytes(), ticks=0)
    result = run_headless(trace, ticks=0, config=load_default_config())
    assert result.gameplay_bytes == (ROOT / "gameplay/start-exit-shared.jsonl").read_bytes()
    assert not any(name == "pygame" or name.startswith("pygame.") for name in sys.modules)
