"""Canonical gameplay event and snapshot encoding."""

from __future__ import annotations

import hashlib
import json
from collections import OrderedDict
from dataclasses import dataclass
from typing import BinaryIO, Iterable

from .model import (
    Armed,
    Bomb,
    Bomber,
    CanonicalSnapshot,
    FrozenObject,
    FrozenValue,
    GameEvent,
    Helicopter,
    NoOpportunity,
    Parachutist,
    PendingRelease,
    Projectile,
    Spent,
    Triggered,
)

_EVENT_CONTRACTS: dict[str, tuple[frozenset[int], bool, bool, frozenset[str]]] = {
    "state_transition": (frozenset({0, 9}), False, False, frozenset({"cause", "from", "session_index", "to"})),
    "input_changed": (frozenset({1}), False, False, frozenset({"key", "pressed", "session_index"})),
    "projectile_spawned": (frozenset({1}), True, False, frozenset({"pos", "session_index", "vel"})),
    "difficulty_changed": (frozenset({2}), False, False, frozenset({"from", "session_index", "to"})),
    "aircraft_spawned": (frozenset({3}), True, False, frozenset({"direction", "kind", "pos", "session_index", "vel"})),
    "spawn_denied": (frozenset({1, 3}), False, False, frozenset({"kind", "reason", "retry_tick", "session_index"})),
    "child_spawned": (frozenset({3}), True, True, frozenset({"kind", "pos", "session_index", "vel"})),
    "child_release_denied": (frozenset({3}), False, False, frozenset({"attempt_tick", "child_type", "parent_seq", "reason", "session_index"})),
    "release_triggered": (frozenset({4}), True, False, frozenset({"attempt_tick", "child_type", "session_index", "trigger_pos"})),
    "body_state_changed": (frozenset({4, 5}), True, False, frozenset({"from", "reason", "session_index", "to"})),
    "hit_resolved": (frozenset({5}), True, True, frozenset({"score_delta", "session_index", "target_component"})),
    "score_changed": (frozenset({5}), False, False, frozenset({"delta", "from", "session_index", "to"})),
    "cannon_hit": (frozenset({6}), True, False, frozenset({"session_index"})),
    "landing": (frozenset({7}), True, False, frozenset({"from_count", "session_index", "side", "to_count"})),
    "ground_impact": (frozenset({7}), True, False, frozenset({"kind", "session_index", "state"})),
    "entity_culled": (frozenset({8}), True, False, frozenset({"kind", "reason", "session_index"})),
    "terminal_selected": (frozenset({9}), False, False, frozenset({"cause", "left_count", "right_count", "session_index"})),
}
_SNAPSHOT_KEYS = frozenset({
    "app_state", "cannon_angle_deg", "denial_counters", "difficulty", "entities",
    "input_state", "left_count", "next_entity_seq", "next_fire_tick",
    "pending_releases", "right_count", "rng_state", "score", "session_index",
    "spawn_deadlines", "terminal_cause", "tick",
})


def validate_event(event: GameEvent) -> None:
    payload_keys = frozenset(key for key, _ in event.payload.items)
    if event.type == "snapshot":
        if event.phase not in (0, 10) or event.entity_seq is not None or event.target_seq is not None or payload_keys != _SNAPSHOT_KEYS:
            raise ValueError("snapshot event violates events-v1")
        return
    contract = _EVENT_CONTRACTS.get(event.type)
    if contract is None:
        raise ValueError("unknown gameplay event type")
    phases, entity_required, target_required, keys = contract
    if event.phase not in phases or payload_keys != keys:
        raise ValueError("gameplay event violates events-v1")
    if (event.entity_seq is not None) != entity_required:
        raise ValueError("gameplay event entity_seq nullability mismatch")
    if event.type == "body_state_changed":
        target_required = event.phase == 5
    if (event.target_seq is not None) != target_required:
        raise ValueError("gameplay event target_seq nullability mismatch")


def _plain(value: FrozenValue) -> object:
    if isinstance(value, FrozenObject):
        return OrderedDict((key, _plain(child)) for key, child in value.items)
    if isinstance(value, tuple):
        return [_plain(child) for child in value]
    return value


def _release(status: object) -> OrderedDict[str, object]:
    values: dict[str, object] = {
        "attempt_tick": None,
        "child_kind": None,
        "outcome": None,
        "status": "NONE",
        "trigger_x_q": None,
        "trigger_y_q": None,
    }
    if isinstance(status, Armed):
        values.update(status="ARMED", trigger_x_q=status.trigger_x_q)
    elif isinstance(status, Triggered):
        values.update(
            attempt_tick=status.attempt_tick,
            child_kind=status.child_kind.value,
            status="TRIGGERED",
            trigger_x_q=status.trigger_x_q,
            trigger_y_q=status.trigger_y_q,
        )
    elif isinstance(status, Spent):
        values.update(child_kind=status.child_kind.value, outcome=status.outcome.value, status="SPENT")
    elif not isinstance(status, NoOpportunity):
        raise TypeError("unknown release status")
    return OrderedDict((key, values[key]) for key in sorted(values))


