"""Strict canonical resource loading and digest validation."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from importlib import resources
from pathlib import Path, PurePosixPath
from typing import Iterator, Mapping

from .fixed import I64_MAX, I64_MIN, require_int
from .model import FrozenValue, freeze_value


MAX_RESOURCE_BYTES = 4 * 1024 * 1024
CONFIG_SCHEMA_DIGEST = "22e96a738b89c87bf47c1c108a13c7900f48eacfdb1562a5468c6f1696e43c80"
DIRECTION_DIGEST = "215db132f1ff91312085a5a7c0d8116b43730213e8399a72ad13779d183f95a6"
FIXTURE_MANIFEST_DIGEST = "11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536"
SCHEMA_DIGESTS = {
    "config-v1.json": CONFIG_SCHEMA_DIGEST,
    "events-v1.json": "c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3",
    "fixture-manifest-v1.json": "d30fda3f1aa2630784d175c63b312455c6fa5dbe70f8bdbbf9060e7266a651d3",
    "snapshot-v1.json": "795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273",
    "trace-v1.json": "7e644bfd6984a43d45fbee4c78d47b64e3fcc2f2de517c62a8154171b372e2ac",
}


class ConfigValidationError(ValueError):
    """The supplied JSON is malformed, noncanonical, or schema-invalid."""

    def __init__(self, message: str, *, code: str = "RESOURCE_NONCANONICAL") -> None:
        super().__init__(message)
        self.code = code


class CandidateResourceError(RuntimeError):
    """A packaged or candidate-bound resource differs from frozen bytes."""


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical_json_bytes(value: object) -> bytes:
    try:
        text = json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ConfigValidationError("value is not canonical JSON") from exc
    return (text + "\n").encode("utf-8")


def _reject_float(_: str) -> object:
    raise ConfigValidationError("floating-point JSON values are forbidden")


def _reject_constant(_: str) -> object:
    raise ConfigValidationError("non-finite JSON values are forbidden")


def _object_pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ConfigValidationError("duplicate JSON key")
        result[key] = value
    return result


def parse_canonical_json(raw: bytes, *, maximum_bytes: int = MAX_RESOURCE_BYTES) -> object:
    if not isinstance(raw, bytes):
        raise TypeError("raw resource must be bytes")
    require_int(maximum_bytes, "maximum_bytes", minimum=1)
    if len(raw) > maximum_bytes:
        raise ConfigValidationError("resource exceeds size limit", code="RESOURCE_TOO_LARGE")
    if raw.startswith(b"\xef\xbb\xbf") or b"\r" in raw:
        raise ConfigValidationError("BOM and CR are forbidden")
    if not raw.endswith(b"\n") or raw.endswith(b"\n\n"):
        raise ConfigValidationError("resource must end in exactly one LF")
    try:
        text = raw.decode("utf-8", "strict")
        value = json.loads(
            text,
            object_pairs_hook=_object_pairs,
            parse_float=_reject_float,
            parse_constant=_reject_constant,
        )
    except ConfigValidationError:
        raise
    except UnicodeDecodeError as exc:
        raise ConfigValidationError("invalid UTF-8 JSON", code="RESOURCE_UTF8_INVALID") from exc
    except json.JSONDecodeError as exc:
        raise ConfigValidationError("invalid JSON") from exc
    if canonical_json_bytes(value) != raw:
        raise ConfigValidationError("JSON bytes are not canonical")
    return value


def _resource_bytes(relative: str) -> bytes:
    return resources.files("operation_skyshield.resources").joinpath(relative).read_bytes()


def _exact_type(value: object, expected: str) -> bool:
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "string":
        return isinstance(value, str)
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    return False


def _validate_schema_value(value: object, schema: Mapping[str, object], location: str = "$") -> None:
    if "const" in schema:
        constant = schema["const"]
        if type(value) is not type(constant) or value != constant:
            raise ConfigValidationError(f"constant mismatch at {location}")
        return
    expected_type = schema.get("type")
    if not isinstance(expected_type, str) or not _exact_type(value, expected_type):
        raise ConfigValidationError(f"type mismatch at {location}")
    if expected_type == "integer":
        assert isinstance(value, int) and not isinstance(value, bool)
        minimum = schema.get("minimum")
        maximum = schema.get("maximum")
        if isinstance(minimum, int) and value < minimum or isinstance(maximum, int) and value > maximum:
            raise ConfigValidationError(f"integer range mismatch at {location}")
    elif expected_type == "object":
        assert isinstance(value, dict)
        properties = schema.get("properties")
        required = schema.get("required")
        if not isinstance(properties, dict) or not isinstance(required, list):
            raise CandidateResourceError("frozen config schema shape is invalid")
        if set(value) != set(required) or set(value) != set(properties):
            raise ConfigValidationError(f"object keys mismatch at {location}")
        for key in sorted(value):
            child = properties[key]
            if not isinstance(child, dict):
                raise CandidateResourceError("frozen config schema child is invalid")
            _validate_schema_value(value[key], child, f"{location}/{key}")
    elif expected_type == "array":
        assert isinstance(value, list)
        prefix = schema.get("prefixItems")
        minimum = schema.get("minItems")
        maximum = schema.get("maxItems")
        if not isinstance(prefix, list) or len(value) != len(prefix) or minimum != len(prefix) or maximum != len(prefix):
            raise ConfigValidationError(f"array length mismatch at {location}")
        for index, (item, child) in enumerate(zip(value, prefix, strict=True)):
            if not isinstance(child, dict):
                raise CandidateResourceError("frozen config schema item is invalid")
            _validate_schema_value(item, child, f"{location}/{index}")


@dataclass(frozen=True, slots=True)
class ConfigNode:
    values: tuple[tuple[str, FrozenValue | "ConfigNode"], ...]

    def __post_init__(self) -> None:
        keys = tuple(key for key, _ in self.values)
        if keys != tuple(sorted(keys)) or len(keys) != len(set(keys)):
            raise ValueError("config keys must be unique and sorted")

    def __getattr__(self, name: str) -> FrozenValue | "ConfigNode":
        for key, value in self.values:
            if key == name:
                return value
        raise AttributeError(name)


def _freeze_config(value: object) -> FrozenValue | ConfigNode:
    if isinstance(value, dict):
        return ConfigNode(tuple((key, _freeze_config(value[key])) for key in sorted(value)))
    if isinstance(value, list):
        return tuple(_freeze_config(item) for item in value)
    return freeze_value(value)


@dataclass(frozen=True, slots=True)
class GameConfig:
    cannon: ConfigNode
    difficulty: ConfigNode
    entity_caps: ConfigNode
    geometry: ConfigNode
    projectile: ConfigNode
    rng: ConfigNode
    schema_version: int
    spawn: ConfigNode
    terminal: ConfigNode
    timing: ConfigNode
    viewport: ConfigNode
    digest: str


def load_config_bytes(raw: bytes) -> GameConfig:
    value = parse_canonical_json(raw)
    if not isinstance(value, dict):
        raise ConfigValidationError("configuration must be an object")
    schema_raw = _resource_bytes("schemas/config-v1.json")
    if sha256(schema_raw) != CONFIG_SCHEMA_DIGEST:
        raise CandidateResourceError("config schema digest mismatch")
    schema = parse_canonical_json(schema_raw)
    if not isinstance(schema, dict):
        raise CandidateResourceError("config schema is not an object")
    _validate_schema_value(value, schema)
    nodes = {key: _freeze_config(value[key]) for key in value if key != "schema_version"}
    if not all(isinstance(nodes[key], ConfigNode) for key in nodes):
        raise ConfigValidationError("configuration sections must be objects")
    return GameConfig(
        cannon=nodes["cannon"], difficulty=nodes["difficulty"], entity_caps=nodes["entity_caps"],
        geometry=nodes["geometry"], projectile=nodes["projectile"], rng=nodes["rng"],
        schema_version=value["schema_version"], spawn=nodes["spawn"], terminal=nodes["terminal"],
        timing=nodes["timing"], viewport=nodes["viewport"], digest=sha256(raw),
    )  # type: ignore[arg-type]


def load_default_config() -> GameConfig:
    return load_config_bytes(_resource_bytes("config/default.json"))


def load_external_config(path: Path) -> GameConfig:
    return load_config_bytes(path.read_bytes())


@dataclass(frozen=True, slots=True)
class DirectionTable(Mapping[int, tuple[int, int]]):
    entries: tuple[tuple[int, tuple[int, int]], ...]
    digest: str

    def __getitem__(self, key: int) -> tuple[int, int]:
        require_int(key, "direction degree")
        index = key + 165
        if index < 0 or index >= len(self.entries) or self.entries[index][0] != key:
            raise KeyError(key)
        return self.entries[index][1]

    def __iter__(self) -> Iterator[int]:
        return (degree for degree, _ in self.entries)

    def __len__(self) -> int:
        return len(self.entries)


def load_direction_bytes(raw: bytes) -> DirectionTable:
    if sha256(raw) != DIRECTION_DIGEST:
        raise CandidateResourceError("direction table digest mismatch")
    value = parse_canonical_json(raw)
    expected_keys = {str(degree) for degree in range(-165, -14)}
    if not isinstance(value, dict) or set(value) != expected_keys:
        raise CandidateResourceError("direction table coverage mismatch")
    entries: list[tuple[int, tuple[int, int]]] = []
    tolerance = 1_176_729_507
    for degree in range(-165, -14):
        pair = value[str(degree)]
        if not isinstance(pair, list) or len(pair) != 2:
            raise CandidateResourceError("direction pair shape mismatch")
        x_q30, y_q30 = pair
        require_int(x_q30, "x_q30", minimum=-(1 << 31), maximum=(1 << 31) - 1)
        require_int(y_q30, "y_q30", minimum=-(1 << 31), maximum=(1 << 31) - 1)
        if abs(x_q30 * x_q30 + y_q30 * y_q30 - (1 << 60)) > tolerance:
            raise CandidateResourceError("direction vector corruption")
        entries.append((degree, (x_q30, y_q30)))
    anchors = {-165: (-1_037_154_959, -277_904_834), -90: (0, -1_073_741_824), -15: (1_037_154_959, -277_904_834)}
    for degree, expected in anchors.items():
        if entries[degree + 165][1] != expected:
            raise CandidateResourceError("direction anchor mismatch")
    return DirectionTable(tuple(entries), sha256(raw))


def load_directions() -> DirectionTable:
    return load_direction_bytes(_resource_bytes("data/directions-q30.json"))


def validate_schema_resources() -> None:
    for name, expected in SCHEMA_DIGESTS.items():
        raw = _resource_bytes(f"schemas/{name}")
        if sha256(raw) != expected:
            raise CandidateResourceError(f"schema digest mismatch: {name}")
        parse_canonical_json(raw)


@dataclass(frozen=True, slots=True)
class FixtureManifestValidation:
    fixture_count: int
    manifest_digest: str


def validate_manifest_bytes(raw: bytes) -> dict[str, object]:
    if sha256(raw) != FIXTURE_MANIFEST_DIGEST:
        raise CandidateResourceError("fixture manifest digest mismatch")
    value = parse_canonical_json(raw)
    if not isinstance(value, dict) or tuple(value) != ("fixtures", "schema_version") or value["schema_version"] != 1:
        raise CandidateResourceError("fixture manifest shape mismatch")
    rows = value["fixtures"]
    if not isinstance(rows, list) or not rows:
        raise CandidateResourceError("fixture manifest is empty")
    return value


def validate_fixture_manifest() -> FixtureManifestValidation:
    raw = _resource_bytes("manifests/fixtures-v1.json")
    value = validate_manifest_bytes(raw)
    rows = value["fixtures"]
    assert isinstance(rows, list)
    previous_path = ""
    seen_digests: set[str] = set()
    expected_keys = ("derivation_method", "independent_reviewer", "path", "reviewed_at", "sha256")
    for row in rows:
        if not isinstance(row, dict) or tuple(row) != expected_keys:
            raise CandidateResourceError("fixture row shape mismatch")
        path = row["path"]
        digest = row["sha256"]
        if not isinstance(path, str) or not isinstance(digest, str) or path <= previous_path or digest in seen_digests:
            raise CandidateResourceError("fixture ordering or uniqueness mismatch")
        pure = PurePosixPath(path)
        if not path.startswith("fixtures/") or pure.is_absolute() or ".." in pure.parts or "\\" in path or "%" in path:
            raise CandidateResourceError("unsafe fixture path")
        fixture_raw = _resource_bytes(path)
        if sha256(fixture_raw) != digest:
            raise CandidateResourceError(f"fixture digest mismatch: {path}")
        previous_path = path
        seen_digests.add(digest)
    return FixtureManifestValidation(len(rows), sha256(raw))
