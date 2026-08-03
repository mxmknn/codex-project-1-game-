from dataclasses import replace
from pathlib import Path

import pytest

from operation_skyshield.config import load_default_config
from operation_skyshield.events import encode_events
from operation_skyshield.model import (
    AppState,
    BodyState,
    Bomb,
    Armed,
    CommandKind,
    Direction,
    Helicopter,
    InputState,
    Parachutist,
    Projectile,
    SpawnDeadlines,
    TerminalCause,
    TickCommand,
    VecQ,
)
from operation_skyshield.simulation import CommandError, LifecycleError, advance, initial_state, snapshot_of


FIXTURES = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures/gameplay"


def entered_state():
    config = load_default_config()
    return config, advance(initial_state(config), (TickCommand(0, -1, 0, CommandKind.ENTER_DOWN),), config).state


def test_initial_and_lifecycle_are_exact() -> None:
    config = load_default_config()
    state = initial_state(config)
    assert state.app_state is AppState.START and state.tick == -1 and state.rng_state == 0
    result = advance(state, (TickCommand(0, -1, 0, CommandKind.CLOSE),), config)
    assert result.state.app_state is AppState.EXIT
    with pytest.raises(LifecycleError):
        advance(result.state, (), config)


def test_command_validation_is_atomic() -> None:
    config, state = entered_state()
    with pytest.raises(CommandError):
        advance(state, (TickCommand(0, 0, 1, CommandKind.FIRE_DOWN),), config)
    assert state.input_state == InputState(False, False, False)


def test_difficulty_boundary_frozen_bytes_and_snapshot_identity() -> None:
    config, state = entered_state()
    state = replace(state, tick=7199, spawn_deadlines=SpawnDeadlines(9000, 10000))
    before = advance(state, (), config)
    assert encode_events(before.events) == (FIXTURES / "difficulty-7199.jsonl").read_bytes()
    assert snapshot_of(before.state, config) == before.snapshot
    at = advance(before.state, (), config)
    assert encode_events(at.events) == (FIXTURES / "difficulty-7200.jsonl").read_bytes()
    assert at.state.difficulty == 1 and at.state.tick == 7201


@pytest.mark.parametrize(
    ("cause", "x_q", "left", "right", "fixture"),
    (
        (TerminalCause.LEFT_OVERRUN, 0, 5, 0, "terminal-left-overrun.jsonl"),
        (TerminalCause.RIGHT_OVERRUN, 26_214_400, 0, 5, "terminal-right-overrun.jsonl"),
    ),
)
def test_landing_terminals_match_frozen_streams(cause, x_q, left, right, fixture) -> None:
    config, state = entered_state()
    body = Parachutist(0, VecQ(x_q, 35_389_439), VecQ(0, 30_037), 0, BodyState.CANOPY_DESCENT)
    state = replace(state, entities=(body,), next_entity_seq=1, left_count=left, right_count=right)
    result = advance(state, (), config)
    assert result.state.terminal_cause is cause
    assert encode_events(result.events) == (FIXTURES / fixture).read_bytes()


def test_bomb_terminal_exit_and_restart_match_frozen_streams() -> None:
    config, state = entered_state()
    bomb = Bomb(0, VecQ(26_214_400, 36_962_304), VecQ(0, 0), 0)
    terminal = advance(replace(state, entities=(bomb,), next_entity_seq=1), (), config)
    assert encode_events(terminal.events) == (FIXTURES / "terminal-bomb.jsonl").read_bytes()
    exited = advance(terminal.state, (TickCommand(1, -1, 0, CommandKind.ESC_DOWN),), config)
    assert encode_events(exited.events) == (FIXTURES / "gameover-exit-bomb-shared.jsonl").read_bytes()
    restarted = advance(terminal.state, (TickCommand(1, -1, 0, CommandKind.ENTER_DOWN),), config)
    assert encode_events(restarted.events) == (FIXTURES / "gameover-restart.jsonl").read_bytes()


def test_projectile_cap_denial_consumes_no_rng_and_no_cooldown() -> None:
    config, state = entered_state()
    projectiles = tuple(Projectile(seq, VecQ(26_214_400, 19_660_800), VecQ(0, 0), 0) for seq in range(60))
    state = replace(state, entities=projectiles, next_entity_seq=60)
    result = advance(state, (TickCommand(0, 0, 0, CommandKind.FIRE_DOWN),), config)
    assert result.state.rng_state == state.rng_state
    assert result.state.next_fire_tick == 0
    assert result.state.denial_counters.projectile_subtype_denied == 1
    assert not any(event.type == "projectile_spawned" for event in result.events)


def test_release_trigger_stores_actual_aircraft_center() -> None:
    config, state = entered_state()
    helicopter = Helicopter(0, VecQ(-1, 4_587_520), VecQ(2, 0), 0, Direction.LEFT_TO_RIGHT, 4_587_520, Armed(0))
    result = advance(replace(state, entities=(helicopter,), next_entity_seq=1), (), config)
    assert result.state.pending_releases[0].trigger_x_q == 1
    release = next(event for event in result.events if event.type == "release_triggered")
    assert dict(release.payload.items)["trigger_pos"] == (1, 4_587_520)
