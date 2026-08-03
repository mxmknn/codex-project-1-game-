"""Standard-library-only diagnostics, summaries, and sanitized errors."""

from __future__ import annotations

import json
import hashlib
from collections import OrderedDict
from dataclasses import dataclass

from .config import (
    DIRECTION_DIGEST,
    FIXTURE_MANIFEST_DIGEST,
    GameConfig,
    SCHEMA_DIGESTS,
)
from .headless import HeadlessResult
from .model import Bomb, Bomber, CandidateIdentity, EventLink, Helicopter, Parachutist, Projectile
from .rng import ALGORITHM_ID, session_seed


EXCEPTION_CLASSES = frozenset({"CLI_ERROR", "CONFIG_ERROR", "TRACE_ERROR", "LIFECYCLE_ERROR", "SCHEMA_ERROR", "CANDIDATE_ERROR", "OUTPUT_ERROR", "INVARIANT_ERROR", "INTERNAL_ERROR"})
STAGES = frozenset({"CLI_PARSE", "PATH_VALIDATE", "RESOURCE_VALIDATE", "TRACE_VALIDATE", "INITIALIZE", "SIMULATE", "GAMEPLAY_WRITE", "DIAGNOSTIC_WRITE", "FINALIZE"})
ERROR_CODES = frozenset({
    "CLI_UNKNOWN_OPTION", "CLI_POSITIONAL_TOKEN", "CLI_MISSING_VALUE", "CLI_DUPLICATE_OPTION", "CLI_MODE_CONFLICT", "CLI_HELP_NOT_STANDALONE", "CLI_VERSION_NOT_STANDALONE", "CLI_HEADLESS_REQUIRES_TRACE", "CLI_HEADLESS_REQUIRES_TICKS", "CLI_INTERACTIVE_FORBIDS_TRACE", "CLI_INTERACTIVE_FORBIDS_TICKS", "CLI_TICKS_INVALID", "CLI_PATH_INVALID", "CLI_OUTPUT_STDOUT_CONFLICT", "CLI_OVERWRITE_WITHOUT_FILE", "PATH_INPUT_NOT_REGULAR", "PATH_OUTPUT_PARENT_INVALID", "PATH_OUTPUT_TYPE_INVALID", "PATH_COLLISION", "PATH_TARGET_EXISTS", "RESOURCE_TOO_LARGE", "RESOURCE_UTF8_INVALID", "RESOURCE_NONCANONICAL", "SCHEMA_VALIDATION_FAILED", "RESOURCE_DIGEST_MISMATCH", "MANIFEST_INVALID", "CANDIDATE_IDENTITY_MISMATCH", "TRACE_BOM", "TRACE_CRLF", "TRACE_BLANK_LINE", "TRACE_UTF8_INVALID", "TRACE_JSON_INVALID", "TRACE_DUPLICATE_KEY", "TRACE_NONCANONICAL_JSON", "TRACE_HEADER_MISSING", "TRACE_HEADER_DUPLICATE", "TRACE_RECORD_SHAPE", "TRACE_UNKNOWN_KIND", "TRACE_ORDER", "TRACE_DUPLICATE_RECORD", "TRACE_ORDINAL_GAP", "TRACE_SESSION_GAP", "TRACE_SESSION_COUNT_MISMATCH", "TRACE_HELD_REPEAT_DOWN", "TRACE_HELD_ORPHAN_UP", "TRACE_HELD_CONFLICT", "TRACE_LIFECYCLE_MIX", "TRACE_COMMAND_AFTER_EXIT", "TRACE_TICK_BUDGET", "TRACE_SIZE_LIMIT", "LIFECYCLE_UNREACHABLE_COMMAND", "LIFECYCLE_ADVANCE_AFTER_EXIT", "COMMAND_ADDRESS_INVALID", "COMMAND_GROUP_INVALID", "OUTPUT_OPEN_FAILED", "OUTPUT_WRITE_FAILED", "OUTPUT_FLUSH_FAILED", "OUTPUT_FSYNC_FAILED", "OUTPUT_REPLACE_FAILED", "OUTPUT_BROKEN_PIPE_EMPTY", "OUTPUT_BACKPRESSURE_TIMEOUT", "INVARIANT_BROKEN", "INTERNAL_UNEXPECTED",
})


@dataclass(frozen=True, slots=True)
class SanitizedError:
    error_code: str
    exception_class: str
    record_index: int | None
    stage: str
    tick: int | None

    def __post_init__(self) -> None:
        if self.error_code not in ERROR_CODES or self.exception_class not in EXCEPTION_CLASSES or self.stage not in STAGES:
            raise ValueError("sanitized error contains an unknown enum")
        if self.record_index is not None and (isinstance(self.record_index, bool) or not isinstance(self.record_index, int) or self.record_index < 1):
            raise TypeError("record_index must be a positive integer or None")
        if self.tick is not None and (isinstance(self.tick, bool) or not isinstance(self.tick, int) or self.tick < -1):
            raise TypeError("tick must be an integer or None")


