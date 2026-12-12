"""Rational bracketing of a returning-to-escaping transition.

The physical sampler is supplied separately by `b_shot_orbit.py`. It must return only sound
answers: `return`, `escape`, or `None` when its budget is inconclusive. This module does not
integrate a trajectory or supply a synthetic sampler.
"""

from fractions import Fraction
from math import isqrt


def _rational(value):
    if isinstance(value, float):
        raise TypeError("speeds and bounds must be rational, not float")
    return Fraction(value)


def bracket_threshold(low, high, sample, *, max_budget, initial_budget=1):
    """Narrow a returning/escaping bracket with fair rational trisection.

    At each interval, sample both interior trisection points at the same budget. If neither is
    decided, double the budget and retry those points. Once either is decided, update the certified
    endpoint or endpoints and continue with the narrower interval at the next doubled budget. At
    `max_budget`, return the current certified interval, even if both samples remain inconclusive.
    """
    low, high = _rational(low), _rational(high)
    if low >= high:
        raise ValueError("low must be less than high")
    if not isinstance(initial_budget, int) or initial_budget < 1:
        raise ValueError("initial_budget must be a positive integer")
    if not isinstance(max_budget, int) or max_budget < initial_budget:
        raise ValueError("max_budget must be an integer at least initial_budget")

    budget = initial_budget
    while True:
        width = high - low
        left = low + width / 3
        right = low + 2 * width / 3
        left_result = sample(left, budget)
        right_result = sample(right, budget)
        if left_result not in {"return", "escape", None}:
            raise ValueError(f"invalid sampler result: {left_result!r}")
        if right_result not in {"return", "escape", None}:
            raise ValueError(f"invalid sampler result: {right_result!r}")
        if left_result == "escape" and right_result == "return":
            raise ValueError("sampler results contradict an ordered transition")

        returned = [
            point
            for point, result in ((left, left_result), (right, right_result))
            if result == "return"
        ]
        escaped = [
            point
            for point, result in ((left, left_result), (right, right_result))
            if result == "escape"
        ]
        if returned:
            low = max(returned)
        if escaped:
            high = min(escaped)
        if low >= high:
            raise ValueError("sampler results leave no returning/escaping bracket")

        if budget >= max_budget:
            return low, high
        budget = min(2 * budget, max_budget)


def _strict_sqrt_bracket(value, bits):
    """Rational endpoints strictly below and above sqrt(value), on a 2^-bits grid."""
    value = _rational(value)
    if value <= 0:
        raise ValueError("the radicand must be positive")
    if not isinstance(bits, int) or bits < 1:
        raise ValueError("bits must be a positive integer")
    scale = 1 << bits
    floor_tick = isqrt(value.numerator * scale**2 // value.denominator)
    lower_tick = floor_tick
    if Fraction(floor_tick, scale) ** 2 == value:
        lower_tick -= 1
    if lower_tick <= 0:
        raise ValueError("bits are too small for a positive strict lower root bound")
    return Fraction(lower_tick, scale), Fraction(floor_tick + 1, scale)


def analytic_bracket(S, *, bits=128):
    """Return strict rational speeds outside note 15's necessary parabolic window.

    For the fixed masses 1, 3, 2 and pair (1, 3), a = 20/3 when W = 9/10. At a section
    R = S, note 15 bounds a parabolic limiting crossing by

        |S*w^2/12 - 1| <= (17/2) * (20/(3*S))^2.

    The returned lower and upper speeds lie strictly outside the two square-root endpoints.
    They are an analytic search bracket, not a proof that a unique transition exists at this S.
    Uniqueness is only established in the note for sufficiently large S, not for S = 100.
    """
    S = _rational(S)
    if S < 100:
        raise ValueError("the example bracket is stated for S >= 100")
    delta = Fraction(3400, 9) / S**2
    low_square = Fraction(12, 1) / S * (1 - delta)
    high_square = Fraction(12, 1) / S * (1 + delta)
    low, _ = _strict_sqrt_bracket(low_square, bits)
    _, high = _strict_sqrt_bracket(high_square, bits)
    if low**2 * S < 6 or high**2 * S > 24:
        raise ValueError("bits are too few for the requested strict speed bracket")

    # Endpoint signs follow from the signed-work estimate, not a numerical integration. Put
    # b = 3(a/S)^2, so delta = 17b/6. For the lower endpoint e0 < -17b/6; with v <= 2,
    # C=e+b(1/3+5v/4)<0, proving return. For the upper endpoint e0 > 17b/6, and applying
    # the same estimate to -e gives C_-=-e+b(1/3+5v/4)<0, excluding a return (escape).
    return low, high
