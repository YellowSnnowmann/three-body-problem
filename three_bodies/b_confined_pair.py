"""Component diameter bound for note 92 in units with G = 1.

I read the circle argument of note 13 on Hill stability, the force
estimate in note 41 and the interval and spin routines imported below.
The joins to the mechanical inequalities, time integration and the
graph construction are by hand. A hit may still occur.
"""

from fractions import Fraction as F

from b_critical_energy import _fraction
from j_monotone_map import angular_momentum_squared
from what_could_be_kept_map import PAIRS, _Iv, energy


def diameter(rows, floor=F(1, 1000)):
    """Return an upper diameter through the safe prefix, or None if inconclusive.

    Use the first two bodies as the candidate confined pair. An input
    in other gravity units can multiply every mass by G before the call.
    """
    dims = {len(v) for _, p, u in rows for v in (p, u)}
    if len(rows) != 3 or dims not in ({2}, {3}):
        raise ValueError("expected three bodies in two or three dimensions")
    rows = [(_fraction(m), tuple(map(_fraction, p)), tuple(map(_fraction, u))) for m, p, u in rows]
    m, n, c = (row[0] for row in rows)
    d = _fraction(floor)
    if min(m, n, c, d) <= 0:
        raise ValueError("positive masses and floor required")
    p, q, z = (row[1] for row in rows)
    gaps = [
        sum((x - y) ** 2 for x, y in zip(rows[i][1], rows[j][1], strict=True)) for i, j in PAIRS
    ]
    if min(gaps) < d**2:
        return None
    a, b = m * n, (m + n) * c
    inner, outer = a / (m + n), b / (m + n + c)
    radius2 = sum((w - (m * x + n * y) / (m + n)) ** 2 for x, y, w in zip(p, q, z, strict=True))
    if 16 * gaps[0] >= radius2:
        return None
    try:
        binding = -energy(rows).hi
    except ZeroDivisionError:
        return None  # outward root enclosure includes zero
    if 2 * binding * d <= a:
        return None
    wall = (4 * a + 4 * b / 3) ** 2 * (outer + inner / 16)
    if 2 * binding * angular_momentum_squared(rows) <= wall:
        return None

    width = (a + b / 3) / binding
    return _diameter_from_width(m, n, c, d, radius2, width, binding)


def _diameter_from_width(m, n, c, d, radius2, width, binding):
    """Use a proved pair width and a lower bound on binding, as in notes 92 and 107."""
    a, b = m * n, (m + n) * c
    if 2 * binding * d <= a:
        return None
    inner, outer = a / (m + n), b / (m + n + c)
    # Choose the first tested radius with a strict concavity bound.
    radius = max(_Iv(radius2).root().hi, 2 * width)
    while True:
        far = radius - width
        loss = 2 * binding - a / d - 2 * b / far - 2 * inner * c * width**2 / far**3
        if loss > 0:
            break
        radius *= 2
    speed2 = 2 * (a + b) / (d * outer)
    return radius + width + 2 * width * _Iv(inner * speed2 / loss).root().hi
