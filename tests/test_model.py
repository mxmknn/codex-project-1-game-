from dataclasses import FrozenInstanceError, replace

import pytest

from operation_skyshield.model import (
    AppState,
    BodyState,
    CommandKind,
    DenialCounters,
    Direction,
    FrozenObject,
    GameEvent,
    GameState,
    Helicopter,
    InputState,
    NoOpportunity,
    SpawnDeadlines,
    TickCommand,
    VecQ,
    freeze_value,
)


def initial_state_for_model_test() -> GameState:
    return GameState(
        AppState.START, 0, -1, 0, 0, 0, 0, -90, 0, 0, 0,
        InputState(False, False, False), (), (), SpawnDeadlines(120, 1440),
        DenialCounters.zero(), None,
    )


def test_model_is_deeply_immutable_and_hash_stable() -> None:
    mutable = {"z": [1, {"a": True}], "a": "x"}
    frozen = freeze_value(mutable)
    assert frozen == FrozenObject((("a", "x"), ("z", (1, FrozenObject((("a", True),))))))
    before = hash(frozen)
    mutable["z"][1]["a"] = False
    assert hash(frozen) == before
    assert frozen.items[1][1][1].items[0][1] is True


def test_state_rejects_unsorted_entities_and_bool_for_int() -> None:
    h2 = Helicopter(2, VecQ(0, 0), VecQ(1, 0), 0, Direction.LEFT_TO_RIGHT, 0, NoOpportunity())
    h1 = Helicopter(1, VecQ(0, 0), VecQ(1, 0), 0, Direction.LEFT_TO_RIGHT, 0, NoOpportunity())
    with pytest.raises(ValueError):
        replace(initial_state_for_model_test(), entities=(h2, h1))
    with pytest.raises(TypeError):
        VecQ(True, 0)


def test_initial_state_contract_and_frozen_dataclass() -> None:
    state = initial_state_for_model_test()
    assert state.app_state is AppState.START
    assert state.session_index == 0 and state.tick == -1 and state.rng_state == 0
    assert state.spawn_deadlines == SpawnDeadlines(120, 1440)
    assert state.denial_counters == DenialCounters.zero()
    assert state.input_state == InputState(False, False, False)
    with pytest.raises(FrozenInstanceError):
        state.tick = 0  # type: ignore[misc]


def test_command_and_event_validation() -> None:
    assert TickCommand(0, -1, 0, CommandKind.ENTER_DOWN).kind is CommandKind.ENTER_DOWN
    event = GameEvent(1, 0, 1, 0, "input_changed", None, None, {"session_index": 0, "pressed": True, "key": "LEFT"})
    assert event.payload.items == (("key", "LEFT"), ("pressed", True), ("session_index", 0))
    with pytest.raises(TypeError):
        GameEvent(1, True, 1, 0, "x", None, None, {})
    assert BodyState.CANOPY_DESCENT.value == "CANOPY_DESCENT"
