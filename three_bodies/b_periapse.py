"""Exact coefficients for two nearly parabolic families in note 20.

Joins by reading: the initial Kepler ellipse, the polar scaling and the passage
theorem in note 20. The family function computes coefficients only.
The exponential threshold is unquantified. The separate finite estimate
in passage_bound uses note 21 and the hand bounds of notes 15 and 18.
"""

from fractions import Fraction


def family(n, direction):
    """Return one exact state and the coefficient of the fourth-order term.

    Masses are 1, 3 and 2, with gravitational constant 1. The third body
    moves counterclockwise, perpendicular to its initial radial unit vector.
    Initial values are before removing the overall centre drift.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    x, y = direction
    if any(isinstance(t, bool) or not isinstance(t, int | Fraction) for t in (x, y)):
        raise TypeError("use a rational direction")
    x, y = Fraction(x), Fraction(y)
    if x**2 + y**2 != 1:
        raise ValueError("expected a unit direction")
    radius, speed = 3 * n**2, Fraction(2, n)
    rows = [
        (1, (-Fraction(3, 4), 0), (0, -Fraction(15, 8))),
        (3, (Fraction(1, 4), 0), (0, Fraction(5, 8))),
        (2, (radius * x, radius * y), (-speed * y, speed * x)),
    ]
    a, c = Fraction(16, 7), Fraction(9, 7)
    mxx = a**2 / 2 + 2 * c**2
    myy = (a**2 - c**2) / 2
    quadrupole = 3 * (mxx * x**2 + myy * y**2) - mxx - myy
    return {
        "rows": rows,
        "scaled_spin": Fraction(radius * speed, n),
        "scaled_energy": n**2 * (speed**2 / 2 - Fraction(6, radius)),
        "fourth_order": -6 * Fraction(3, 16) * quadrupole / (2 * 3**3),
    }


def passage_bound(n, direction):
    """Finite conclusions for the same family from note 21, joined by reading.

    A return count covers that many complete outer periods, including the
    close end of each. The energy margin is E_pair - E at apoapsis.
    An escape is permanent. None means inconclusive.
    """
    start = family(n, direction)
    if n < 10**6:
        return None
    coefficient = start["fourth_order"]
    passages = abs(coefficient) * n**2 // (6 * 10**7)
    if not passages:
        return None
    if coefficient > 0:
        return {"kind": "escape"}
    return {
        "kind": "returns",
        "count": passages,
        "radius_upper": 14 * n**6 / abs(coefficient),
        "radius_lower_at_apoapsis": 2 * n**6,
        "margin_at_apoapsis": 4 * abs(coefficient) / (21 * n**6),
        "safe_time": Fraction(passages * n**9, 3),
    }
