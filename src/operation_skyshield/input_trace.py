"""Standard-library-only canonical trace-v1 parser and static validator."""

from __future__ import annotations

import json
import re
from collections import OrderedDict
from dataclasses import dataclass

from .fixed import I64_MAX, require_int
from .model import CommandKind, TickCommand


TRACE_MAX_BYTES = 67_108_864
TRACE_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")


class TraceError(ValueError):
    def __init__(self, code: str, record_index: int) -> None:
        super().__init__(code)
        self.code = code
        self.record_index = record_index


@dataclass(frozen=True, slots=True)
class TraceGroup:
    session_index: int
    tick: int
    commands: tuple[TickCommand, ...]
    first_record_index: int


@dataclass(frozen=True, slots=True)
class ParsedTrace:
    trace_id: str
    session_count: int
    groups: tuple[TraceGroup, ...]
    raw: bytes


def _pairs(pairs: list[tuple[str, object]]) -> OrderedDict[str, object]:
    result: OrderedDict[str, object] = OrderedDict()
    for key, value in pairs:
        if key in result:
            raise TraceError("TRACE_DUPLICATE_KEY", 0)
        result[key] = value
    return result


def _line_number_for_offset(raw: bytes, offset: int) -> int:
    return 1 + raw[:offset].count(b"\n")


