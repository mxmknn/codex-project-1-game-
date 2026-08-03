"""Authoritative immutable lifecycle and ten-phase simulation."""

from __future__ import annotations

from dataclasses import replace

from .collision import (
    circle_circle_overlap,
    circle_rect_overlap,
    crosses_horizontal_line,
    directed_crosses_x,
    fully_outside_viewport,
    segment_intersects_x_corridor,
)
from .config import GameConfig
from .events import snapshot_payload
from .fixed import CircleQ, RectQ, q30_multiply
from .model import (
    AppState,
    Armed,
    BodyState,
    Bomb,
    Bomber,
    CanonicalSnapshot,
    ChildKind,
    CommandKind,
    DenialCounters,
    Direction,
    GameEvent,
    GameState,
    Helicopter,
    InputState,
    NoOpportunity,
    Parachutist,
    PendingRelease,
    Projectile,
    ReleaseOutcome,
    SpawnDeadlines,
    Spent,
    StepResult,
    TerminalCause,
    TickCommand,
    Triggered,
    VecQ,
)
from .rng import Pcg32, expand_seed, session_seed


class LifecycleError(ValueError):
    pass


class CommandError(ValueError):
    pass


class InvariantError(RuntimeError):
    pass


def _integer(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise InvariantError("configuration integer expected")
    return value


def initial_state(config: GameConfig) -> GameState:
    return GameState(
        app_state=AppState.START,
        session_index=0,
        tick=-1,
        difficulty=0,
        score=0,
        left_count=0,
        right_count=0,
        cannon_angle_deg=_integer(config.cannon.angle_default_deg),
        next_fire_tick=_integer(config.cannon.next_fire_initial_tick),
        next_entity_seq=0,
        rng_state=0,
        input_state=InputState(False, False, False),
        entities=(),
        pending_releases=(),
        spawn_deadlines=SpawnDeadlines(
            _integer(config.spawn.initial_helicopter_tick),
            _integer(config.spawn.initial_bomber_tick),
        ),
        denial_counters=DenialCounters.zero(),
        terminal_cause=None,
    )


def snapshot_of(state: GameState, config: GameConfig) -> CanonicalSnapshot:
    del config
    return CanonicalSnapshot.from_state(state)


def _event(
    tick: int,
    phase: int,
    ordinal: int,
    event_type: str,
    entity_seq: int | None,
    target_seq: int | None,
    payload: dict[str, object],
) -> GameEvent:
    return GameEvent(1, tick, phase, ordinal, event_type, entity_seq, target_seq, payload)


def _snapshot_event(snapshot: CanonicalSnapshot, envelope_tick: int, phase: int, ordinal: int) -> GameEvent:
    return _event(envelope_tick, phase, ordinal, "snapshot", None, None, dict(snapshot_payload(snapshot)))


def _lifecycle_result(state: GameState, returned: GameState, envelope_tick: int, cause: TerminalCause | None, config: GameConfig) -> StepResult:
    transition = _event(
        envelope_tick,
        0,
        0,
        "state_transition",
        None,
        None,
        {"cause": cause.value if cause else None, "from": state.app_state.value, "session_index": returned.session_index, "to": returned.app_state.value},
    )
    snapshot = snapshot_of(returned, config)
    return StepResult(returned, (transition, _snapshot_event(snapshot, envelope_tick, 0, 1)), snapshot)


def _reset_session(state: GameState, session_index: int, config: GameConfig) -> GameState:
    return GameState(
        AppState.PLAYING,
        session_index,
        0,
        0,
        0,
        0,
        0,
        _integer(config.cannon.angle_default_deg),
        _integer(config.cannon.next_fire_initial_tick),
        0,
        expand_seed(session_seed(_integer(config.rng.base_seed), session_index)),
        InputState(False, False, False),
        (),
        (),
        SpawnDeadlines(_integer(config.spawn.initial_helicopter_tick), _integer(config.spawn.initial_bomber_tick)),
        DenialCounters.zero(),
        None,
    )


def _expected_address(state: GameState) -> tuple[int, int]:
    if state.app_state is AppState.START:
        return 0, -1
    if state.app_state is AppState.PLAYING:
        return state.session_index, state.tick
    if state.app_state is AppState.GAME_OVER:
        return state.session_index + 1, -1
    raise LifecycleError("LIFECYCLE_ADVANCE_AFTER_EXIT")


_HELD_KINDS = {
    CommandKind.LEFT_DOWN, CommandKind.LEFT_UP, CommandKind.RIGHT_DOWN,
    CommandKind.RIGHT_UP, CommandKind.FIRE_DOWN, CommandKind.FIRE_UP,
}
_EXIT_KINDS = {CommandKind.ESC_DOWN, CommandKind.CLOSE}


def _validate_commands(state: GameState, commands: tuple[TickCommand, ...]) -> None:
    if not isinstance(commands, tuple) or not all(isinstance(command, TickCommand) for command in commands):
        raise CommandError("COMMAND_GROUP_INVALID")
    if state.app_state is AppState.EXIT:
        raise LifecycleError("LIFECYCLE_ADVANCE_AFTER_EXIT")
    session, tick = _expected_address(state)
    if any((command.session_index, command.tick) != (session, tick) for command in commands):
        raise CommandError("COMMAND_ADDRESS_INVALID")
    if tuple(command.ordinal for command in commands) != tuple(range(len(commands))):
        raise CommandError("COMMAND_GROUP_INVALID")
    kinds = tuple(command.kind for command in commands)
    if len(kinds) != len(set(kinds)):
        raise CommandError("COMMAND_GROUP_INVALID")
    if state.app_state in (AppState.START, AppState.GAME_OVER):
        if len(commands) != 1 or kinds[0] not in ({CommandKind.ENTER_DOWN} | _EXIT_KINDS):
            raise CommandError("COMMAND_GROUP_INVALID")
        return
    exits = [kind for kind in kinds if kind in _EXIT_KINDS]
    if exits:
        if len(kinds) != 1:
            raise CommandError("COMMAND_GROUP_INVALID")
        return
    if any(kind not in _HELD_KINDS for kind in kinds):
        raise CommandError("COMMAND_GROUP_INVALID")
    projected = {"LEFT": state.input_state.left, "RIGHT": state.input_state.right, "FIRE": state.input_state.fire}
    for kind in kinds:
        key, edge = kind.value.split("_", 1)
        pressed = projected[key]
        if edge == "DOWN" and pressed or edge == "UP" and not pressed:
            raise CommandError("COMMAND_GROUP_INVALID")
        projected[key] = edge == "DOWN"


def advance(state: GameState, commands: tuple[TickCommand, ...], config: GameConfig) -> StepResult:
    _validate_commands(state, commands)
    if state.app_state is AppState.START:
        if commands[0].kind in _EXIT_KINDS:
            return _lifecycle_result(state, replace(state, app_state=AppState.EXIT), -1, None, config)
        returned = _reset_session(state, 0, config)
        return _lifecycle_result(state, returned, -1, None, config)
    if state.app_state is AppState.GAME_OVER:
        if commands[0].kind in _EXIT_KINDS:
            return _lifecycle_result(state, replace(state, app_state=AppState.EXIT), -1, None, config)
        returned = _reset_session(state, state.session_index + 1, config)
        return _lifecycle_result(state, returned, -1, None, config)
    if commands and commands[0].kind in _EXIT_KINDS:
        return _lifecycle_result(state, replace(state, app_state=AppState.EXIT), state.tick, None, config)
    return _advance_playing(state, commands, config)


def _count(entities: list[object], kind: type) -> int:
    return sum(isinstance(entity, kind) for entity in entities)


def _cap_reason(entities: list[object], kind: type, config: GameConfig) -> ReleaseOutcome | None:
    if len(entities) >= _integer(getattr(config.entity_caps, "global")):
        return ReleaseOutcome.GLOBAL_CAP
    names = {Projectile: "projectile", Helicopter: "helicopter", Parachutist: "parachutist", Bomber: "bomber", Bomb: "bomb"}
    if _count(entities, kind) >= _integer(getattr(config.entity_caps, names[kind])):
        return ReleaseOutcome.SUBTYPE_CAP
    return None


def _increment_denial(counters: DenialCounters, kind: type, reason: ReleaseOutcome) -> DenialCounters:
    if reason is ReleaseOutcome.GLOBAL_CAP:
        return replace(counters, global_cap_denied=counters.global_cap_denied + 1)
    names = {Projectile: "projectile_subtype_denied", Helicopter: "helicopter_subtype_denied", Parachutist: "parachutist_subtype_denied", Bomber: "bomber_subtype_denied", Bomb: "bomb_subtype_denied"}
    name = names[kind]
    return replace(counters, **{name: getattr(counters, name) + 1})


def _rect(entity: object, config: GameConfig, *, canopy: bool = False) -> RectQ:
    if isinstance(entity, Helicopter):
        return RectQ.centered(entity.pos.x_q, entity.pos.y_q, _integer(config.geometry.helicopter_half_w_q), _integer(config.geometry.helicopter_half_h_q))
    if isinstance(entity, Parachutist):
        if canopy:
            return RectQ.centered(entity.pos.x_q, entity.pos.y_q + _integer(config.geometry.canopy_offset_y_q), _integer(config.geometry.canopy_half_w_q), _integer(config.geometry.canopy_half_h_q))
        return RectQ.centered(entity.pos.x_q, entity.pos.y_q, _integer(config.geometry.body_half_w_q), _integer(config.geometry.body_half_h_q))
    if isinstance(entity, Bomber):
        return RectQ.centered(entity.pos.x_q, entity.pos.y_q, _integer(config.geometry.bomber_half_w_q), _integer(config.geometry.bomber_half_h_q))
    raise TypeError("entity has no rectangle")


def _circle(entity: object, config: GameConfig) -> CircleQ:
    radius = _integer(config.geometry.projectile_radius_q) if isinstance(entity, Projectile) else _integer(config.geometry.bomb_radius_q)
    return CircleQ(entity.pos.x_q, entity.pos.y_q, radius)


def _collides(projectile: Projectile, target: object, config: GameConfig, canopy: bool = False) -> bool:
    if isinstance(target, Bomb):
        return circle_circle_overlap(_circle(projectile, config), _circle(target, config))
    return circle_rect_overlap(_circle(projectile, config), _rect(target, config, canopy=canopy))


def _advance_playing(state: GameState, commands: tuple[TickCommand, ...], config: GameConfig) -> StepResult:
    tick = state.tick
    entities: list[object] = list(state.entities)
    pending = list(state.pending_releases)
    counters = state.denial_counters
    events: list[GameEvent] = []
    ordinal = 0

    def emit(phase: int, event_type: str, entity_seq: int | None, target_seq: int | None, payload: dict[str, object]) -> None:
        nonlocal ordinal
        events.append(_event(tick, phase, ordinal, event_type, entity_seq, target_seq, payload))
        ordinal += 1

    # Phase 1 — input, rotation, fire.
    left, right, fire = state.input_state.left, state.input_state.right, state.input_state.fire
    for command in commands:
        key, edge = command.kind.value.split("_", 1)
        pressed = edge == "DOWN"
        if key == "LEFT": left = pressed
        elif key == "RIGHT": right = pressed
        else: fire = pressed
        emit(1, "input_changed", None, None, {"key": key, "pressed": pressed, "session_index": state.session_index})
    angle = state.cannon_angle_deg
    if left != right:
        angle += -_integer(config.cannon.rotation_deg_per_tick) if left else _integer(config.cannon.rotation_deg_per_tick)
        angle = max(_integer(config.cannon.angle_min_deg), min(_integer(config.cannon.angle_max_deg), angle))
    next_entity_seq = state.next_entity_seq
    next_fire_tick = state.next_fire_tick
    if fire and tick >= next_fire_tick:
        reason = _cap_reason(entities, Projectile, config)
        if reason:
            counters = _increment_denial(counters, Projectile, reason)
            emit(1, "spawn_denied", None, None, {"kind": "PROJECTILE", "reason": reason.value, "retry_tick": None, "session_index": state.session_index})
        else:
            from .config import load_directions
            component = load_directions()[angle]
            pivot = VecQ(_integer(config.cannon.pivot_x_q), _integer(config.cannon.pivot_y_q))
            origin = VecQ(pivot.x_q + q30_multiply(_integer(config.cannon.projectile_origin_q), component[0]), pivot.y_q + q30_multiply(_integer(config.cannon.projectile_origin_q), component[1]))
            velocity = VecQ(q30_multiply(_integer(config.projectile.speed_q_per_tick), component[0]), q30_multiply(_integer(config.projectile.speed_q_per_tick), component[1]))
            projectile = Projectile(next_entity_seq, origin, velocity, 0)
            next_entity_seq += 1
            entities.append(projectile)
            emit(1, "projectile_spawned", projectile.seq, None, {"pos": [origin.x_q, origin.y_q], "session_index": state.session_index, "vel": [velocity.x_q, velocity.y_q]})
            next_fire_tick = tick + _integer(config.projectile.cooldown_ticks)

    # Phase 2 — committed difficulty and ages.
    difficulty = min(_integer(config.difficulty.max_level), tick // _integer(config.difficulty.ticks_per_level))
    if difficulty != state.difficulty:
        emit(2, "difficulty_changed", None, None, {"from": state.difficulty, "session_index": state.session_index, "to": difficulty})
    entities = [replace(entity, age_ticks=entity.age_ticks + 1) for entity in entities]
    rng = Pcg32(state.rng_state)
    helicopter_deadline = state.spawn_deadlines.helicopter_tick
    bomber_deadline = state.spawn_deadlines.bomber_tick

    # Phase 3 — scheduled aircraft, then pending releases.
    if tick >= helicopter_deadline:
        reason = _cap_reason(entities, Helicopter, config)
        if reason:
            counters = _increment_denial(counters, Helicopter, reason)
            helicopter_deadline = tick + _integer(config.spawn.denied_aircraft_retry_ticks)
            emit(3, "spawn_denied", None, None, {"kind": "HELICOPTER", "reason": reason.value, "retry_tick": helicopter_deadline, "session_index": state.session_index})
        else:
            low, high = config.spawn.helicopter_interval_ticks[difficulty]
            rng, interval, _ = rng.inclusive(_integer(low), _integer(high))
            rng, direction_raw, _ = rng.inclusive(0, 1)
            rng, lane_index, _ = rng.inclusive(0, 2)
            drop_low, drop_high = config.spawn.helicopter_drop_x_px
            rng, drop_x_px, _ = rng.inclusive(_integer(drop_low), _integer(drop_high))
            rng, bernoulli, _ = rng.inclusive(0, _integer(config.spawn.helicopter_drop_denominator) - 1)
            direction = Direction.LEFT_TO_RIGHT if direction_raw == 0 else Direction.RIGHT_TO_LEFT
            speed = _integer(config.spawn.helicopter_speed_q_per_tick[difficulty]) * (1 if direction is Direction.LEFT_TO_RIGHT else -1)
            x_q = _integer(config.spawn.helicopter_spawn_x_ltr_q if direction is Direction.LEFT_TO_RIGHT else config.spawn.helicopter_spawn_x_rtl_q)
            lane_y = _integer(config.spawn.helicopter_lanes_y_q[lane_index])
            release = Armed(drop_x_px << 16) if bernoulli < _integer(config.spawn.helicopter_drop_numerator[difficulty]) else NoOpportunity()
            entity = Helicopter(next_entity_seq, VecQ(x_q, lane_y), VecQ(speed, 0), 0, direction, lane_y, release)
            next_entity_seq += 1
            entities.append(entity)
            helicopter_deadline = tick + interval
            emit(3, "aircraft_spawned", entity.seq, None, {"direction": direction.value, "kind": "HELICOPTER", "pos": [x_q, lane_y], "session_index": state.session_index, "vel": [speed, 0]})
    if tick >= bomber_deadline:
        reason = _cap_reason(entities, Bomber, config)
        if reason:
            counters = _increment_denial(counters, Bomber, reason)
            bomber_deadline = tick + _integer(config.spawn.denied_aircraft_retry_ticks)
            emit(3, "spawn_denied", None, None, {"kind": "BOMBER", "reason": reason.value, "retry_tick": bomber_deadline, "session_index": state.session_index})
        else:
            low, high = config.spawn.bomber_interval_ticks[difficulty]
            rng, interval, _ = rng.inclusive(_integer(low), _integer(high))
            rng, direction_raw, _ = rng.inclusive(0, 1)
            direction = Direction.LEFT_TO_RIGHT if direction_raw == 0 else Direction.RIGHT_TO_LEFT
            speed = _integer(config.spawn.bomber_speed_q_per_tick[difficulty]) * (1 if direction is Direction.LEFT_TO_RIGHT else -1)
            x_q = _integer(config.spawn.bomber_spawn_x_ltr_q if direction is Direction.LEFT_TO_RIGHT else config.spawn.bomber_spawn_x_rtl_q)
            y_q = _integer(config.spawn.bomber_y_q)
            entity = Bomber(next_entity_seq, VecQ(x_q, y_q), VecQ(speed, 0), 0, direction, Armed(_integer(config.spawn.bomber_corridor_x_q[0])))
            next_entity_seq += 1
            entities.append(entity)
            bomber_deadline = tick + interval
            emit(3, "aircraft_spawned", entity.seq, None, {"direction": direction.value, "kind": "BOMBER", "pos": [x_q, y_q], "session_index": state.session_index, "vel": [speed, 0]})

    remaining_pending: list[PendingRelease] = []
    for item in sorted(pending, key=lambda value: (value.attempt_tick, value.parent_seq, value.child_kind.value)):
        if item.attempt_tick != tick:
            remaining_pending.append(item)
            continue
        child_type = Parachutist if item.child_kind is ChildKind.PARACHUTIST else Bomb
        reason = _cap_reason(entities, child_type, config)
        if reason:
            counters = _increment_denial(counters, child_type, reason)
            emit(3, "child_release_denied", None, None, {"attempt_tick": tick, "child_type": item.child_kind.value.lower(), "parent_seq": item.parent_seq, "reason": reason.value.lower(), "session_index": state.session_index})
            outcome = reason
        else:
            if child_type is Parachutist:
                velocity = VecQ(item.child_vel_x_q, _integer(config.spawn.body_free_fall_q_per_tick))
            else:
                velocity = VecQ(item.child_vel_x_q, 0)
            child = Parachutist(next_entity_seq, VecQ(item.trigger_x_q, item.trigger_y_q), velocity, 0, BodyState.FREE_FALL) if child_type is Parachutist else Bomb(next_entity_seq, VecQ(item.trigger_x_q, item.trigger_y_q), velocity, 0)
            next_entity_seq += 1
            entities.append(child)
            emit(3, "child_spawned", child.seq, item.parent_seq, {"kind": item.child_kind.value, "pos": [child.pos.x_q, child.pos.y_q], "session_index": state.session_index, "vel": [child.vel.x_q, child.vel.y_q]})
            outcome = ReleaseOutcome.ADMITTED
        entities = [replace(entity, release_status=Spent(item.child_kind, outcome)) if getattr(entity, "seq", -1) == item.parent_seq and isinstance(entity, (Helicopter, Bomber)) else entity for entity in entities]
    pending = remaining_pending

    # Phase 4 — movement, triggers, canopy opening.
    previous_positions = {entity.seq: entity.pos for entity in entities}
    moved: list[object] = []
    for entity in sorted(entities, key=lambda value: value.seq):
        new_pos = VecQ(entity.pos.x_q + entity.vel.x_q, entity.pos.y_q + entity.vel.y_q)
        new_vel = entity.vel
        if isinstance(entity, Bomb):
            new_vel = VecQ(entity.vel.x_q, entity.vel.y_q + _integer(config.spawn.bomb_accel_q_per_tick2))
        entity = replace(entity, pos=new_pos, vel=new_vel)
        if isinstance(entity, Helicopter) and isinstance(entity.release_status, Armed) and directed_crosses_x(previous_positions[entity.seq].x_q, new_pos.x_q, entity.release_status.trigger_x_q):
            release = Triggered(ChildKind.PARACHUTIST, new_pos.x_q, new_pos.y_q, tick + 1)
            entity = replace(entity, release_status=release)
            pending.append(PendingRelease(entity.seq, ChildKind.PARACHUTIST, 0, release.trigger_x_q, release.trigger_y_q, release.attempt_tick))
            emit(4, "release_triggered", entity.seq, None, {"attempt_tick": tick + 1, "child_type": "PARACHUTIST", "session_index": state.session_index, "trigger_pos": [release.trigger_x_q, release.trigger_y_q]})
        elif isinstance(entity, Bomber) and isinstance(entity.release_status, Armed):
            corridor_low, corridor_high = config.spawn.bomber_corridor_x_q
            if segment_intersects_x_corridor(previous_positions[entity.seq].x_q, new_pos.x_q, _integer(corridor_low), _integer(corridor_high)):
                release = Triggered(ChildKind.BOMB, new_pos.x_q, new_pos.y_q, tick + 1)
                entity = replace(entity, release_status=release)
                pending.append(PendingRelease(entity.seq, ChildKind.BOMB, entity.vel.x_q, release.trigger_x_q, release.trigger_y_q, release.attempt_tick))
                emit(4, "release_triggered", entity.seq, None, {"attempt_tick": tick + 1, "child_type": "BOMB", "session_index": state.session_index, "trigger_pos": [release.trigger_x_q, release.trigger_y_q]})
        if isinstance(entity, Parachutist) and entity.body_state is BodyState.FREE_FALL and new_pos.y_q >= _integer(config.spawn.canopy_open_y_q):
            old = entity.body_state
            entity = replace(entity, body_state=BodyState.CANOPY_DESCENT, vel=VecQ(entity.vel.x_q, _integer(config.spawn.canopy_descent_q_per_tick)))
            emit(4, "body_state_changed", entity.seq, None, {"from": old.value, "reason": "CANOPY_OPEN", "session_index": state.session_index, "to": entity.body_state.value})
        moved.append(entity)
    entities = moved

    # Phase 5 — projectile collisions.
    removed: set[int] = set()
    score = state.score
    for projectile in sorted((entity for entity in entities if isinstance(entity, Projectile)), key=lambda value: value.seq):
        if projectile.seq in removed:
            continue
        candidates: list[tuple[int, int, object, bool, str, int]] = []
        for target in entities:
            if target.seq in removed or target.seq == projectile.seq:
                continue
            if isinstance(target, Bomb) and _collides(projectile, target, config): candidates.append((0, target.seq, target, False, "BOMB", 50))
            elif isinstance(target, Parachutist):
                if target.body_state is BodyState.CANOPY_DESCENT and _collides(projectile, target, config, canopy=True): candidates.append((1, target.seq, target, True, "CANOPY", 10))
                if _collides(projectile, target, config): candidates.append((2, target.seq, target, False, "BODY", 25))
            elif isinstance(target, Helicopter) and _collides(projectile, target, config): candidates.append((3, target.seq, target, False, "HELICOPTER", 100))
            elif isinstance(target, Bomber) and _collides(projectile, target, config): candidates.append((4, target.seq, target, False, "BOMBER", 250))
        if not candidates:
            continue
        _, _, target, canopy_hit, component, delta = min(candidates, key=lambda value: (value[0], value[1]))
        removed.add(projectile.seq)
        if canopy_hit:
            for index, current in enumerate(entities):
                if current.seq == target.seq:
                    changed = replace(current, body_state=BodyState.UNCONTROLLED_FALL, vel=VecQ(current.vel.x_q, _integer(config.spawn.uncontrolled_fall_q_per_tick)))
                    entities[index] = changed
                    target = changed
                    break
            emit(5, "body_state_changed", target.seq, projectile.seq, {"from": "CANOPY_DESCENT", "reason": "CANOPY_HIT", "session_index": state.session_index, "to": "UNCONTROLLED_FALL"})
        else:
            removed.add(target.seq)
        emit(5, "hit_resolved", projectile.seq, target.seq, {"score_delta": delta, "session_index": state.session_index, "target_component": component})
        old_score = score
        score += delta
        emit(5, "score_changed", None, None, {"delta": delta, "from": old_score, "session_index": state.session_index, "to": score})

    # Phase 6 — bomb/cannon.
    bomb_terminal = False
    cannon = RectQ.centered(
        _integer(config.cannon.pivot_x_q),
        _integer(config.cannon.pivot_y_q) + _integer(config.geometry.cannon_offset_y_q),
        _integer(config.geometry.cannon_half_w_q),
        _integer(config.geometry.cannon_half_h_q),
    )
    for bomb in sorted((entity for entity in entities if isinstance(entity, Bomb) and entity.seq not in removed), key=lambda value: value.seq):
        if circle_rect_overlap(_circle(bomb, config), cannon):
            removed.add(bomb.seq)
            bomb_terminal = True
            emit(6, "cannon_hit", bomb.seq, None, {"session_index": state.session_index})

    # Phase 7 — bodies then bombs crossing ground.
    left_count, right_count = state.left_count, state.right_count
    ground = _integer(config.geometry.ground_y_q)
    body_half = _integer(config.geometry.body_half_h_q)
    bomb_radius = _integer(config.geometry.bomb_radius_q)
    for body in sorted((entity for entity in entities if isinstance(entity, Parachutist) and entity.seq not in removed), key=lambda value: value.seq):
        previous = previous_positions[body.seq].y_q + body_half
        current = body.pos.y_q + body_half
        if crosses_horizontal_line(previous, current, ground):
            removed.add(body.seq)
            if body.body_state is BodyState.CANOPY_DESCENT:
                side = "LEFT" if body.pos.x_q < _integer(config.geometry.centerline_x_q) else "RIGHT"
                if side == "LEFT": old_count, left_count = left_count, left_count + 1
                else: old_count, right_count = right_count, right_count + 1
                emit(7, "landing", body.seq, None, {"from_count": old_count, "session_index": state.session_index, "side": side, "to_count": left_count if side == "LEFT" else right_count})
            else:
                emit(7, "ground_impact", body.seq, None, {"kind": "PARACHUTIST", "session_index": state.session_index, "state": body.body_state.value})
    for bomb in sorted((entity for entity in entities if isinstance(entity, Bomb) and entity.seq not in removed), key=lambda value: value.seq):
        if crosses_horizontal_line(previous_positions[bomb.seq].y_q + bomb_radius, bomb.pos.y_q + bomb_radius, ground):
            removed.add(bomb.seq)
            emit(7, "ground_impact", bomb.seq, None, {"kind": "BOMB", "session_index": state.session_index, "state": None})

    # Phase 8 — removals and deterministic culling.
    survivors: list[object] = []
    width_q = _integer(config.viewport.width_px) << 16
    height_q = _integer(config.viewport.height_px) << 16
    for entity in sorted(entities, key=lambda value: value.seq):
        if entity.seq in removed:
            continue
        reason: str | None = None
        if isinstance(entity, Projectile):
            circle = _circle(entity, config)
            bounds = RectQ(circle.x_q - circle.radius_q, circle.x_q + circle.radius_q, circle.y_q - circle.radius_q, circle.y_q + circle.radius_q)
            if entity.age_ticks >= _integer(config.projectile.lifetime_ticks): reason = "LIFETIME"
            elif fully_outside_viewport(bounds, width_q, height_q): reason = "BOUNDS"
        elif isinstance(entity, (Helicopter, Bomber, Parachutist)):
            if fully_outside_viewport(_rect(entity, config), width_q, height_q): reason = "BOUNDS"
        elif isinstance(entity, Bomb):
            circle = _circle(entity, config)
            bounds = RectQ(circle.x_q - circle.radius_q, circle.x_q + circle.radius_q, circle.y_q - circle.radius_q, circle.y_q + circle.radius_q)
            if fully_outside_viewport(bounds, width_q, height_q): reason = "BOUNDS"
        if reason:
            emit(8, "entity_culled", entity.seq, None, {"kind": type(entity).__name__.upper(), "reason": reason, "session_index": state.session_index})
        else:
            survivors.append(entity)

    # Phase 9 — terminal selection and transition.
    terminal: TerminalCause | None = None
    threshold = _integer(config.terminal.side_threshold)
    if bomb_terminal: terminal = TerminalCause.BOMB
    elif left_count >= threshold: terminal = TerminalCause.LEFT_OVERRUN
    elif right_count >= threshold: terminal = TerminalCause.RIGHT_OVERRUN
    app_state = AppState.GAME_OVER if terminal else AppState.PLAYING
    if terminal:
        emit(9, "terminal_selected", None, None, {"cause": terminal.value, "left_count": left_count, "right_count": right_count, "session_index": state.session_index})
        emit(9, "state_transition", None, None, {"cause": terminal.value, "from": "PLAYING", "session_index": state.session_index, "to": "GAME_OVER"})

    pending.sort(key=lambda value: (value.attempt_tick, value.parent_seq, value.child_kind.value))
    returned = GameState(
        app_state, state.session_index, tick + 1, difficulty, score, left_count, right_count,
        angle, next_fire_tick, next_entity_seq, rng.state, InputState(left, right, fire),
        tuple(survivors), tuple(pending), SpawnDeadlines(helicopter_deadline, bomber_deadline),
        counters, terminal,
    )
    _assert_caps(returned, config)
    snapshot = snapshot_of(returned, config)
    events.append(_snapshot_event(snapshot, tick, 10, ordinal))
    return StepResult(returned, tuple(events), snapshot)


def _assert_caps(state: GameState, config: GameConfig) -> None:
    if len(state.entities) > _integer(getattr(config.entity_caps, "global")):
        raise InvariantError("global entity cap exceeded")
    for kind, name in ((Projectile, "projectile"), (Helicopter, "helicopter"), (Parachutist, "parachutist"), (Bomber, "bomber"), (Bomb, "bomb")):
        if sum(isinstance(entity, kind) for entity in state.entities) > _integer(getattr(config.entity_caps, name)):
            raise InvariantError("subtype entity cap exceeded")