def _entity(entity: object) -> OrderedDict[str, object]:
    base: dict[str, object] = {
        "age_ticks": entity.age_ticks,
        "kind": "",
        "pos": [entity.pos.x_q, entity.pos.y_q],
        "seq": entity.seq,
        "vel": [entity.vel.x_q, entity.vel.y_q],
    }
    if isinstance(entity, Projectile):
        base["kind"] = "PROJECTILE"
    elif isinstance(entity, Helicopter):
        base.update(kind="HELICOPTER", direction=entity.direction.value, lane_y_q=entity.lane_y_q, release_status=_release(entity.release_status))
    elif isinstance(entity, Parachutist):
        base.update(kind="PARACHUTIST", body_state=entity.body_state.value)
    elif isinstance(entity, Bomber):
        base.update(kind="BOMBER", direction=entity.direction.value, release_status=_release(entity.release_status))
    elif isinstance(entity, Bomb):
        base["kind"] = "BOMB"
    else:
        raise TypeError("unknown entity")
    return OrderedDict((key, base[key]) for key in sorted(base))


def _pending(item: PendingRelease) -> OrderedDict[str, object]:
    values = {
        "attempt_tick": item.attempt_tick,
        "child_kind": item.child_kind.value,
        "child_vel_x_q": item.child_vel_x_q,
        "parent_seq": item.parent_seq,
        "trigger_x_q": item.trigger_x_q,
        "trigger_y_q": item.trigger_y_q,
    }
    return OrderedDict((key, values[key]) for key in sorted(values))


def snapshot_payload(snapshot: CanonicalSnapshot) -> OrderedDict[str, object]:
    if not isinstance(snapshot, CanonicalSnapshot):
        raise TypeError("snapshot must be CanonicalSnapshot")
    values: dict[str, object] = {
        "app_state": snapshot.app_state.value,
        "cannon_angle_deg": snapshot.cannon_angle_deg,
        "denial_counters": OrderedDict((key, getattr(snapshot.denial_counters, key)) for key in sorted(snapshot.denial_counters.__slots__)),
        "difficulty": snapshot.difficulty,
        "entities": [_entity(entity) for entity in snapshot.entities],
        "input_state": OrderedDict((
            ("fire", snapshot.input_state.fire),
            ("left", snapshot.input_state.left),
            ("right", snapshot.input_state.right),
        )),
        "left_count": snapshot.left_count,
        "next_entity_seq": snapshot.next_entity_seq,
        "next_fire_tick": snapshot.next_fire_tick,
        "pending_releases": [_pending(item) for item in snapshot.pending_releases],
        "right_count": snapshot.right_count,
        "rng_state": snapshot.rng_state,
        "score": snapshot.score,
        "session_index": snapshot.session_index,
        "spawn_deadlines": OrderedDict((
            ("bomber_tick", snapshot.spawn_deadlines.bomber_tick),
            ("helicopter_tick", snapshot.spawn_deadlines.helicopter_tick),
        )),
        "terminal_cause": snapshot.terminal_cause.value if snapshot.terminal_cause else None,
        "tick": snapshot.tick,
    }
    return OrderedDict((key, values[key]) for key in sorted(values))


def event_object(event: GameEvent) -> OrderedDict[str, object]:
    payload = snapshot_payload(event.payload) if isinstance(event.payload, CanonicalSnapshot) else _plain(event.payload)
    return OrderedDict((
        ("v", event.v),
        ("tick", event.tick),
        ("phase", event.phase),
        ("ordinal", event.ordinal),
        ("type", event.type),
        ("entity_seq", event.entity_seq),
        ("target_seq", event.target_seq),
        ("payload", payload),
    ))


def encode_event(event: GameEvent) -> bytes:
    validate_event(event)
    return (json.dumps(event_object(event), ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def encode_events(events: Iterable[GameEvent]) -> bytes:
    return b"".join(encode_event(event) for event in events)


def encode_snapshot(snapshot: CanonicalSnapshot) -> bytes:
    return (json.dumps(snapshot_payload(snapshot), ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


@dataclass(slots=True)
class GameplayWriter:
    sink: BinaryIO
    record_count: int = 0
    _digest: object = None

    def __post_init__(self) -> None:
        self._digest = hashlib.sha256()

    def write(self, event: GameEvent) -> bytes:
        raw = encode_event(event)
        written = self.sink.write(raw)
        if written is not None and written != len(raw):
            raise OSError("short gameplay write")
        self._digest.update(raw)
        self.record_count += 1
        return raw

    @property
    def digest(self) -> str:
        return self._digest.hexdigest()
