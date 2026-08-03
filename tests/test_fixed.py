from decimal import Decimal

from operation_skyshield.fixed import (
    Q16_SCALE,
    acceleration_to_per_tick2_q16,
    decimal_to_q16,
    per_second_to_per_tick_q16,
    q30_multiply,
    round_half_away,
)


def test_round_half_away_frozen_vectors() -> None:
    vectors = ((1, 2, 1), (3, 2, 2), (-1, 2, -1), (-3, 2, -2), (1, 3, 0), (-1, 3, 0), (0, 7, 0))
    assert [round_half_away(n, d) for n, d, _ in vectors] == [expected for _, _, expected in vectors]


def test_decimal_and_q30_vectors() -> None:
    assert decimal_to_q16(Decimal("399.999")) == 26_214_334
    assert decimal_to_q16(Decimal("400")) == 26_214_400
    assert decimal_to_q16(Decimal("-0.00001")) == -1
    assert decimal_to_q16(Decimal("0.00000762939453125")) == 1
    assert decimal_to_q16(Decimal("42")) == 42 * Q16_SCALE
    assert q30_multiply(2_752_512, -1_037_154_959) == -2_658_722
    assert q30_multiply(283_989, -277_904_834) == -73_502
    assert q30_multiply(2_752_512, 0) == 0
    assert q30_multiply(2_752_512, 1_037_154_959) == 2_658_722
    assert per_second_to_per_tick_q16(90) == 49_152
    assert per_second_to_per_tick_q16(220) == 120_149
    assert per_second_to_per_tick_q16(520) == 283_989
    assert acceleration_to_per_tick2_q16(220) == 1_001


def test_bool_is_not_an_integer_and_denominator_must_be_positive() -> None:
    import pytest

    with pytest.raises(TypeError):
        round_half_away(True, 2)
    with pytest.raises(ValueError):
        round_half_away(1, 0)
