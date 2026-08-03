from pathlib import Path

from operation_skyshield.config import load_default_config
from operation_skyshield.events import encode_event, encode_events
from operation_skyshield.model import CommandKind, TickCommand
from operation_skyshield.simulation import advance, initial_state


FIXTURES = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures/gameplay"


def test_start_enter_and_start_exit_match_frozen_bytes() -> None:
    config = load_default_config()
    start = initial_state(config)
    entered = advance(start, (TickCommand(0, -1, 0, CommandKind.ENTER_DOWN),), config)
    assert encode_events(entered.events) == (FIXTURES / "start-enter.jsonl").read_bytes()
    exited = advance(start, (TickCommand(0, -1, 0, CommandKind.ESC_DOWN),), config)
    assert encode_events(exited.events) == (FIXTURES / "start-exit-shared.jsonl").read_bytes()
    assert b" " not in encode_event(exited.events[0])


def test_playing_empty_tick_and_exit_replay_bytes() -> None:
    config = load_default_config()
    state = advance(initial_state(config), (TickCommand(0, -1, 0, CommandKind.ENTER_DOWN),), config).state
    tick0 = advance(state, (), config)
    exited = advance(tick0.state, (TickCommand(0, 1, 0, CommandKind.ESC_DOWN),), config)
    actual = encode_events(advance(initial_state(config), (TickCommand(0, -1, 0, CommandKind.ENTER_DOWN),), config).events)
    actual += encode_events(tick0.events) + encode_events(exited.events)
    assert actual == (FIXTURES / "full-replay-short.jsonl").read_bytes()
