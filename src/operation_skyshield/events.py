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