def _parse_line(line: bytes, index: int) -> OrderedDict[str, object]:
    try:
        text = line.decode("utf-8", "strict")
    except UnicodeDecodeError as exc:
        raise TraceError("TRACE_UTF8_INVALID", index) from exc
    try:
        value = json.loads(
            text,
            object_pairs_hook=_pairs,
            parse_float=lambda _: (_ for _ in ()).throw(ValueError()),
            parse_constant=lambda _: (_ for _ in ()).throw(ValueError()),
        )
    except TraceError as exc:
        raise TraceError(exc.code, index) from exc
    except (json.JSONDecodeError, ValueError) as exc:
        raise TraceError("TRACE_JSON_INVALID", index) from exc
    if not isinstance(value, OrderedDict):
        raise TraceError("TRACE_RECORD_SHAPE", index)
    canonical = (json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")
    if canonical != line:
        raise TraceError("TRACE_NONCANONICAL_JSON", index)
    return value


def parse_trace_bytes(raw: bytes, *, ticks: int, maximum_bytes: int = TRACE_MAX_BYTES) -> ParsedTrace:
    require_int(ticks, "ticks", minimum=0, maximum=72_000_000)
    require_int(maximum_bytes, "maximum_bytes", minimum=1)
    if len(raw) > maximum_bytes:
        raise TraceError("TRACE_SIZE_LIMIT", 1 + raw[:maximum_bytes].count(b"\n"))
    if raw.startswith(b"\xef\xbb\xbf"):
        raise TraceError("TRACE_BOM", 1)
    cr = raw.find(b"\r")
    if cr >= 0:
        raise TraceError("TRACE_CRLF", _line_number_for_offset(raw, cr))
    if not raw:
        raise TraceError("TRACE_HEADER_MISSING", 1)
    if not raw.endswith(b"\n"):
        raise TraceError("TRACE_NONCANONICAL_JSON", 1 + raw.count(b"\n"))
    physical = raw.splitlines(keepends=True)
    records: list[OrderedDict[str, object]] = []
    for index, line in enumerate(physical, 1):
        if line == b"\n":
            raise TraceError("TRACE_BLANK_LINE", index)
        records.append(_parse_line(line, index))
    header = records[0]
    header_keys = ("v", "type", "trace_id", "session_count")
    if header.get("type") != "trace_header":
        raise TraceError("TRACE_HEADER_MISSING", 1)
    if tuple(header) != header_keys or type(header.get("v")) is not int or header["v"] != 1 or type(header.get("session_count")) is not int or not isinstance(header.get("trace_id"), str):
        raise TraceError("TRACE_RECORD_SHAPE", 1)
    trace_id = header["trace_id"]
    session_count = header["session_count"]
    assert isinstance(trace_id, str) and isinstance(session_count, int)
    if not TRACE_ID.fullmatch(trace_id) or not 0 <= session_count <= 10_000:
        raise TraceError("TRACE_RECORD_SHAPE", 1)

    command_rows: list[tuple[TickCommand, int]] = []
    command_keys = ("v", "type", "session_index", "tick", "ordinal", "kind")
    for index, record in enumerate(records[1:], 2):
        if record.get("type") == "trace_header":
            raise TraceError("TRACE_HEADER_DUPLICATE", index)
        if tuple(record) != command_keys or record.get("v") != 1:
            raise TraceError("TRACE_RECORD_SHAPE", index)
        if any(type(record.get(key)) is not int for key in ("session_index", "tick", "ordinal")):
            raise TraceError("TRACE_RECORD_SHAPE", index)
        session_index = record["session_index"]
        tick = record["tick"]
        ordinal = record["ordinal"]
        kind_raw = record["kind"]
        assert isinstance(session_index, int) and isinstance(tick, int) and isinstance(ordinal, int)
        if not 0 <= session_index <= I64_MAX or not -1 <= tick <= I64_MAX or not 0 <= ordinal <= I64_MAX or not isinstance(kind_raw, str):
            raise TraceError("TRACE_RECORD_SHAPE", index)
        try:
            kind = CommandKind(kind_raw)
        except ValueError as exc:
            raise TraceError("TRACE_UNKNOWN_KIND", index) from exc
        command_rows.append((TickCommand(session_index, tick, ordinal, kind), index))

    enter_count = sum(command.kind is CommandKind.ENTER_DOWN for command, _ in command_rows)
    if enter_count != session_count:
        raise TraceError("TRACE_SESSION_COUNT_MISMATCH", 1)

    previous_key: tuple[int, int, int] | None = None
    seen_keys: set[tuple[int, int, int]] = set()
    highest_session = 0
    for command, index in command_rows:
        key = (command.session_index, command.tick, command.ordinal)
        order_key = (command.session_index, command.tick, command.ordinal)
        if key in seen_keys:
            raise TraceError("TRACE_DUPLICATE_RECORD", index)
        if previous_key is not None and order_key < previous_key:
            raise TraceError("TRACE_ORDER", index)
        if command.session_index > highest_session + 1:
            raise TraceError("TRACE_SESSION_GAP", index)
        highest_session = max(highest_session, command.session_index)
        previous_key = order_key
        seen_keys.add(key)

    grouped: list[TraceGroup] = []
    cursor = 0
    while cursor < len(command_rows):
        first, first_index = command_rows[cursor]
        commands: list[TickCommand] = []
        while cursor < len(command_rows) and (command_rows[cursor][0].session_index, command_rows[cursor][0].tick) == (first.session_index, first.tick):
            commands.append(command_rows[cursor][0])
            cursor += 1
        if tuple(command.ordinal for command in commands) != tuple(range(len(commands))):
            bad = next((command_rows[cursor - len(commands) + offset][1] for offset, command in enumerate(commands) if command.ordinal != offset), first_index)
            raise TraceError("TRACE_ORDINAL_GAP", bad)
        grouped.append(TraceGroup(first.session_index, first.tick, tuple(commands), first_index))

    held = {"LEFT": False, "RIGHT": False, "FIRE": False}
    held_session: int | None = None
    saw_exit = False
    for group in grouped:
        if saw_exit:
            raise TraceError("TRACE_COMMAND_AFTER_EXIT", group.first_record_index)
        if held_session != group.session_index:
            held = {"LEFT": False, "RIGHT": False, "FIRE": False}
            held_session = group.session_index
        kinds = tuple(command.kind for command in group.commands)
        if len(kinds) != len(set(kinds)):
            seen_kinds: set[CommandKind] = set()
            duplicate_offset = 0
            for offset, kind in enumerate(kinds):
                if kind in seen_kinds:
                    duplicate_offset = offset
                    break
                seen_kinds.add(kind)
            raise TraceError("TRACE_DUPLICATE_RECORD", group.first_record_index + duplicate_offset)
        lifecycle = [kind for kind in kinds if kind in ({CommandKind.ENTER_DOWN} | {CommandKind.ESC_DOWN, CommandKind.CLOSE})]
        if lifecycle:
            if len(kinds) != 1 or group.tick != -1 and lifecycle[0] is CommandKind.ENTER_DOWN or len(lifecycle) != 1:
                raise TraceError("TRACE_LIFECYCLE_MIX", group.first_record_index + len(kinds) - 1)
            if lifecycle[0] in (CommandKind.ESC_DOWN, CommandKind.CLOSE):
                saw_exit = True
        elif group.tick == -1:
            raise TraceError("TRACE_LIFECYCLE_MIX", group.first_record_index)
        for offset, kind in enumerate(kinds):
            if kind not in {
                CommandKind.LEFT_DOWN, CommandKind.LEFT_UP, CommandKind.RIGHT_DOWN,
                CommandKind.RIGHT_UP, CommandKind.FIRE_DOWN, CommandKind.FIRE_UP,
            }:
                continue
            key, edge = kind.value.split("_", 1)
            if any(other.value.startswith(key + "_") for other in kinds[offset + 1:]):
                raise TraceError("TRACE_HELD_CONFLICT", group.first_record_index + offset + 1)
            if edge == "DOWN" and held[key]:
                raise TraceError("TRACE_HELD_REPEAT_DOWN", group.first_record_index + offset)
            if edge == "UP" and not held[key]:
                raise TraceError("TRACE_HELD_ORPHAN_UP", group.first_record_index + offset)
            held[key] = edge == "DOWN"
        if group.tick >= ticks:
            raise TraceError("TRACE_TICK_BUDGET", group.first_record_index)

    if session_count == 0:
        if len(grouped) != 1 or grouped[0].session_index != 0 or grouped[0].tick != -1 or grouped[0].commands[0].kind not in (CommandKind.ESC_DOWN, CommandKind.CLOSE):
            raise TraceError("TRACE_SESSION_COUNT_MISMATCH", 1)
    else:
        entered = [command.session_index for command, _ in command_rows if command.kind is CommandKind.ENTER_DOWN]
        if entered != list(range(session_count)):
            raise TraceError("TRACE_SESSION_GAP", next(index for command, index in command_rows if command.kind is CommandKind.ENTER_DOWN and command.session_index != entered.index(command.session_index)))
    return ParsedTrace(trace_id, session_count, tuple(grouped), bytes(raw))
