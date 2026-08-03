from pathlib import Path
import os
import subprocess
import sys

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


def test_start_exit_is_clean() -> None:
    trace = parse_trace_bytes((ROOT / "traces/accepted-start-exit-esc.jsonl").read_bytes(), ticks=0)
    result = run_headless(trace, ticks=0, config=load_default_config())
    assert result.gameplay_bytes == (ROOT / "gameplay/start-exit-shared.jsonl").read_bytes()


def test_headless_import_path_has_no_pygame() -> None:
    script = (
        "import sys; "
        "from operation_skyshield.headless import run_headless; "
        "from operation_skyshield.input_trace import parse_trace_bytes; "
        "from operation_skyshield.config import load_default_config; "
        "run_headless(parse_trace_bytes(b'{\"v\":1,\"type\":\"trace_header\",\"trace_id\":\"blocked-pygame-proof\",\"session_count\":0}\\n{\"v\":1,\"type\":\"command\",\"session_index\":0,\"tick\":-1,\"ordinal\":0,\"kind\":\"ESC_DOWN\"}\\n', ticks=0), ticks=0, config=load_default_config()); "
        "raise SystemExit(any(n == 'pygame' or n.startswith('pygame.') for n in sys.modules))"
    )
    env = dict(os.environ)
    env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1] / "src")
    completed = subprocess.run([sys.executable, "-c", script], env=env, check=False)
    assert completed.returncode == 0
