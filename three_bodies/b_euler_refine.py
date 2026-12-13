"""Finite Euler phase refinement from note 138.

I read notes 65, 67, 68, 113, 114 and 137. The time disc, transport
of errors, sign of the growing mode and distance to the threshold are
hand joins in note 138. No outside sources.
"""

from fractions import Fraction as F

from b_euler_chart import chart
from b_euler_cone import classify
from b_euler_jet import _row
from b_euler_phase import INERTIA, SECOND_INERTIA, _fraction
from b_euler_phase_jet import margin
from b_euler_time import step

_RADIUS = F(1, 10**36)
_ERROR = F(1, 10**43)


def _decision(state):
    """Determine the side when graph and integration errors permit."""
    size = max(map(abs, state)) + _ERROR
    error = 13 * _ERROR + F(14, 10**5) * size
    amplitude = _row(state[2:6])
    if (amplitude - error).sign() > 0:
        return "escape"
    if (amplitude + error).sign() < 0:
        return "hit"
    return None


def _ceil_log(value):
    """Least integer k with value ≤ 2^k for a positive rational."""
    p, q = value.numerator, value.denominator
    k = p.bit_length() - q.bit_length()
    return k + ((p << max(0, -k)) > (q << max(0, k)))


def refine(e, t, h, s, bits):
    """Return hit, escape, or None certifying |s-F(e,t,h)| ≤ 2^(-bits).

    Use b_euler_phase.launch with its ordered masses and floor 1/1000.
    The parameter ranges are those of note 113 section 5. All comparisons
    use exact rational or quartic field arithmetic. None leaves fate open.
    """
    if type(bits) is not int:
        raise TypeError("integer bits required")
    if bits < 1:
        raise ValueError("positive bits required")
    e, t, h, s = (
        _fraction(value, name)
        for value, name in zip((e, t, h, s), ("e", "t", "h", "s"), strict=True)
    )
    centre, error = margin(e, t, h, s)
    if (centre - error).sign() > 0:
        return "escape"
    if (centre + error).sign() < 0:
        return "hit"
    if _ceil_log(8 * error) <= -bits:
        return None

    radial = 2 * e * t / (1 + t**2)
    a = SECOND_INERTIA / INERTIA * h**2 * (1 + s**2)
    factor = 2 * radial * h / (1 + a)
    state = (
        1 / (1 + e * (1 - t**2) / (1 + t**2)) - 1,
        radial * (1 - a) / (1 + a),
        0,
        0,
        factor * s,
        factor,
    )
    target = (bits + _ceil_log(56 * _RADIUS / (radial * h)) + 3) // 4
    return _stages(lambda _: state, target)


def refine_rows(rows, bits):
    """Return a certified local fate or None for |A₀| ≤ 2^(-bits) in note 68.

    Accept the planar and spatial geometric domain of note 67, floor 1/1000.
    Outside that domain raise ValueError. The bound is on the signed
    growing amplitude relative to the graph in normalized coordinates.
    """
    if type(bits) is not int:
        raise TypeError("integer bits required")
    if bits < 1:
        raise ValueError("positive bits required")
    verdict = classify(rows)
    if verdict is not None:
        return verdict
    target = max(0, (bits + _ceil_log(14 * _RADIUS) + 3) // 4)
    return _stages(lambda k: chart(rows, k), target)


def _stages(initial, target):
    count = min(64, target)
    while True:
        tolerance = _ERROR / (100 * (count + 1) * (1 << (6 * count)))
        state = initial(_ceil_log(1 / tolerance))
        verdict = _follow(state, count, tolerance)
        if verdict is not None or count == target:
            return verdict
        count = min(2 * count, target)


def _follow(state, count, tolerance):
    """Restart with tighter local errors for each longer horizon."""
    verdict = _decision(state)
    if verdict is not None:
        return verdict
    for _ in range(count):
        state = step(state, tolerance)
        verdict = _decision(state)
        if verdict is not None:
            return verdict
        if max(map(abs, state)) + _ERROR > _RADIUS:
            raise ArithmeticError("inconclusive endpoint exceeds the proved bound")
    return None
