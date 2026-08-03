from dataclasses import replace
import hashlib
import io
import base64
import json
from pathlib import Path
from importlib import resources

import pytest

from operation_skyshield import cli
from operation_skyshield import input_trace
from operation_skyshield.config import ConfigNode, load_default_config
from operation_skyshield.events import encode_event, snapshot_payload
from operation_skyshield.input_trace import TraceError, parse_trace_bytes
from operation_skyshield.model import (
    Armed,
    Bomb,
    Bomber,
    ChildKind,
    Direction,
    PendingRelease,
    Projectile,
    Parachutist,
    VecQ,
)
from operation_skyshield.simulation import advance, initial_state, snapshot_of


TRACE_MAX_BYTES = getattr(input_trace, "TRACE_MAX_BYTES", 0)


def _playing_state():
    config = load_default_config()
    from operation_skyshield.model import CommandKind, TickCommand

    state = advance(initial_state(config), (TickCommand(0, -1, 0, CommandKind.ENTER_DOWN),), config).state
    return config, state


@pytest.mark.parametrize(("velocity", "direction"), ((68_267, Direction.LEFT_TO_RIGHT), (-68_267, Direction.RIGHT_TO_LEFT)))
def test_triggered_bomber_removed_same_tick_retains_signed_velocity(velocity, direction) -> None:
    config, state = _playing_state()
    low, high = map(int, config.spawn.bomber_corridor_x_q)
    trigger_x = low if velocity > 0 else high
    bomber = Bomber(1, VecQ(trigger_x - velocity, int(config.spawn.bomber_y_q)), VecQ(velocity, 0), 0, direction, Armed(trigger_x))
    projectile = Projectile(0, VecQ(trigger_x, int(config.spawn.bomber_y_q)), VecQ(0, 0), 0)
    triggered = advance(replace(state, entities=(projectile, bomber), next_entity_seq=2), (), config)
    assert not any(isinstance(entity, Bomber) for entity in triggered.state.entities)
    assert triggered.state.pending_releases[0].child_vel_x_q == velocity
    admitted = advance(triggered.state, (), config)
    bomb = next(entity for entity in admitted.state.entities if isinstance(entity, Bomb))
    assert bomb.vel.x_q == velocity
    spawned = next(event for event in admitted.events if event.type == "child_spawned")
    assert dict(spawned.payload.items)["vel"] == (velocity, 0)


def test_parent_cull_and_parent_absence_do_not_control_pending_velocity() -> None:
    config, state = _playing_state()
    pending = PendingRelease(7, ChildKind.BOMB, -68_267, 26_214_400, 2_621_440, 1)
    far = Bomber(7, VecQ(60_000_000, 2_621_440), VecQ(-68_267, 0), 0, Direction.RIGHT_TO_LEFT, Armed(0))
    culled = advance(replace(state, entities=(far,), pending_releases=(pending,), next_entity_seq=8), (), config)
    assert not any(isinstance(entity, Bomber) for entity in culled.state.entities)
    admitted_after_cull = advance(culled.state, (), config)
    absent = advance(replace(state, tick=1, pending_releases=(pending,), next_entity_seq=8), (), config)
    for result in (admitted_after_cull, absent):
        bomb = next(entity for entity in result.state.entities if isinstance(entity, Bomb))
        assert bomb.vel.x_q == -68_267
    cull_event = next(event for event in admitted_after_cull.events if event.type == "child_spawned")
    absent_event = next(event for event in absent.events if event.type == "child_spawned")
    assert encode_event(cull_event) == encode_event(absent_event)


@pytest.mark.parametrize("global_cap", (False, True))
def test_denied_release_preserves_captured_snapshot_and_consumes_no_rng(global_cap) -> None:
    config, state = _playing_state()
    pending = PendingRelease(999, ChildKind.BOMB, 68_267, 26_214_400, 2_621_440, 0)
    if global_cap:
        config = replace(config, entity_caps=ConfigNode(tuple((key, 1 if key == "global" else value) for key, value in config.entity_caps.values)))
        entities = (Projectile(0, VecQ(1_000_000, 1_000_000), VecQ(0, 0), 0),)
    else:
        entities = tuple(Bomb(seq, VecQ(1_000_000 + seq * 800_000, 1_000_000), VecQ(0, 0), 0) for seq in range(24))
    count = len(entities)
    before = replace(state, entities=entities, pending_releases=(pending,), next_entity_seq=count)
    serialized = snapshot_payload(snapshot_of(before, config))["pending_releases"][0]
    assert tuple(serialized) == ("attempt_tick", "child_kind", "child_vel_x_q", "parent_seq", "trigger_x_q", "trigger_y_q")
    assert serialized["child_vel_x_q"] == 68_267
    result = advance(before, (), config)
    assert result.state.rng_state == before.rng_state
    assert not result.state.pending_releases
    assert not any(event.type == "child_spawned" for event in result.events)
    denial = next(event for event in result.events if event.type == "child_release_denied")
    assert dict(denial.payload.items)["reason"] == ("global_cap" if global_cap else "subtype_cap")


def test_parachutist_pending_serializes_zero_horizontal_velocity() -> None:
    config, state = _playing_state()
    pending = PendingRelease(4, ChildKind.PARACHUTIST, 0, 10_485_760, 4_587_520, 0)
    before = replace(state, pending_releases=(pending,), next_entity_seq=5)
    assert snapshot_payload(snapshot_of(before, config))["pending_releases"][0]["child_vel_x_q"] == 0
    result = advance(before, (), config)
    body = next(entity for entity in result.state.entities if isinstance(entity, Parachutist))
    assert body.vel == VecQ(0, int(config.spawn.body_free_fall_q_per_tick))
    spawned = next(event for event in result.events if event.type == "child_spawned")
    assert dict(spawned.payload.items)["vel"] == (0, int(config.spawn.body_free_fall_q_per_tick))


