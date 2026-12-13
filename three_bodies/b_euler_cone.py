"""Local rational energy and shape test in note 67.

I read b_euler_exit, b_euler_space and the branch checks in b_branch_box.
The reduced equations, energy comparison, proof of exit and joins to the
two branch boxes are by hand. All geometric tests use rational squares.
"""

from fractions import Fraction as F

from b_critical_energy import compare
from b_euler_exit import GAP, MASSES, _vectors

INERTIA = F(32549, 168100)
SHAPE_INERTIA = F(136477957, 14072113925)
TOL = F(1, 10**40)


def _dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def _square(x):
    return _dot(x, x)


def _add(x, y, factor=1):
    return tuple(a + factor * b for a, b in zip(x, y, strict=True))


def _cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


def _coordinates(vectors):
    _, w = _vectors()
    g = w[1] - w[0]
    a, b, c = vectors
    left = _add(b, a, -1)
    diff = _add(_add(c, b, -1), left, -GAP)
    shape = tuple(x / (1 - GAP * g) for x in diff)
    return _add(left, shape, -g), shape


def _input(rows):
    if len(rows) != 3 or tuple(m for m, _, _ in rows) != MASSES:
        raise ValueError("ordered Euler masses required")
    dims = {len(v) for _, r, u in rows for v in (r, u)}
    if dims not in ({2}, {3}):
        raise ValueError("common dimension two or three required")
    if any(type(x) not in (int, F) for m, r, u in rows for x in (m, *r, *u)):
        raise TypeError("exact rationals required")

    def scaled(v, factor):
        return tuple(x * factor for x in v) + (F(0),) * (3 - len(v))

    return [(m, scaled(r, 484), scaled(u, F(1, 22))) for m, r, u in rows]


def classify(rows):
    """Certify stay, escape or hit at floor .001, or return None if inconclusive."""
    return _classify(rows, None)


def _geometry(data):
    """Return both modes and the spin in the geometric domain of note 67."""
    x, w = _coordinates([r for _, r, _ in data])
    v, u = _coordinates([p for _, _, p in data])
    # Spin divided by the Euler inertia. Its length is the scale s.
    axis = _add(_cross(x, v), _cross(w, u), SHAPE_INERTIA / INERTIA)
    s2 = _square(axis)
    if not F(999, 1000) <= s2 <= F(1001, 1000):
        return None
    vertical = _dot(x, axis) ** 2 / s2
    r2 = (_square(x) - vertical) / s2**2
    dv = _add(v, _cross(axis, x), -1 / s2**2)
    if (
        abs(r2 - 1) > TOL
        or max(vertical, _square(w)) > TOL**2 * s2**2
        or max(_square(dv), _square(u)) * s2 > TOL**2
    ):
        return None
    return x, w, v, u, axis, s2


def _classify(rows, exclude_decay):
    """Optionally apply the stable-curve exclusion of note 70 at equality."""
    data = _input(rows)
    geometry = _geometry(data)
    if geometry is None:
        return None
    x, w, v, u, axis, s2 = geometry
    if not any((*w, *u)):
        return "stay"
    level = compare(data)
    if level > 0:
        return None
    radial = _add(x, axis, -_dot(x, axis) / s2)
    sign = _dot(radial, w)
    if not sign:
        return None
    if level == 0 and all(_dot(axis, z) == 0 for z in (x, v, w, u)):
        # A nontrivial trajectory converging to the line must have x p < 0.
        # Here p is the first horizontal shape velocity in the unit rotating frame.
        numerator = s2**2 * _dot(radial, u) + _dot(_cross(axis, radial), w)
        if (
            sign * numerator < 0
            and _square(_cross(radial, w))
            and (exclude_decay is None or not exclude_decay(rows))
        ):
            return None
    return "escape" if sign > 0 else "hit"
