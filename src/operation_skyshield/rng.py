"""Fixed-sequence PCG XSH RR 64/32 with unbiased integer sampling."""

from __future__ import annotations

from dataclasses import dataclass

from .fixed import require_int


MASK64 = (1 << 64) - 1
MASK32 = (1 << 32) - 1
MULTIPLIER = 6_364_136_223_846_793_005
INCREMENT = 1_442_695_040_888_963_407
ALGORITHM_ID = "pcg-xsh-rr-64-32-fixed-v1"


def pcg_step(state: int) -> tuple[int, int]:
    require_int(state, "state", minimum=0, maximum=MASK64)
    old_state = state
    next_state = (old_state * MULTIPLIER + INCREMENT) & MASK64
    xorshifted = (((old_state >> 18) ^ old_state) >> 27) & MASK32
    rotation = (old_state >> 59) & 31
    output = ((xorshifted >> rotation) | (xorshifted << ((-rotation) & 31))) & MASK32
    return next_state, output


def expand_seed(session_seed: int) -> int:
    require_int(session_seed, "session_seed", minimum=0, maximum=MASK64)
    state, _ = pcg_step(0)
    state = (state + session_seed) & MASK64
    state, _ = pcg_step(state)
    return state


def session_seed(base_seed: int, session_index: int) -> int:
    require_int(base_seed, "base_seed", minimum=0, maximum=MASK64)
    require_int(session_index, "session_index", minimum=0)
    return (base_seed + session_index) & MASK64


@dataclass(frozen=True, slots=True)
class Pcg32:
    state: int

    def __post_init__(self) -> None:
        require_int(self.state, "state", minimum=0, maximum=MASK64)

    @classmethod
    def from_seed(cls, seed: int) -> "Pcg32":
        return cls(expand_seed(seed))

    def next_u32(self) -> tuple["Pcg32", int]:
        state, output = pcg_step(self.state)
        return Pcg32(state), output

    @staticmethod
    def threshold(n: int) -> int:
        require_int(n, "n", minimum=1, maximum=1 << 32)
        return ((1 << 32) - n) % n

    @staticmethod
    def map_accepted_u32(raw: int, n: int) -> int:
        require_int(raw, "raw", minimum=0, maximum=MASK32)
        threshold = Pcg32.threshold(n)
        if raw < threshold:
            raise ValueError("raw value is in the rejection interval")
        return raw % n

    def bounded(self, n: int) -> tuple["Pcg32", int, int]:
        threshold = self.threshold(n)
        current = self
        draws = 0
        while True:
            current, raw = current.next_u32()
            draws += 1
            if raw >= threshold:
                return current, raw % n, draws

    def inclusive(self, lower: int, upper: int) -> tuple["Pcg32", int, int]:
        require_int(lower, "lower")
        require_int(upper, "upper")
        width = upper - lower
        if width < 0 or width >= 1 << 32:
            raise ValueError("inclusive range width must be in [0, 2^32)")
        current, offset, draws = self.bounded(width + 1)
        return current, lower + offset, draws
