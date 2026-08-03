"""Pygame event normalization and integer live-clock assignment."""

from __future__ import annotations

from dataclasses import dataclass, field

from .model import AppState, CommandKind, GameState, TickCommand


UNITS_PER_TICK = 1_000_000_000
TICK_HZ = 120
FRAME_CLAMP_NS = 250_000_000


@dataclass(frozen=True, slots=True)
class LiveClock:
    epoch_ns: int
    previous_ns: int
    accepted_elapsed_units: int
    accumulator_units: int
    clamped_ns: int
    clamp_count: int

    @classmethod
    def started(cls, now_ns: int) -> "LiveClock":
        return cls(now_ns, now_ns, 0, 0, 0, 0)

    def accept(self, now_ns: int, frame_clamp_ns: int = FRAME_CLAMP_NS) -> "LiveClock":
        raw = max(0, now_ns - self.previous_ns)
        accepted = min(raw, frame_clamp_ns)
        return LiveClock(
            self.epoch_ns,
            now_ns,
            self.accepted_elapsed_units + accepted * TICK_HZ,
            self.accumulator_units + accepted * TICK_HZ,
            self.clamped_ns + raw - accepted,
            self.clamp_count + int(raw > frame_clamp_ns),
        )

    def consume_tick(self) -> "LiveClock":
        if self.accumulator_units < UNITS_PER_TICK:
            raise ValueError("no complete simulation tick is available")
        return LiveClock(
            self.epoch_ns, self.previous_ns, self.accepted_elapsed_units,
            self.accumulator_units - UNITS_PER_TICK, self.clamped_ns, self.clamp_count,
        )

    def rebase(self, poll_ns: int) -> "LiveClock":
        return LiveClock.started(poll_ns)


def capture_units_to_tick(capture_units: int, current_tick: int) -> int:
    if isinstance(capture_units, bool) or not isinstance(capture_units, int) or capture_units < 0:
        raise TypeError("capture_units must be a nonnegative integer")
    if isinstance(current_tick, bool) or not isinstance(current_tick, int) or current_tick < 0:
        raise TypeError("current_tick must be a nonnegative integer")
    assigned = (capture_units + UNITS_PER_TICK - 1) // UNITS_PER_TICK
    return max(current_tick, assigned)


@dataclass(slots=True)
class LiveInput:
    buffer: dict[tuple[int, int], list[CommandKind]] = field(default_factory=dict)
    left: bool = False
    right: bool = False
    fire: bool = False
    diagnostic: bool = False

    def clear_session(self) -> None:
        self.buffer.clear()
        self.left = self.right = self.fire = False

    def _store(self, session_index: int, tick: int, kinds: list[CommandKind]) -> None:
        if not kinds:
            return
        self.buffer[(session_index, tick)] = kinds

    def observe(self, pygame: object, state: GameState, events: list[object], capture_units: int) -> bool:
        """Normalize one immutable SDL poll. Returns whether F3 changed."""

        diagnostic_changed = False
        lifecycle: list[CommandKind] = []
        held: list[CommandKind] = []
        for event in events:
            event_type = getattr(event, "type", None)
            if event_type == pygame.KEYDOWN and getattr(event, "key", None) == pygame.K_F3 and not getattr(event, "repeat", False):
                self.diagnostic = not self.diagnostic
                diagnostic_changed = True
                continue
            if event_type == pygame.QUIT:
                lifecycle.append(CommandKind.CLOSE)
                continue
            if event_type not in (pygame.KEYDOWN, pygame.KEYUP):
                continue
            if event_type == pygame.KEYDOWN and getattr(event, "repeat", False):
                continue
            key = getattr(event, "key", None)
            down = event_type == pygame.KEYDOWN
            if key == pygame.K_ESCAPE and down:
                lifecycle.append(CommandKind.ESC_DOWN)
            elif key == pygame.K_RETURN and down:
                lifecycle.append(CommandKind.ENTER_DOWN)
            elif key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_SPACE):
                name = "LEFT" if key == pygame.K_LEFT else "RIGHT" if key == pygame.K_RIGHT else "FIRE"
                current = getattr(self, name.lower())
                if current == down:
                    continue
                setattr(self, name.lower(), down)
                held.append(CommandKind[f"{name}_{'DOWN' if down else 'UP'}"])

        if state.app_state in (AppState.START, AppState.GAME_OVER):
            target_session = 0 if state.app_state is AppState.START else state.session_index + 1
            chosen = next((kind for kind in lifecycle if kind in (CommandKind.ENTER_DOWN, CommandKind.ESC_DOWN, CommandKind.CLOSE)), None)
            if chosen is not None:
                self._store(target_session, -1, [chosen])
            return diagnostic_changed
        if state.app_state is AppState.PLAYING:
            exit_kind = next((kind for kind in lifecycle if kind in (CommandKind.ESC_DOWN, CommandKind.CLOSE)), None)
            tick = capture_units_to_tick(capture_units, state.tick)
            if exit_kind is not None:
                self.buffer.pop((state.session_index, tick), None)
                self._store(state.session_index, tick, [exit_kind])
            elif held:
                self.buffer.setdefault((state.session_index, tick), []).extend(held)
        return diagnostic_changed

    def consume(self, session_index: int, tick: int) -> tuple[TickCommand, ...]:
        kinds = self.buffer.pop((session_index, tick), [])
        return tuple(TickCommand(session_index, tick, ordinal, kind) for ordinal, kind in enumerate(kinds))
