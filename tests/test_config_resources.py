import hashlib
import json
from importlib import resources

import pytest

from operation_skyshield.config import (
    CandidateResourceError,
    ConfigValidationError,
    canonical_json_bytes,
    load_default_config,
    load_directions,
    validate_fixture_manifest,
    validate_schema_resources,
)


def test_default_config_is_exact_and_only_seed_varies() -> None:
    config = load_default_config()
    assert config.viewport.width_px == 800 and config.viewport.height_px == 600
    assert config.rng.base_seed == 1981
    assert config.spawn.helicopter_interval_ticks[0] == (384, 480)
    raw = resources.files("operation_skyshield.resources").joinpath("config/default.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == config.digest
    assert raw == canonical_json_bytes(json.loads(raw))

    varied = json.loads(raw)
    varied["rng"]["base_seed"] = (1 << 64) - 1
    from operation_skyshield.config import load_config_bytes

    assert load_config_bytes(canonical_json_bytes(varied)).rng.base_seed == (1 << 64) - 1
    varied["viewport"]["width_px"] = 801
    with pytest.raises(ConfigValidationError):
        load_config_bytes(canonical_json_bytes(varied))


def test_direction_table_exact_digest_anchors_and_coverage() -> None:
    directions = load_directions()
    assert directions.digest == "215db132f1ff91312085a5a7c0d8116b43730213e8399a72ad13779d183f95a6"
    assert directions[-165] == (-1_037_154_959, -277_904_834)
    assert directions[-90] == (0, -1_073_741_824)
    assert directions[-15] == (1_037_154_959, -277_904_834)
    assert tuple(directions) == tuple(range(-165, -14))


def test_schema_and_fixture_manifest_digests() -> None:
    validate_schema_resources()
    result = validate_fixture_manifest()
    assert result.fixture_count == 84
    assert result.manifest_digest == "f58edb1797a62853bab948d58a159d79a3272f4cc7dc8247d60af1f71fbd43f0"


def test_canonical_loader_rejects_normalization_and_duplicates() -> None:
    from operation_skyshield.config import parse_canonical_json

    with pytest.raises(ConfigValidationError):
        parse_canonical_json(b'{"a": 1}\n')
    with pytest.raises(ConfigValidationError):
        parse_canonical_json(b'{"a":1,"a":1}\n')
    with pytest.raises(ConfigValidationError):
        parse_canonical_json(b'{"a":1}\r\n')
    with pytest.raises(ConfigValidationError):
        parse_canonical_json(b'\xef\xbb\xbf{"a":1}\n')
    with pytest.raises(ConfigValidationError):
        parse_canonical_json(b'{"a":1.0}\n')


def test_manifest_rejects_candidate_byte_drift(tmp_path) -> None:
    from operation_skyshield.config import validate_manifest_bytes

    manifest = resources.files("operation_skyshield.resources").joinpath("manifests/fixtures-v1.json").read_bytes()
    with pytest.raises(CandidateResourceError):
        validate_manifest_bytes(manifest + b"\n")
