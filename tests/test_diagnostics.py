import json
from pathlib import Path

from operation_skyshield.diagnostics import SanitizedError, encode_error, project_headless, encode_summary
from operation_skyshield.headless import run_headless
from operation_skyshield.input_trace import parse_trace_bytes
from operation_skyshield.config import load_default_config


ROOT = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures"


def test_sanitized_error_exact_key_order() -> None:
    raw = encode_error(SanitizedError("LIFECYCLE_ADVANCE_AFTER_EXIT", "LIFECYCLE_ERROR", None, "SIMULATE", 0))
    expected = json.loads((ROOT / "errors/lifecycle-errors.json").read_bytes())["advance_after_exit"].encode()
    assert raw == expected
    assert tuple(json.loads(raw)) == ("error_code", "exception_class", "record_index", "stage", "tick")


def test_headless_diagnostics_do_not_change_gameplay() -> None:
    config = load_default_config()
    trace = parse_trace_bytes((ROOT / "traces/accepted-start-exit-esc.jsonl").read_bytes(), ticks=0)
    result = run_headless(trace, ticks=0, config=config)
    projection = project_headless(result, config=config, trace_digest="0" * 64)
    summary = encode_summary(projection)
    assert json.loads(summary)["raw_elapsed_ns"] is None
    assert result.gameplay_bytes == (ROOT / "gameplay/start-exit-shared.jsonl").read_bytes()
