"""Enclose the two velocity candidates of note 163 on a specified level.

The curve, strict convexity and branch count are hand joins to note 163.
Interval Newton contraction, graph tail and reconstruction of an unscaled
relative velocity are joined by hand in note 164. No external sources used.
"""

from fractions import Fraction as F

from b_clock_interval import Interval
from b_critical_energy import _fraction
from b_triangle_coordinates import _complex_divide, _complex_mul, basis, coordinates
from b_triangle_graph import _graph, _size
from b_triangle_level import invariants
from b_triangle_polynomial import evaluate
from b_triangle_refine import refine_rows


def _box(lo, hi, bits):
    if lo > hi:
        raise ValueError("empty interval")
    lower = (lo.numerator << bits) // lo.denominator
    upper = -((-hi.numerator << bits) // hi.denominator)
    return Interval._from_scaled(lower, upper, bits)


def _branch(speed_error, lo, hi, derivative_error, bits):
    """Certify a root and enclose it by interval Newton steps."""
    left, right = speed_error(Interval(lo, bits)), speed_error(Interval(hi, bits))
    if not (left.hi < 0 < right.lo or right.hi < 0 < left.lo):
        return None
    for _ in range(10):
        derivative = _box(2 * lo - derivative_error, 2 * hi + derivative_error, bits)
        if derivative.lo <= 0 <= derivative.hi:
            break
        mid = Interval((lo + hi) / 2, bits)
        step = mid - speed_error(mid) / derivative
        new = max(lo, step.lo), min(hi, step.hi)
        if new == (lo, hi):
            break
        lo, hi = new
    return _box(lo, hi, bits)


def candidates(rows, inner, outer, order, gravity=1, floor=F(1, 1000)):
    """Enclose both possible unscaled velocities of body 1 relative to 0.

    The given rational planar rows specify positions, energy and signed spin.
    Require a launch passing the initial triangle screen. Try radial speeds
    in [-outer,-inner] and [inner,outer], with 0 < inner < outer <= 1e-30.
    Return None unless both branches are certified. Otherwise return one
    pair of (lower, upper) component intervals per branch, negative first.
    Membership alone does not prove survival.
    """
    inner, outer = _fraction(inner), _fraction(outer)
    if not 0 < inner < outer <= F(1, 10**30):
        raise ValueError("invalid radial bracket")
    if type(order) is not int or order <= 0:
        raise ValueError("positive integer order required")
    if refine_rows(rows, 0, gravity, floor) is not None:
        raise ValueError("a launch passing the initial screen is required")

    bits = 192 * (order + 2)
    masses = tuple(_fraction(m) for m, _, _ in rows)
    sign, scale2, spin, target, side = invariants(rows, gravity, floor)
    orientation, h0, x0, _, w, _ = coordinates(rows, gravity, floor, bits)
    r = h0.square() / (1 + x0)
    ell = Interval(spin**2 * scale2, bits).root()
    series = _graph(masses, orientation, bits, order)
    size = _size(w)
    w2 = w[0].square() + w[1].square()
    derivative_error = 2 * 10**19 * size**2

    def state(u):
        h = ell + _box(-20 * size**2, 20 * size**2, bits)
        for _ in range(order + 1):
            x, y = h.square() / r - 1, h * u
            ratio = max(_size((x, y)), size) * 10**15
            if ratio >= 1:
                raise ArithmeticError("outside graph enclosure")
            tail = F(4, 10**6) * size * ratio**order / (1 - ratio)
            error = _box(-tail, tail, bits)
            p = tuple(evaluate(poly, (x, y, *w)) + error for poly in series)
            h = ell / (1 + w2 + w[0] * p[1] - w[1] * p[0])
        return h / r, p

    def speed_error(u):
        transverse, p = state(u)
        mixed = _complex_mul((u, transverse), w)
        shape = tuple(a + transverse * b for a, b in zip(mixed, p, strict=True))
        return u.square() + transverse.square() + shape[0].square() + shape[1].square() - target

    _, _, eta = basis(masses, orientation, bits)
    offset = _complex_mul(eta[0], w)
    direction = side[0] / r, side[1] / r
    phase = _complex_divide(direction, (1 + offset[0], offset[1]))
    axis = _complex_mul(phase, eta[0])
    magnitude = Interval(1 / scale2, bits).root()
    result = []
    for lo, hi in ((-outer, -inner), (inner, outer)):
        u = _branch(speed_error, lo, hi, derivative_error, bits)
        if u is None:
            return None
        transverse, p = state(u)
        common = _complex_mul((u, transverse), direction)
        correction = _complex_mul(axis, p)
        pair = []
        for a, b, factor in zip(common, correction, (1, sign), strict=True):
            value = factor * (a + transverse * b)
            raw = value * magnitude
            pair.append((raw.lo, raw.hi))
        result.append(tuple(pair))
    return tuple(result)
