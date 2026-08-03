import json
from pathlib import Path

from operation_skyshield.input_pygame import LiveClock, capture_units_to_tick


ROOT = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures/live"


def test_frozen_clock_boundaries_and_stall_clamp() -> None:
    vectors = {item["name"]: item for item in json.loads((ROOT / "normalization-vectors.json").read_bytes())["vectors"]}
    for units, tick in vectors["boundaries"]["units_to_tick"]:
        assert capture_units_to_tick(units, 0) == tick
    clock = LiveClock.started(vectors["stall-clamp"]["previous_ns"])
    updated = clock.accept(vectors["stall-clamp"]["poll_ns"])
    assert updated.accepted_elapsed_units == vectors["stall-clamp"]["accepted_units_delta"]
    assert updated.clamped_ns == vectors["stall-clamp"]["clamped_ns_delta"]
    assert capture_units_to_tick(updated.accepted_elapsed_units, 0) == vectors["stall-clamp"]["assigned_tick"]


def test_rebase_zeros_all_session_clock_fields() -> None:
    clock = LiveClock.started(1_000_000_000).accept(6_000_000_000)
    rebased = clock.rebase(6_000_000_000)
    assert rebased.epoch_ns == rebased.previous_ns == 6_000_000_000
    assert (rebased.accepted_elapsed_units, rebased.accumulator_units, rebased.clamped_ns, rebased.clamp_count) == (0, 0, 0, 0)
