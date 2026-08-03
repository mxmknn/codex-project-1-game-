"""Standard-library-only deterministic multi-session trace runner."""

from __future__ import annotations

import hashlib
import io
from dataclasses import dataclass
from typing import BinaryIO

from .config import GameConfig
from .events import encode_event
from .input_trace import ParsedTrace, TraceGroup
from .model import AppState, Bomb, Bomber, EventLink, GameState, Helicopter, Parachutist, Projectile
from .simulation import advance, initial_state


class HeadlessLifecycleError(ValueError):
    def __init__(self, code: str, record_index: int | None, tick: int) -> None:
        super().__init__(code)
        self.code = code
        self.record_index = record_index
        self.tick = tick


@dataclass(frozen=True, slots=True)
class HeadlessResult:
    state: GameState
    gameplay_bytes: bytes
    gameplay_digest: str
    event_count: int
    playing_calls: int
    trace_id: str
    first_event_link: EventLink | None
    last_event_link: EventLink | None
    peak_counts: tuple[tuple[str, int], ...]
    culls: tuple[tuple[str, int], ...]
    child_release_denied_totals: tuple[tuple[str, int], ...]


def _address(state: GameState) -> tuple[int, int]:
    if state.app_state is AppState.START:
        return 0, -1
    if state.app_state is AppState.PLAYING:
        return state.session_index, state.tick
    if state.app_state is AppState.GAME_OVER:
        return state.session_index + 1, -1
    return state.session_index, state.tick


def _future_is_fillable(state: GameState, group: TraceGroup | None) -> bool:
    if state.app_state is not AppState.PLAYING:
        return False
    if group is None:
        return True
    if group.session_index == state.session_index and group.tick > state.tick:
        return True
    return group.session_index == state.session_index + 1 and group.tick == -1


def run_headless(
    trace: ParsedTrace,
    *,
    ticks: int,
    config: GameConfig,
    sink: BinaryIO | None = None,
) -> HeadlessResult:
    if not isinstance(trace, ParsedTrace):
        raise TypeError("trace must be ParsedTrace")
    if isinstance(ticks, bool) or not isinstance(ticks, int) or not 0 <= ticks <= 72_000_000:
        raise ValueError("ticks must be in [0, 72000000]")
    collector = io.BytesIO() if sink is None else None
    output = sink if sink is not None else collector
    assert output is not None
    digest = hashlib.sha256()
    event_count = 0
    first_link: EventLink | None = None
    last_link: EventLink | None = None
    peak = {"bomb": 0, "bomber": 0, "helicopter": 0, "parachutist": 0, "projectile": 0, "total": 0}
    culls = {"bomb": 0, "bomber": 0, "helicopter": 0, "parachutist": 0, "projectile": 0, "total": 0}
    child_denials = {"bomb_global_cap": 0, "bomb_subtype_cap": 0, "parachutist_global_cap": 0, "parachutist_subtype_cap": 0}
    playing_calls = 0
    state = initial_state(config)
    cursor = 0
    groups = trace.groups
    while True:
        group = groups[cursor] if cursor < len(groups) else None
        address = _address(state)
        commands = None
        if group is not None and (group.session_index, group.tick) == address:
            if state.app_state is AppState.PLAYING and playing_calls >= ticks:
                raise HeadlessLifecycleError("LIFECYCLE_UNREACHABLE_COMMAND", group.first_record_index, state.tick)
            commands = group.commands
            cursor += 1
        elif state.app_state is AppState.PLAYING and playing_calls < ticks and _future_is_fillable(state, group):
            commands = ()
        elif state.app_state is AppState.GAME_OVER and group is None:
            break
        elif playing_calls == ticks and group is None:
            break
        else:
            record_index = group.first_record_index if group is not None else None
            raise HeadlessLifecycleError("LIFECYCLE_UNREACHABLE_COMMAND", record_index, state.tick)
        began_playing = state.app_state is AppState.PLAYING
        result = advance(state, commands, config)
        for event in result.events:
            raw = encode_event(event)
            written = output.write(raw)
            if written is not None and written != len(raw):
                raise OSError("short gameplay write")
            digest.update(raw)
            payload = dict(event.payload.items)
            event_session = payload.get("session_index", result.state.session_index)
            if isinstance(event_session, bool) or not isinstance(event_session, int):
                event_session = result.state.session_index
            link = EventLink(event_session, event.tick, event.phase, event.ordinal, event.type, event.entity_seq, event.target_seq, hashlib.sha256(raw).hexdigest())
            if first_link is None:
                first_link = link
            last_link = link
            if event.type == "entity_culled":
                key = str(payload["kind"]).lower()
                culls[key] += 1
                culls["total"] += 1
            elif event.type == "child_release_denied":
                key = f"{payload['child_type']}_{payload['reason']}"
                child_denials[key] += 1
            event_count += 1
        if began_playing:
            playing_calls += 1
        state = result.state
        counts = {
            "bomb": sum(isinstance(entity, Bomb) for entity in state.entities),
            "bomber": sum(isinstance(entity, Bomber) for entity in state.entities),
            "helicopter": sum(isinstance(entity, Helicopter) for entity in state.entities),
            "parachutist": sum(isinstance(entity, Parachutist) for entity in state.entities),
            "projectile": sum(isinstance(entity, Projectile) for entity in state.entities),
            "total": len(state.entities),
        }
        for key, value in counts.items():
            peak[key] = max(peak[key], value)
        if state.app_state is AppState.EXIT:
            if cursor != len(groups):
                raise HeadlessLifecycleError("LIFECYCLE_UNREACHABLE_COMMAND", groups[cursor].first_record_index, state.tick)
            break
    raw_output = collector.getvalue() if collector is not None else b""
    return HeadlessResult(
        state, raw_output, digest.hexdigest(), event_count, playing_calls, trace.trace_id,
        first_link, last_link, tuple(sorted(peak.items())), tuple(sorted(culls.items())),
        tuple(sorted(child_denials.items())),
    )
