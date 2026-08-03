import dataclasses
import io
import json
import os
from pathlib import Path

import pytest

from operation_skyshield import app
from operation_skyshield.cli import CLIError, _AtomicSink, _regular_input, _validate_paths, main, parse_args
from operation_skyshield.config import MAX_RESOURCE_BYTES, ConfigNode, ConfigValidationError, load_default_config
from operation_skyshield.headless import HeadlessLifecycleError, run_headless
from operation_skyshield.input_trace import TraceError, parse_trace_bytes
from operation_skyshield.simulation import initial_state, snapshot_of


def _line(value: dict[str, object]) -> bytes:
    return (json.dumps(value, separators=(",", ":"), ensure_ascii=False) + "\n").encode()


def test_external_resource_read_is_bounded(tmp_path: Path) -> None:
    path = tmp_path / "resource.json"
    path.write_bytes(b"x" * (MAX_RESOURCE_BYTES + 1))
    with pytest.raises(ConfigValidationError) as caught:
        _regular_input(str(path))
    assert caught.value.code == "RESOURCE_TOO_LARGE"


def test_duplicate_kind_reports_actual_physical_record() -> None:
    raw = b"".join(
        [
            _line({"v": 1, "type": "trace_header", "trace_id": "duplicate", "session_count": 1}),
            _line({"v": 1, "type": "command", "session_index": 0, "tick": -1, "ordinal": 0, "kind": "ENTER_DOWN"}),
            _line({"v": 1, "type": "command", "session_index": 0, "tick": 0, "ordinal": 0, "kind": "LEFT_DOWN"}),
            _line({"v": 1, "type": "command", "session_index": 0, "tick": 0, "ordinal": 1, "kind": "LEFT_DOWN"}),
        ]
    )
    with pytest.raises(TraceError) as caught:
        parse_trace_bytes(raw, ticks=1)
    assert (caught.value.code, caught.value.record_index) == ("TRACE_DUPLICATE_RECORD", 4)


def test_tick_budget_is_global_across_sessions() -> None:
    config = load_default_config()
    terminal = ConfigNode(tuple((key, 0 if key == "side_threshold" else value) for key, value in config.terminal.values))
    config = dataclasses.replace(config, terminal=terminal)
    raw = b"".join(
        [
            _line({"v": 1, "type": "trace_header", "trace_id": "global-budget", "session_count": 2}),
            _line({"v": 1, "type": "command", "session_index": 0, "tick": -1, "ordinal": 0, "kind": "ENTER_DOWN"}),
            _line({"v": 1, "type": "command", "session_index": 1, "tick": -1, "ordinal": 0, "kind": "ENTER_DOWN"}),
            _line({"v": 1, "type": "command", "session_index": 1, "tick": 0, "ordinal": 0, "kind": "ESC_DOWN"}),
        ]
    )
    trace = parse_trace_bytes(raw, ticks=1)
    with pytest.raises(HeadlessLifecycleError) as caught:
        run_headless(trace, ticks=1, config=config)
    assert caught.value.record_index == 4


def test_snapshot_rejects_mutable_collection_aliases() -> None:
    config = load_default_config()
    snapshot = snapshot_of(initial_state(config), config)
    with pytest.raises(TypeError):
        dataclasses.replace(snapshot, entities=[])
    with pytest.raises(TypeError):
        dataclasses.replace(snapshot, pending_releases=[])


def test_hardlink_input_output_collision_is_rejected(tmp_path: Path) -> None:
    source = tmp_path / "input"
    target = tmp_path / "output"
    source.write_bytes(b"{}\n")
    os.link(source, target)
    parsed = parse_args(["--interactive", "--config", str(source), "--gameplay-output", str(target), "--overwrite"])
    with pytest.raises(CLIError) as caught:
        _validate_paths(parsed)
    assert caught.value.code == "PATH_COLLISION"


def test_atomic_sink_no_clobber_wins_target_creation_race(tmp_path: Path) -> None:
    target = tmp_path / "out"
    sink = _AtomicSink(target, False, "GAMEPLAY_WRITE")
    stream = sink.open()
    stream.write(b"candidate")
    target.write_bytes(b"attacker")
    with pytest.raises(Exception) as caught:
        sink.commit()
    assert getattr(caught.value, "code", None) == "OUTPUT_REPLACE_FAILED"
    assert target.read_bytes() == b"attacker"
    assert not tuple(tmp_path.glob(".*.tmp"))


def test_atomic_sink_detects_parent_symlink_swap(tmp_path: Path) -> None:
    first, second = tmp_path / "first", tmp_path / "second"
    first.mkdir(); second.mkdir()
    link = tmp_path / "current"
    link.symlink_to(first, target_is_directory=True)
    sink = _AtomicSink(link / "out", False, "GAMEPLAY_WRITE")
    stream = sink.open(); stream.write(b"candidate")
    link.unlink(); link.symlink_to(second, target_is_directory=True)
    with pytest.raises(Exception) as caught:
        sink.commit()
    assert getattr(caught.value, "code", None) == "OUTPUT_REPLACE_FAILED"
    assert not (second / "out").exists()


def test_interactive_event_queue_times_out_without_sleep() -> None:
    now = [0]
    queue = app.InteractiveEventQueue(lambda _raw: 0, now_ns=lambda: now[0], capacity=2, timeout_ns=2_000_000_000)
    queue.enqueue(b"a")
    queue.enqueue(b"b")
    now[0] = 2_000_000_000
    with pytest.raises(app.BackpressureTimeoutError):
        queue.drain()


class _BrokenOutput:
    def __init__(self, *, complete_before_break: int) -> None:
        self.remaining = complete_before_break

    def write(self, raw: bytes) -> int:
        if self.remaining == 0:
            raise BrokenPipeError
        self.remaining -= 1
        return len(raw)


def _start_exit_trace(tmp_path: Path) -> Path:
    path = tmp_path / "trace.jsonl"
    path.write_bytes(
        b"".join(
            [
                _line({"v": 1, "type": "trace_header", "trace_id": "pipe", "session_count": 0}),
                _line({"v": 1, "type": "command", "session_index": 0, "tick": -1, "ordinal": 0, "kind": "ESC_DOWN"}),
            ]
        )
    )
    return path


def test_broken_pipe_before_first_complete_record_is_status_four(tmp_path: Path) -> None:
    stderr = io.BytesIO()
    status = main(
        ["--headless", "--trace", str(_start_exit_trace(tmp_path)), "--ticks", "0"],
        stdout=_BrokenOutput(complete_before_break=0), stderr=stderr,
    )
    assert status == 4
    assert json.loads(stderr.getvalue())["error_code"] == "OUTPUT_BROKEN_PIPE_EMPTY"


def test_broken_pipe_after_complete_record_is_clean_and_silent(tmp_path: Path) -> None:
    stderr = io.BytesIO()
    status = main(
        ["--headless", "--trace", str(_start_exit_trace(tmp_path)), "--ticks", "0"],
        stdout=_BrokenOutput(complete_before_break=1), stderr=stderr,
    )
    assert status == 0
    assert stderr.getvalue() == b""
