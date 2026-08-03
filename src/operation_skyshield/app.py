"""Interactive Pygame adapter and fixed-step accumulator loop."""

from __future__ import annotations

import hashlib
import time
from collections import deque
from dataclasses import dataclass
from typing import Callable, Iterable

from .config import GameConfig
from .events import encode_event
from .input_pygame import LiveClock, LiveInput, UNITS_PER_TICK
from .model import AppState, Bomb, Bomber, EventLink, GameEvent, GameState, Helicopter, Parachutist, Projectile
from .simulation import advance, initial_state


@dataclass(frozen=True, slots=True)
class AppResult:
    status: int
    state: GameState
    rendered_frames: int
    gameplay_digest: str
    event_count: int
    live_clock: LiveClock
    playing_calls: int
    first_event_link: EventLink | None
    last_event_link: EventLink | None
    peak_counts: tuple[tuple[str, int], ...]
    culls: tuple[tuple[str, int], ...]
    child_release_denied_totals: tuple[tuple[str, int], ...]
    raw_elapsed_ns: int


class BackpressureTimeoutError(OSError):
    """The interactive gameplay sink made no progress for its fixed deadline."""


class InteractiveEventQueue:
    """A bounded, ordered synchronous queue around the interactive event sink."""

    def __init__(
        self,
        sink: Callable[[bytes], int | None],
        *,
        now_ns: Callable[[], int] = time.monotonic_ns,
        capacity: int = 1024,
        timeout_ns: int = 2_000_000_000,
    ) -> None:
        if capacity < 1 or timeout_ns < 1:
            raise ValueError("queue bounds must be positive")
        self._sink = sink
        self._now_ns = now_ns
        self._capacity = capacity
        self._timeout_ns = timeout_ns
        self._items: deque[bytes] = deque()
        self._last_progress_ns = now_ns()

    def enqueue(self, raw: bytes) -> None:
        if len(self._items) >= self._capacity:
            self.drain()
        if len(self._items) >= self._capacity:
            self._check_timeout()
            raise BackpressureTimeoutError("interactive queue is full")
        self._items.append(raw)
        self.drain()

    def _check_timeout(self) -> None:
        if self._items and self._now_ns() - self._last_progress_ns >= self._timeout_ns:
            raise BackpressureTimeoutError("interactive output made no progress")

    def drain(self) -> None:
        while self._items:
            raw = self._items[0]
            written = self._sink(raw)
            if written is None or written == len(raw):
                self._items.popleft()
                self._last_progress_ns = self._now_ns()
                continue
            if written == 0:
                self._check_timeout()
                return
            raise OSError("short interactive gameplay write")

    def close(self) -> None:
        self.drain()
        if self._items:
            self._check_timeout()
            raise BackpressureTimeoutError("interactive output did not drain")


def run_app(
    config: GameConfig,
    *,
    event_source: Callable[[], list[object]] | None = None,
    max_frames: int | None = None,
    event_sink: Callable[[bytes], int | None] | None = None,
) -> AppResult:
    import pygame

    pygame.init()
    surface = pygame.display.set_mode((800, 600), 0)
    pygame.display.set_caption("Operation Skyshield")
    from .render import Renderer

    renderer = Renderer(pygame, surface, config)
    source = event_source or pygame.event.get
    frame_limiter = pygame.time.Clock()
    state = initial_state(config)
    live_input = LiveInput()
    now = time.monotonic_ns()
    live_clock = LiveClock.started(now)
    digest = hashlib.sha256()
    event_count = 0
    rendered_frames = 0
    playing_calls = 0
    first_link: EventLink | None = None
    last_link: EventLink | None = None
    peak = {"bomb": 0, "bomber": 0, "helicopter": 0, "parachutist": 0, "projectile": 0, "total": 0}
    culls = {"bomb": 0, "bomber": 0, "helicopter": 0, "parachutist": 0, "projectile": 0, "total": 0}
    child_denials = {"bomb_global_cap": 0, "bomb_subtype_cap": 0, "parachutist_global_cap": 0, "parachutist_subtype_cap": 0}
    started_ns = now
    event_queue = InteractiveEventQueue(event_sink) if event_sink is not None else None

    def publish(events: Iterable[GameEvent]) -> None:
        nonlocal event_count, first_link, last_link
        for event in events:
            raw = encode_event(event)
            digest.update(raw)
            payload = dict(event.payload.items)
            event_session = payload.get("session_index", state.session_index)
            if isinstance(event_session, bool) or not isinstance(event_session, int):
                event_session = state.session_index
            link = EventLink(event_session, event.tick, event.phase, event.ordinal, event.type, event.entity_seq, event.target_seq, hashlib.sha256(raw).hexdigest())
            if first_link is None:
                first_link = link
            last_link = link
            if event.type == "entity_culled":
                key = str(payload["kind"]).lower()
                culls[key] += 1
                culls["total"] += 1
            elif event.type == "child_release_denied":
                child_denials[f"{payload['child_type']}_{payload['reason']}"] += 1
            event_count += 1
            if event_queue is not None:
                event_queue.enqueue(raw)

    try:
        while state.app_state is not AppState.EXIT:
            transition_poll_ns = time.monotonic_ns()
            if state.app_state is AppState.PLAYING:
                live_clock = live_clock.accept(transition_poll_ns, int(config.timing.frame_clamp_ns))
                capture_units = live_clock.accepted_elapsed_units
            else:
                capture_units = 0
            observed = list(source())
            live_input.observe(pygame, state, observed, capture_units)

            if state.app_state in (AppState.START, AppState.GAME_OVER):
                session = 0 if state.app_state is AppState.START else state.session_index + 1
                commands = live_input.consume(session, -1)
                if commands:
                    result = advance(state, commands, config)
                    publish(result.events)
                    state = result.state
                    if state.app_state is AppState.PLAYING:
                        live_clock = live_clock.rebase(transition_poll_ns)
                        live_input.clear_session()
                    elif state.app_state is AppState.EXIT:
                        live_input.clear_session()
            else:
                pending_now = live_input.buffer.get((state.session_index, state.tick), [])
                if any(kind.value in ("ESC_DOWN", "CLOSE") for kind in pending_now):
                    result = advance(state, live_input.consume(state.session_index, state.tick), config)
                    publish(result.events)
                    state = result.state
                    playing_calls += 1
                    live_input.clear_session()
                while state.app_state is AppState.PLAYING and live_clock.accumulator_units >= UNITS_PER_TICK:
                    commands = live_input.consume(state.session_index, state.tick)
                    result = advance(state, commands, config)
                    publish(result.events)
                    state = result.state
                    playing_calls += 1
                    live_clock = live_clock.consume_tick()
                    if state.app_state is not AppState.PLAYING:
                        live_input.clear_session()
                        break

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

            renderer.draw(state, diagnostic=live_input.diagnostic)
            if event_queue is not None:
                event_queue.drain()
            pygame.display.flip()
            rendered_frames += 1
            if max_frames is not None and rendered_frames >= max_frames:
                break
            frame_limiter.tick(int(config.timing.render_fps_cap))
    finally:
        pygame.quit()
    if event_queue is not None:
        event_queue.close()
    return AppResult(
        0, state, rendered_frames, digest.hexdigest(), event_count, live_clock, playing_calls,
        first_link, last_link, tuple(sorted(peak.items())), tuple(sorted(culls.items())),
        tuple(sorted(child_denials.items())), max(0, time.monotonic_ns() - started_ns),
    )
