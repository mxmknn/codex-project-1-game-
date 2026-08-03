"""Deeply immutable canonical model carriers for the simulation core."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Mapping, TypeAlias

from .fixed import I64_MAX, I64_MIN, require_int


U64_MAX = (1 << 64) - 1


class AppState(str, Enum):
    START = "START"
    PLAYING = "PLAYING"
    GAME_OVER = "GAME_OVER"
    EXIT = "EXIT"


class TerminalCause(str, Enum):
    BOMB = "BOMB"
    LEFT_OVERRUN = "LEFT_OVERRUN"
    RIGHT_OVERRUN = "RIGHT_OVERRUN"


class CommandKind(str, Enum):
    LEFT_DOWN = "LEFT_DOWN"
    LEFT_UP = "LEFT_UP"
    RIGHT_DOWN = "RIGHT_DOWN"
    RIGHT_UP = "RIGHT_UP"
    FIRE_DOWN = "FIRE_DOWN"
    FIRE_UP = "FIRE_UP"
    ENTER_DOWN = "ENTER_DOWN"
    ESC_DOWN = "ESC_DOWN"
    CLOSE = "CLOSE"


class BodyState(str, Enum):
    FREE_FALL = "FREE_FALL"
    CANOPY_DESCENT = "CANOPY_DESCENT"
    UNCONTROLLED_FALL = "UNCONTROLLED_FALL"


class Direction(str, Enum):
    LEFT_TO_RIGHT = "LEFT_TO_RIGHT"
    RIGHT_TO_LEFT = "RIGHT_TO_LEFT"


class ChildKind(str, Enum):
    PARACHUTIST = "PARACHUTIST"
    BOMB = "BOMB"


class ReleaseOutcome(str, Enum):
    ADMITTED = "ADMITTED"
    GLOBAL_CAP = "GLOBAL_CAP"
    SUBTYPE_CAP = "SUBTYPE_CAP"


@dataclass(frozen=True, slots=True)
class VecQ:
    x_q: int
    y_q: int

    def __post_init__(self) -> None:
        require_int(self.x_q, "x_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.y_q, "y_q", minimum=I64_MIN, maximum=I64_MAX)


@dataclass(frozen=True, slots=True)
class InputState:
    left: bool
    right: bool
    fire: bool

    def __post_init__(self) -> None:
        if not all(isinstance(value, bool) for value in (self.left, self.right, self.fire)):
            raise TypeError("input-state values must be bool")


@dataclass(frozen=True, slots=True)
class TickCommand:
    session_index: int
    tick: int
    ordinal: int
    kind: CommandKind

    def __post_init__(self) -> None:
        require_int(self.session_index, "session_index", minimum=0)
        require_int(self.tick, "tick", minimum=-1, maximum=I64_MAX)
        require_int(self.ordinal, "ordinal", minimum=0, maximum=I64_MAX)
        if not isinstance(self.kind, CommandKind):
            raise TypeError("kind must be CommandKind")


@dataclass(frozen=True, slots=True)
class NoOpportunity:
    pass


@dataclass(frozen=True, slots=True)
class Armed:
    trigger_x_q: int

    def __post_init__(self) -> None:
        require_int(self.trigger_x_q, "trigger_x_q", minimum=I64_MIN, maximum=I64_MAX)


@dataclass(frozen=True, slots=True)
class Triggered:
    child_kind: ChildKind
    trigger_x_q: int
    trigger_y_q: int
    attempt_tick: int

    def __post_init__(self) -> None:
        if not isinstance(self.child_kind, ChildKind):
            raise TypeError("child_kind must be ChildKind")
        require_int(self.trigger_x_q, "trigger_x_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.trigger_y_q, "trigger_y_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.attempt_tick, "attempt_tick", minimum=0, maximum=I64_MAX)


@dataclass(frozen=True, slots=True)
class Spent:
    child_kind: ChildKind
    outcome: ReleaseOutcome

    def __post_init__(self) -> None:
        if not isinstance(self.child_kind, ChildKind) or not isinstance(self.outcome, ReleaseOutcome):
            raise TypeError("invalid spent release")


ReleaseStatus: TypeAlias = NoOpportunity | Armed | Triggered | Spent


@dataclass(frozen=True, slots=True)
class PendingRelease:
    parent_seq: int
    child_kind: ChildKind
    child_vel_x_q: int
    trigger_x_q: int
    trigger_y_q: int
    attempt_tick: int

    def __post_init__(self) -> None:
        require_int(self.parent_seq, "parent_seq", minimum=0)
        if not isinstance(self.child_kind, ChildKind):
            raise TypeError("child_kind must be ChildKind")
        require_int(self.child_vel_x_q, "child_vel_x_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.trigger_x_q, "trigger_x_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.trigger_y_q, "trigger_y_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.attempt_tick, "attempt_tick", minimum=0, maximum=I64_MAX)


@dataclass(frozen=True, slots=True)
class SpawnDeadlines:
    helicopter_tick: int
    bomber_tick: int

    def __post_init__(self) -> None:
        require_int(self.helicopter_tick, "helicopter_tick", minimum=0, maximum=I64_MAX)
        require_int(self.bomber_tick, "bomber_tick", minimum=0, maximum=I64_MAX)


@dataclass(frozen=True, slots=True)
class DenialCounters:
    global_cap_denied: int
    projectile_subtype_denied: int
    helicopter_subtype_denied: int
    parachutist_subtype_denied: int
    bomber_subtype_denied: int
    bomb_subtype_denied: int

    def __post_init__(self) -> None:
        for name in self.__slots__:
            require_int(getattr(self, name), name, minimum=0, maximum=I64_MAX)

    @classmethod
    def zero(cls) -> "DenialCounters":
        return cls(0, 0, 0, 0, 0, 0)


def _entity_common(seq: int, pos: VecQ, vel: VecQ, age_ticks: int) -> None:
    require_int(seq, "seq", minimum=0, maximum=I64_MAX)
    if not isinstance(pos, VecQ) or not isinstance(vel, VecQ):
        raise TypeError("pos and vel must be VecQ")
    require_int(age_ticks, "age_ticks", minimum=0, maximum=I64_MAX)


@dataclass(frozen=True, slots=True)
class Projectile:
    seq: int
    pos: VecQ
    vel: VecQ
    age_ticks: int

    def __post_init__(self) -> None:
        _entity_common(self.seq, self.pos, self.vel, self.age_ticks)


@dataclass(frozen=True, slots=True)
class Helicopter:
    seq: int
    pos: VecQ
    vel: VecQ
    age_ticks: int
    direction: Direction
    lane_y_q: int
    release_status: ReleaseStatus

    def __post_init__(self) -> None:
        _entity_common(self.seq, self.pos, self.vel, self.age_ticks)
        if not isinstance(self.direction, Direction):
            raise TypeError("direction must be Direction")
        require_int(self.lane_y_q, "lane_y_q", minimum=I64_MIN, maximum=I64_MAX)
        if not isinstance(self.release_status, (NoOpportunity, Armed, Triggered, Spent)):
            raise TypeError("invalid release status")


@dataclass(frozen=True, slots=True)
class Parachutist:
    seq: int
    pos: VecQ
    vel: VecQ
    age_ticks: int
    body_state: BodyState

    def __post_init__(self) -> None:
        _entity_common(self.seq, self.pos, self.vel, self.age_ticks)
        if not isinstance(self.body_state, BodyState):
            raise TypeError("body_state must be BodyState")


@dataclass(frozen=True, slots=True)
class Bomber:
    seq: int
    pos: VecQ
    vel: VecQ
    age_ticks: int
    direction: Direction
    release_status: ReleaseStatus

    def __post_init__(self) -> None:
        _entity_common(self.seq, self.pos, self.vel, self.age_ticks)
        if not isinstance(self.direction, Direction):
            raise TypeError("direction must be Direction")
        if not isinstance(self.release_status, (NoOpportunity, Armed, Triggered, Spent)):
            raise TypeError("invalid release status")


@dataclass(frozen=True, slots=True)
class Bomb:
    seq: int
    pos: VecQ
    vel: VecQ
    age_ticks: int

    def __post_init__(self) -> None:
        _entity_common(self.seq, self.pos, self.vel, self.age_ticks)


Entity: TypeAlias = Projectile | Helicopter | Parachutist | Bomber | Bomb
FrozenScalar: TypeAlias = None | bool | int | str


@dataclass(frozen=True, slots=True)
class FrozenObject:
    items: tuple[tuple[str, "FrozenValue"], ...]

    def __post_init__(self) -> None:
        if not isinstance(self.items, tuple):
            raise TypeError("items must be a tuple")
        keys: list[str] = []
        for pair in self.items:
            if not isinstance(pair, tuple) or len(pair) != 2 or not isinstance(pair[0], str):
                raise TypeError("each frozen object item must be a (str, value) tuple")
            keys.append(pair[0])
            _validate_frozen(pair[1])
        if keys != sorted(keys) or len(keys) != len(set(keys)):
            raise ValueError("FrozenObject keys must be unique and strictly increasing")


FrozenValue: TypeAlias = FrozenScalar | tuple["FrozenValue", ...] | FrozenObject


def _validate_frozen(value: FrozenValue) -> None:
    if value is None or isinstance(value, (bool, str)):
        return
    if isinstance(value, int):
        return
    if isinstance(value, tuple):
        for item in value:
            _validate_frozen(item)
        return
    if isinstance(value, FrozenObject):
        return
    raise TypeError("value is not deeply immutable")


def freeze_value(value: object) -> FrozenValue:
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, FrozenObject):
        return value
    if isinstance(value, Mapping):
        if not all(isinstance(key, str) for key in value):
            raise TypeError("object keys must be strings")
        return FrozenObject(tuple((key, freeze_value(value[key])) for key in sorted(value)))
    if isinstance(value, (tuple, list)):
        return tuple(freeze_value(item) for item in value)
    raise TypeError("unsupported mutable or noncanonical value")


@dataclass(frozen=True, slots=True)
class GameEvent:
    v: int
    tick: int
    phase: int
    ordinal: int
    type: str
    entity_seq: int | None
    target_seq: int | None
    payload: FrozenObject | Mapping[str, object]

    def __post_init__(self) -> None:
        require_int(self.v, "v", minimum=1, maximum=1)
        require_int(self.tick, "tick", minimum=-1, maximum=I64_MAX)
        require_int(self.phase, "phase", minimum=0, maximum=10)
        require_int(self.ordinal, "ordinal", minimum=0, maximum=I64_MAX)
        if not isinstance(self.type, str) or not self.type:
            raise TypeError("event type must be a nonempty string")
        for value, name in ((self.entity_seq, "entity_seq"), (self.target_seq, "target_seq")):
            if value is not None:
                require_int(value, name, minimum=0, maximum=I64_MAX)
        frozen = freeze_value(self.payload)
        if not isinstance(frozen, FrozenObject):
            raise TypeError("payload must be an object")
        object.__setattr__(self, "payload", frozen)


@dataclass(frozen=True, slots=True)
class GameState:
    app_state: AppState
    session_index: int
    tick: int
    difficulty: int
    score: int
    left_count: int
    right_count: int
    cannon_angle_deg: int
    next_fire_tick: int
    next_entity_seq: int
    rng_state: int
    input_state: InputState
    entities: tuple[Entity, ...]
    pending_releases: tuple[PendingRelease, ...]
    spawn_deadlines: SpawnDeadlines
    denial_counters: DenialCounters
    terminal_cause: TerminalCause | None

    def __post_init__(self) -> None:
        if not isinstance(self.app_state, AppState):
            raise TypeError("app_state must be AppState")
        for value, name, minimum in (
            (self.session_index, "session_index", 0), (self.tick, "tick", -1),
            (self.difficulty, "difficulty", 0), (self.score, "score", 0),
            (self.left_count, "left_count", 0), (self.right_count, "right_count", 0),
            (self.next_fire_tick, "next_fire_tick", 0), (self.next_entity_seq, "next_entity_seq", 0),
        ):
            require_int(value, name, minimum=minimum, maximum=I64_MAX)
        if self.difficulty > 5:
            raise ValueError("difficulty must be in [0, 5]")
        require_int(self.cannon_angle_deg, "cannon_angle_deg", minimum=-165, maximum=-15)
        require_int(self.rng_state, "rng_state", minimum=0, maximum=U64_MAX)
        if not isinstance(self.input_state, InputState):
            raise TypeError("input_state must be InputState")
        if not isinstance(self.entities, tuple) or not all(isinstance(entity, (Projectile, Helicopter, Parachutist, Bomber, Bomb)) for entity in self.entities):
            raise TypeError("entities must be an immutable entity tuple")
        if tuple(entity.seq for entity in self.entities) != tuple(sorted(entity.seq for entity in self.entities)) or len({entity.seq for entity in self.entities}) != len(self.entities):
            raise ValueError("entities must have unique, strictly increasing sequence IDs")
        if not isinstance(self.pending_releases, tuple) or not all(isinstance(item, PendingRelease) for item in self.pending_releases):
            raise TypeError("pending_releases must be a tuple")
        order = tuple((item.attempt_tick, item.parent_seq, item.child_kind.value) for item in self.pending_releases)
        if order != tuple(sorted(order)) or len(order) != len(set(order)):
            raise ValueError("pending releases are not canonically ordered")
        if not isinstance(self.spawn_deadlines, SpawnDeadlines) or not isinstance(self.denial_counters, DenialCounters):
            raise TypeError("invalid state counters")
        if self.terminal_cause is not None and not isinstance(self.terminal_cause, TerminalCause):
            raise TypeError("terminal_cause must be TerminalCause or None")

@dataclass(frozen=True, slots=True)
class CanonicalSnapshot:
    app_state: AppState
    session_index: int
    tick: int
    score: int
    left_count: int
    right_count: int
    difficulty: int
    cannon_angle_deg: int
    next_fire_tick: int
    next_entity_seq: int
    rng_state: int
    input_state: InputState
    entities: tuple[Entity, ...]
    pending_releases: tuple[PendingRelease, ...]
    spawn_deadlines: SpawnDeadlines
    denial_counters: DenialCounters
    terminal_cause: TerminalCause | None

    def __post_init__(self) -> None:
        # Reuse the public state carrier's complete deep validation.  This also
        # rejects list aliases that a caller could otherwise mutate through a
        # frozen snapshot.
        GameState(
            app_state=self.app_state, session_index=self.session_index,
            tick=self.tick, difficulty=self.difficulty, score=self.score,
            left_count=self.left_count, right_count=self.right_count,
            cannon_angle_deg=self.cannon_angle_deg,
            next_fire_tick=self.next_fire_tick,
            next_entity_seq=self.next_entity_seq, rng_state=self.rng_state,
            input_state=self.input_state, entities=self.entities,
            pending_releases=self.pending_releases,
            spawn_deadlines=self.spawn_deadlines,
            denial_counters=self.denial_counters,
            terminal_cause=self.terminal_cause,
        )

    @classmethod
    def from_state(cls, state: GameState) -> "CanonicalSnapshot":
        if not isinstance(state, GameState):
            raise TypeError("state must be GameState")
        return cls(
            state.app_state, state.session_index, state.tick, state.score,
            state.left_count, state.right_count, state.difficulty,
            state.cannon_angle_deg, state.next_fire_tick, state.next_entity_seq,
            state.rng_state, state.input_state, state.entities,
            state.pending_releases, state.spawn_deadlines,
            state.denial_counters, state.terminal_cause,
        )


@dataclass(frozen=True, slots=True)
class StepResult:
    state: GameState
    events: tuple[GameEvent, ...]
    snapshot: CanonicalSnapshot

    def __post_init__(self) -> None:
        if not isinstance(self.state, GameState) or not isinstance(self.snapshot, CanonicalSnapshot):
            raise TypeError("invalid step result")
        if not isinstance(self.events, tuple) or not all(isinstance(event, GameEvent) for event in self.events):
            raise TypeError("events must be a tuple")


@dataclass(frozen=True, slots=True)
class EventLink:
    session_index: int
    tick: int
    phase: int
    ordinal: int
    type: str
    entity_seq: int | None
    target_seq: int | None
    raw_record_sha256: str


@dataclass(frozen=True, slots=True)
class CandidateIdentity:
    acceptance_manifest_id: str
    build_digest: str
    config_digest: str
    direction_digest: str
    event_schema_digest: str
    fixture_manifest_digest: str
    prng_id: str
    snapshot_schema_digest: str
    trace_digest: str
    trace_schema_digest: str
