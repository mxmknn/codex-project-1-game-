"""Integer-only fixed-point and geometry primitives."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction


Q16_SCALE = 1 << 16
Q30_SCALE = 1 << 30
I64_MIN = -(1 << 63)
I64_MAX = (1 << 63) - 1


def require_int(value: int, name: str = "value", *, minimum: int | None = None, maximum: int | None = None) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} is below its minimum")
    if maximum is not None and value > maximum:
        raise ValueError(f"{name} is above its maximum")
    return value


def round_half_away(numerator: int, denominator: int) -> int:
    """Round an exact rational to nearest, resolving ties away from zero."""

    require_int(numerator, "numerator")
    require_int(denominator, "denominator")
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    sign = -1 if numerator < 0 else 1
    absolute = abs(numerator)
    quotient, remainder = divmod(absolute, denominator)
    return sign * (quotient + int(2 * remainder >= denominator))


def decimal_to_q16(value: Decimal | str | int) -> int:
    if isinstance(value, bool):
        raise TypeError("value must be an exact decimal")
    decimal = value if isinstance(value, Decimal) else Decimal(value)
    if not decimal.is_finite():
        raise ValueError("value must be finite")
    rational = Fraction(decimal)
    result = round_half_away(rational.numerator * Q16_SCALE, rational.denominator)
    return require_int(result, "Q16 result", minimum=I64_MIN, maximum=I64_MAX)


def per_second_to_per_tick_q16(value: Decimal | str | int, tick_hz: int = 120) -> int:
    require_int(tick_hz, "tick_hz", minimum=1)
    decimal = value if isinstance(value, Decimal) else Decimal(value)
    rational = Fraction(decimal)
    return round_half_away(rational.numerator * Q16_SCALE, rational.denominator * tick_hz)


def acceleration_to_per_tick2_q16(value: Decimal | str | int, tick_hz: int = 120) -> int:
    require_int(tick_hz, "tick_hz", minimum=1)
    decimal = value if isinstance(value, Decimal) else Decimal(value)
    rational = Fraction(decimal)
    return round_half_away(rational.numerator * Q16_SCALE, rational.denominator * tick_hz * tick_hz)


def q30_multiply(value_q: int, component_q30: int) -> int:
    require_int(value_q, "value_q", minimum=I64_MIN, maximum=I64_MAX)
    require_int(component_q30, "component_q30", minimum=-(1 << 31), maximum=(1 << 31) - 1)
    return round_half_away(value_q * component_q30, Q30_SCALE)


@dataclass(frozen=True, slots=True)
class RectQ:
    min_x_q: int
    max_x_q: int
    min_y_q: int
    max_y_q: int

    def __post_init__(self) -> None:
        for name in ("min_x_q", "max_x_q", "min_y_q", "max_y_q"):
            require_int(getattr(self, name), name, minimum=I64_MIN, maximum=I64_MAX)
        if self.min_x_q > self.max_x_q or self.min_y_q > self.max_y_q:
            raise ValueError("rectangle bounds are reversed")

    @classmethod
    def centered(cls, x_q: int, y_q: int, half_w_q: int, half_h_q: int) -> "RectQ":
        require_int(half_w_q, "half_w_q", minimum=0)
        require_int(half_h_q, "half_h_q", minimum=0)
        return cls(x_q - half_w_q, x_q + half_w_q, y_q - half_h_q, y_q + half_h_q)


@dataclass(frozen=True, slots=True)
class CircleQ:
    x_q: int
    y_q: int
    radius_q: int

    def __post_init__(self) -> None:
        require_int(self.x_q, "x_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.y_q, "y_q", minimum=I64_MIN, maximum=I64_MAX)
        require_int(self.radius_q, "radius_q", minimum=0, maximum=I64_MAX)
