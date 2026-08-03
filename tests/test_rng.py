import json
from pathlib import Path

from operation_skyshield.rng import Pcg32, expand_seed


FIXTURES = Path(__file__).resolve().parents[1] / "src/operation_skyshield/resources/fixtures/numeric"


def test_pcg_vectors_are_frozen_oracle_values() -> None:
    data = json.loads((FIXTURES / "pcg-vectors.json").read_bytes())
    for vector in data["vectors"]:
        rng = Pcg32(expand_seed(vector["seed"]))
        assert rng.state == vector["expanded_state"]
        actual = []
        for _ in range(6):
            rng, value = rng.next_u32()
            actual.append(value)
        assert actual == vector["first_outputs"]


def test_bounded_rejection_consumes_every_rejected_draw() -> None:
    vector = json.loads((FIXTURES / "bounded-rejection.json").read_bytes())
    rng = Pcg32(vector["initial_state"])
    result_rng, result, draws = rng.bounded(vector["n"])
    assert result == vector["result"]
    assert draws == 2
    assert result_rng.state == vector["state_after_accepted"]


def test_inclusive_endpoints() -> None:
    for vector in json.loads((FIXTURES / "inclusive-endpoints.json").read_bytes())["vectors"]:
        low, high = vector["range"]
        assert Pcg32.map_accepted_u32(vector["raw_lower"], high - low + 1) + low == vector["mapped_lower"]
        assert Pcg32.map_accepted_u32(vector["raw_upper"], high - low + 1) + low == vector["mapped_upper"]
