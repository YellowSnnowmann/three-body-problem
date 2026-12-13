"""Exact denominator bound for planar inputs to note 117's necessary test.

I read the denominator argument in note 86 and the signed-radical routines
in ``b_high_binding.py``. The physical scaling, algebraic norm and necessary
conditions are hand joins in note 117. No external sources are used.
"""

from fractions import Fraction as F
from math import lcm

from b_critical_energy import _rational_sqrt
from b_radical_sign import radical_sign


def _fraction(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise TypeError(f"{name} must be an integer or Fraction")
    return F(value)


def _vectors(q, v):
    try:
        q, v = tuple(tuple(row) for row in q), tuple(tuple(row) for row in v)
    except TypeError as exc:
        raise ValueError("q and v must each contain three vectors") from exc
    if len(q) != 3 or len(v) != 3:
        raise ValueError("q and v must each contain three vectors")
    dimensions = {len(row) for row in (*q, *v)}
    if dimensions not in ({2}, {3}):
        raise ValueError("vectors must share dimension two or three")
    q = tuple(tuple(_fraction(x, "position") for x in row) for row in q)
    v = tuple(tuple(_fraction(x, "velocity") for x in row) for row in v)
    if dimensions == {3} and any(row[2] for row in (*q, *v)):
        raise ValueError("three-coordinate input must be planar with zero z components")
    if dimensions == {2}:
        q = tuple((*row, F(0)) for row in q)
        v = tuple((*row, F(0)) for row in v)
    return q, v


def grid_bound(q, v, gm, d):
    """Return ``(D, power, minimum)`` for the exact planar input heights."""
    q, v = _vectors(q, v)
    gm = _fraction(gm, "gm")
    d = _fraction(d, "d")
    if gm <= 0 or d <= 0:
        raise ValueError("gm and d must be positive")

    omega2 = gm / d**3
    k = omega2.denominator
    nu2 = k**2 * omega2
    if nu2.denominator != 1:
        raise ArithmeticError("scaled angular frequency must have integral square")

    ratios = [(q[i][axis] - q[0][axis]) / d for i in (1, 2) for axis in range(3)]
    ratios.extend((v[i][axis] - v[0][axis]) / (d * k * omega2) for i in (1, 2) for axis in range(3))
    D = lcm(*(value.denominator for value in ratios))
    power = 2 if _rational_sqrt(omega2) or _rational_sqrt(omega2 / 3) else 4
    minimum = F(1, (2 * D) ** power)
    return D, power, minimum


def _radical_terms(delta):
    try:
        terms = tuple(delta)
    except TypeError as exc:
        raise ValueError("delta must be a signed-radical term sequence") from exc
    result = []
    for term in terms:
        try:
            coefficient, radicand = term
        except (TypeError, ValueError) as exc:
            raise ValueError("delta terms must be coefficient-radicand pairs") from exc
        coefficient = _fraction(coefficient, "delta coefficient")
        radicand = _fraction(radicand, "delta radicand")
        if radicand < 0:
            raise ValueError("delta radicands must be nonnegative")
        result.append((coefficient, radicand))
    return result


def _multiply(left, right):
    return [(a * b, x * y) for a, x in left for b, y in right]


def violation(q, v, gm, d, delta):
    """Return whether the exact note 117 threshold is strictly violated."""
    _, power, minimum = grid_bound(q, v, gm, d)
    delta = _radical_terms(delta)
    if power == 2:
        scaled = [(1000 * coefficient, radicand) for coefficient, radicand in delta]
        left = _multiply(scaled, scaled)
    else:
        cube = _multiply(_multiply(delta, delta), delta)
        left = [(10**11 * coefficient, radicand) for coefficient, radicand in cube]

    comparison = [(minimum, F(1)), *[(-coefficient, radicand) for coefficient, radicand in left]]
    return radical_sign(comparison) > 0
