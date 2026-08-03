import json
from pathlib import Path

import pytest

from operation_skyshield.input_trace import TraceError, parse_trace_bytes


ROOT = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures"


def test_all_frozen_static_rejections_report_exact_code_and_line() -> None:
    cases = json.loads((ROOT / "errors/trace-rejection-expectations.json").read_bytes())["cases"]
    for case in cases:
        raw = ROOT.joinpath(case["input_path"].removeprefix("fixtures/")).read_bytes()
        expected = json.loads(case["error"])
        with pytest.raises(TraceError) as caught:
            parse_trace_bytes(raw, ticks=2)
        assert caught.value.code == expected["error_code"]
        assert caught.value.record_index == expected["record_index"]


def test_equal_tick_trace_is_grouped_immutably() -> None:
    trace = parse_trace_bytes((ROOT / "traces/accepted-equal-tick.jsonl").read_bytes(), ticks=3)
    assert trace.trace_id == "equal-tick-v1" and trace.session_count == 1
    assert tuple((group.session_index, group.tick, len(group.commands)) for group in trace.groups) == (
        (0, -1, 1), (0, 0, 2), (0, 1, 2), (0, 2, 1)
    )


def test_every_frozen_accepted_trace_passes_static_validation() -> None:
    for path in sorted((ROOT / "traces").glob("accepted-*.jsonl")):
        parsed = parse_trace_bytes(path.read_bytes(), ticks=3)
        assert parsed.raw == path.read_bytes()


def test_raw_size_precedence_record_index() -> None:
    with pytest.raises(TraceError) as caught:
        parse_trace_bytes(b"a\nb", ticks=0, maximum_bytes=2)
    assert caught.value.code == "TRACE_SIZE_LIMIT" and caught.value.record_index == 2


def test_missing_final_lf_is_noncanonical() -> None:
    raw = (ROOT / "traces/accepted-start-exit-esc.jsonl").read_bytes().removesuffix(b"\n")
    with pytest.raises(TraceError) as caught:
        parse_trace_bytes(raw, ticks=0)
    assert caught.value.code == "TRACE_NONCANONICAL_JSON" and caught.value.record_index == 2