def encode_error(error: SanitizedError) -> bytes:
    value = OrderedDict((
        ("error_code", error.error_code),
        ("exception_class", error.exception_class),
        ("record_index", error.record_index),
        ("stage", error.stage),
        ("tick", error.tick),
    ))
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


@dataclass(frozen=True, slots=True)
class DiagnosticProjection:
    mode: str
    base_seed: int
    session_index: int
    effective_session_seed: int | None
    prng_id: str
    config_digest: str
    direction_digest: str
    event_schema_digest: str
    build_digest: str
    build_revision: str
    acceptance_manifest_id: str
    current_tick: int
    simulation_time_units: int
    difficulty: int
    spawn_deadlines: tuple[tuple[str, int], ...]
    pending_release_count: int
    score: int
    left_count: int
    right_count: int
    last_terminal_cause: str | None
    current_counts: tuple[tuple[str, int], ...]
    peak_counts: tuple[tuple[str, int], ...]
    denial_counters: tuple[tuple[str, int], ...]
    child_release_denied_totals: tuple[tuple[str, int], ...]
    culls: tuple[tuple[str, int], ...]
    error_count: int
    raw_elapsed_ns: int | None
    accepted_elapsed_units: int | None
    clamped_ns: int | None
    clamp_count: int | None
    rendered_frames: int | None
    fps_milli: int | None
    rolling_fps_milli: int | None
    average_fps_milli: int | None
    ordered_event_count: int
    first_event_link: EventLink | None
    last_event_link: EventLink | None
    gameplay_stream_digest: str
    candidate_identity: CandidateIdentity


def _counts_from_state(state: object) -> tuple[tuple[str, int], ...]:
    entities = state.entities
    values = {
        "bomb": sum(isinstance(entity, Bomb) for entity in entities),
        "bomber": sum(isinstance(entity, Bomber) for entity in entities),
        "helicopter": sum(isinstance(entity, Helicopter) for entity in entities),
        "parachutist": sum(isinstance(entity, Parachutist) for entity in entities),
        "projectile": sum(isinstance(entity, Projectile) for entity in entities),
        "total": len(entities),
    }
    return tuple(sorted(values.items()))


def _counts(result: HeadlessResult) -> tuple[tuple[str, int], ...]:
    return _counts_from_state(result.state)


def project_headless(
    result: HeadlessResult,
    *,
    config: GameConfig,
    trace_digest: str,
    build_digest: str = "0" * 64,
    build_revision: str = "uncommitted",
    acceptance_manifest_id: str = "development-unreleased",
) -> DiagnosticProjection:
    state = result.state
    entered = not (state.tick == -1 and state.rng_state == 0)
    identity = CandidateIdentity(
        acceptance_manifest_id,
        build_digest,
        config.digest,
        DIRECTION_DIGEST,
        SCHEMA_DIGESTS["events-v1.json"],
        FIXTURE_MANIFEST_DIGEST,
        ALGORITHM_ID,
        SCHEMA_DIGESTS["snapshot-v1.json"],
        trace_digest,
        SCHEMA_DIGESTS["trace-v1.json"],
    )
    denials = tuple(sorted((name, getattr(state.denial_counters, name)) for name in state.denial_counters.__slots__))
    return DiagnosticProjection(
        "headless", int(config.rng.base_seed), state.session_index,
        session_seed(int(config.rng.base_seed), state.session_index) if entered else None,
        ALGORITHM_ID, config.digest, DIRECTION_DIGEST, SCHEMA_DIGESTS["events-v1.json"],
        build_digest, build_revision, acceptance_manifest_id, state.tick,
        result.playing_calls * 1_000_000_000, state.difficulty,
        (("bomber_tick", state.spawn_deadlines.bomber_tick), ("helicopter_tick", state.spawn_deadlines.helicopter_tick)),
        len(state.pending_releases), state.score, state.left_count, state.right_count,
        state.terminal_cause.value if state.terminal_cause else None, _counts(result), result.peak_counts,
        denials, result.child_release_denied_totals, result.culls, 0,
        None, None, None, None, None, None, None, None,
        result.event_count, result.first_event_link, result.last_event_link,
        result.gameplay_digest, identity,
    )