def test_adr002_schema_and_manifest_oracles_are_exact() -> None:
    root = resources.files("operation_skyshield.resources")
    expected = {
        "schemas/events-v1.json": (25_063, "c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3"),
        "schemas/snapshot-v1.json": (8_827, "795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273"),
        "fixtures/schemas/events-v1.json": (25_063, "c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3"),
        "fixtures/schemas/snapshot-v1.json": (8_827, "795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273"),
        "fixtures/errors/record-index-boundaries.json": (1_747, "85ee4b51d48cf6ed3a8e8eeef568f526b88882a7dd37b08b73fecc1dc3afa76f"),
        "fixtures/gameplay/playing-exit-later-shared.jsonl": (1_203, "c9a3e836edd71f9c6930502f0fc5e1407bb19833848993fdaef3e41be948b355"),
        "manifests/fixtures-v1.json": (21_615, "11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536"),
    }
    for path, (size, digest) in expected.items():
        raw = root.joinpath(path).read_bytes()
        assert (len(raw), hashlib.sha256(raw).hexdigest()) == (size, digest)


def test_trace_limit_constant_and_small_boundary_precedence() -> None:
    assert TRACE_MAX_BYTES == 67_108_864
    with pytest.raises(TraceError) as caught:
        parse_trace_bytes(b"a\nb\xff", ticks=0, maximum_bytes=3)
    assert (caught.value.code, caught.value.record_index) == ("TRACE_SIZE_LIMIT", 2)
    with pytest.raises(TraceError) as next_validator:
        parse_trace_bytes(b"abc", ticks=0, maximum_bytes=3)
    assert next_validator.value.code != "TRACE_SIZE_LIMIT"
    oracle = json.loads((Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures/errors/record-index-boundaries.json").read_bytes())
    assert oracle["production_limit"] == TRACE_MAX_BYTES
    assert oracle["production_vectors"][0]["length"] == TRACE_MAX_BYTES
    assert all(vector["length"] == TRACE_MAX_BYTES + 1 for vector in oracle["production_vectors"][1:])
    for vector in oracle["small_seam_vectors"]:
        prefix = base64.b64decode(vector["accepted_prefix_b64"])
        prefix += b"x" * (vector["limit"] - len(prefix))
        raw = prefix + bytes((vector["over_byte"],))
        with pytest.raises(TraceError) as boundary:
            parse_trace_bytes(raw, ticks=0, maximum_bytes=vector["limit"])
        assert (boundary.value.code, boundary.value.record_index) == ("TRACE_SIZE_LIMIT", vector["record_index"])


def test_cli_trace_read_is_bounded_to_limit_plus_one(monkeypatch) -> None:
    class DeclaredOversize(io.BytesIO):
        def __init__(self):
            super().__init__(b"x")
            self.requests = []

        def read(self, size=-1):
            self.requests.append(size)
            return super().read(size)

    stream = DeclaredOversize()
    monkeypatch.setattr(cli.Path, "is_file", lambda *_args: True)
    monkeypatch.setattr(cli, "_trace_size_gate", lambda *_args, **_kwargs: None)
    monkeypatch.setattr(cli.Path, "open", lambda *_args, **_kwargs: stream)
    cli._trace_input("trace.jsonl", maximum_bytes=TRACE_MAX_BYTES)
    assert stream.requests == [TRACE_MAX_BYTES + 1]


def test_physical_sparse_exact_limit_and_limit_plus_one(tmp_path) -> None:
    exact = tmp_path / "exact.trace"
    with exact.open("wb") as stream:
        stream.seek(TRACE_MAX_BYTES - 1)
        stream.write(b"x")
    cli._trace_size_gate(exact, maximum_bytes=TRACE_MAX_BYTES)

    over = tmp_path / "over.trace"
    with over.open("wb") as stream:
        stream.seek(TRACE_MAX_BYTES)
        stream.write(b"x")
    with pytest.raises(TraceError) as caught:
        cli._trace_size_gate(over, maximum_bytes=TRACE_MAX_BYTES)
    assert (caught.value.code, caught.value.record_index) == ("TRACE_SIZE_LIMIT", 1)


def test_production_cli_passes_exact_trace_limit(monkeypatch, tmp_path) -> None:
    trace_path = tmp_path / "trace.jsonl"
    trace_path.write_bytes(b"placeholder\n")
    raw = (Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures/traces/accepted-start-exit-esc.jsonl").read_bytes()
    observed = []
    real_parse = input_trace.parse_trace_bytes

    def fake_read(_path, *, maximum_bytes):
        observed.append(("read", maximum_bytes))
        return raw

    def tracking_parse(value, *, ticks, maximum_bytes):
        observed.append(("parse", maximum_bytes))
        return real_parse(value, ticks=ticks, maximum_bytes=maximum_bytes)

    monkeypatch.setattr(cli, "_trace_input", fake_read)
    monkeypatch.setattr(cli, "parse_trace_bytes", tracking_parse)
    status = cli.main(
        ["--headless", "--trace", str(trace_path), "--ticks", "0"],
        stdout=io.BytesIO(), stderr=io.BytesIO(),
    )
    assert status == 0
    assert observed == [("read", TRACE_MAX_BYTES), ("parse", TRACE_MAX_BYTES)]