def project_interactive(
    result: object,
    *,
    config: GameConfig,
    build_digest: str = "0" * 64,
    build_revision: str = "uncommitted",
    acceptance_manifest_id: str = "development-unreleased",
) -> DiagnosticProjection:
    """Project finalized adapter metrics without introducing a Pygame dependency."""

    state = result.state
    entered = not (state.tick == -1 and state.rng_state == 0)
    empty_trace_digest = hashlib.sha256(b"").hexdigest()
    identity = CandidateIdentity(
        acceptance_manifest_id, build_digest, config.digest, DIRECTION_DIGEST,
        SCHEMA_DIGESTS["events-v1.json"], FIXTURE_MANIFEST_DIGEST, ALGORITHM_ID,
        SCHEMA_DIGESTS["snapshot-v1.json"], empty_trace_digest, SCHEMA_DIGESTS["trace-v1.json"],
    )
    denials = tuple(sorted((name, getattr(state.denial_counters, name)) for name in state.denial_counters.__slots__))
    elapsed = max(1, int(result.raw_elapsed_ns))
    fps_milli = int(result.rendered_frames) * 1_000_000_000_000 // elapsed
    return DiagnosticProjection(
        "interactive", int(config.rng.base_seed), state.session_index,
        session_seed(int(config.rng.base_seed), state.session_index) if entered else None,
        ALGORITHM_ID, config.digest, DIRECTION_DIGEST, SCHEMA_DIGESTS["events-v1.json"],
        build_digest, build_revision, acceptance_manifest_id, state.tick,
        int(result.playing_calls) * 1_000_000_000, state.difficulty,
        (("bomber_tick", state.spawn_deadlines.bomber_tick), ("helicopter_tick", state.spawn_deadlines.helicopter_tick)),
        len(state.pending_releases), state.score, state.left_count, state.right_count,
        state.terminal_cause.value if state.terminal_cause else None,
        _counts_from_state(state), result.peak_counts, denials, result.child_release_denied_totals,
        result.culls, 0, int(result.raw_elapsed_ns), int(result.live_clock.accepted_elapsed_units),
        int(result.live_clock.clamped_ns), int(result.live_clock.clamp_count), int(result.rendered_frames),
        fps_milli, fps_milli, fps_milli, int(result.event_count), result.first_event_link,
        result.last_event_link, result.gameplay_digest, identity,
    )


def _event_link(link: EventLink | None) -> object:
    if link is None:
        return None
    values = {
        "entity_seq": link.entity_seq,
        "ordinal": link.ordinal,
        "phase": link.phase,
        "raw_record_sha256": link.raw_record_sha256,
        "session_index": link.session_index,
        "target_seq": link.target_seq,
        "tick": link.tick,
        "type": link.type,
    }
    return OrderedDict((key, values[key]) for key in sorted(values))


def _candidate(identity: CandidateIdentity) -> OrderedDict[str, object]:
    values = {name: getattr(identity, name) for name in identity.__slots__}
    return OrderedDict((key, values[key]) for key in sorted(values))


def encode_summary(projection: DiagnosticProjection) -> bytes:
    linkage = OrderedDict((
        ("first", _event_link(projection.first_event_link)),
        ("last", _event_link(projection.last_event_link)),
        ("order", "emission"),
        ("record_count", projection.ordered_event_count),
        ("source", "gameplay_jsonl"),
        ("stream_sha256", projection.gameplay_stream_digest),
    ))
    value = OrderedDict((
        ("v", 1), ("type", "diagnostic_summary"), ("mode", projection.mode),
        ("base_seed", projection.base_seed), ("session_index", projection.session_index),
        ("effective_session_seed", projection.effective_session_seed), ("prng_id", projection.prng_id),
        ("config_digest", projection.config_digest), ("direction_digest", projection.direction_digest),
        ("event_schema_digest", projection.event_schema_digest), ("build_digest", projection.build_digest),
        ("build_revision", projection.build_revision), ("acceptance_manifest_id", projection.acceptance_manifest_id),
        ("current_tick", projection.current_tick), ("simulation_time_units", projection.simulation_time_units),
        ("difficulty", projection.difficulty), ("spawn_deadlines", OrderedDict(projection.spawn_deadlines)),
        ("pending_release_count", projection.pending_release_count), ("score", projection.score),
        ("left_count", projection.left_count), ("right_count", projection.right_count),
        ("last_terminal_cause", projection.last_terminal_cause), ("current_counts", OrderedDict(projection.current_counts)),
        ("peak_counts", OrderedDict(projection.peak_counts)), ("denial_counters", OrderedDict(projection.denial_counters)),
        ("child_release_denied_totals", OrderedDict(projection.child_release_denied_totals)),
        ("culls", OrderedDict(projection.culls)), ("error_count", projection.error_count),
        ("raw_elapsed_ns", projection.raw_elapsed_ns), ("accepted_elapsed_units", projection.accepted_elapsed_units),
        ("clamped_ns", projection.clamped_ns), ("clamp_count", projection.clamp_count),
        ("rendered_frames", projection.rendered_frames), ("fps_milli", projection.fps_milli),
        ("rolling_fps_milli", projection.rolling_fps_milli), ("average_fps_milli", projection.average_fps_milli),
        ("ordered_event_linkage", linkage), ("candidate_identity", _candidate(projection.candidate_identity)),
    ))
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")
