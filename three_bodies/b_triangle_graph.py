"""Enclose the stable velocity condition at a rational planar start.

The shape basis, projected force and coefficient equations are joined by hand
in note 161 to notes 133, 136 and 160. The geometric tail uses the analytic
graph in note 160. Excluding equality proves a strict hit in that mass and
binding band. Containing zero leaves the fate open. No outside sources used.
"""

from fractions import Fraction as F
from functools import lru_cache

from b_clock_interval import Interval
from b_critical_energy import _fraction
from b_triangle_coordinates import basis, coordinates
from b_triangle_linear import solve
from b_triangle_polynomial import (
    add,
    constant,
    derivative,
    evaluate,
    homogeneous,
    multiply,
    power_series,
    scale,
    variable,
)
from b_triangle_refine import refine_rows


def _matvec(matrix, vector):
    return tuple(add(*(scale(v, a) for v, a in zip(vector, row, strict=True))) for row in matrix)


def _alpha_rho(masses, bits):
    a, b, c = masses
    total = a + b + c
    rho = Interval(27 * (a * b + b * c + c * a) / (4 * total**2), bits).root()
    alpha = ((2 * rho - 1) / 4).root()
    return alpha, rho


def _stable(masses, orientation, bits):
    """Return 3B and T in the shape basis with L(eta) real positive."""
    a, b, c = masses
    total = a + b + c
    alpha, rho = _alpha_rho(masses, bits)
    diagonal = Interval(3 * (a + b + 4 * c) / (4 * total), bits)
    off = Interval(3, bits).root() * (orientation * 3 * (a - b) / (4 * total))
    lower = 3 - diagonal
    h, k = diagonal + rho, lower + rho
    norm = -2 * (1 + alpha.square())
    # T = -(alpha I + J)(3B + rho I)/(2(1+alpha²)).
    stable = (
        ((alpha * h - off) / norm, (alpha * off - k) / norm),
        ((h + alpha * off) / norm, (off + alpha * k) / norm),
    )
    return ((diagonal, off), (off, lower)), stable


def _project(vector, axis, weight):
    x, y = vector
    a, b = axis
    return add(scale(x, weight * a), scale(y, weight * b)), add(
        scale(y, weight * a), scale(x, -weight * b)
    )


def _nonlinear(masses, orientation, bits, degree, w):
    """Return (D+1,I) and U-(3B-Id)w, each starting at degree two."""
    weights, xi, eta = basis(masses, orientation, bits)
    common = [{}, {}]
    shape = [{}, {}]
    for weight, side, axis in zip(weights, xi, eta, strict=True):
        a, b = side
        u, v = axis
        x = add(scale(w[0], u), scale(w[1], -v))
        y = add(scale(w[0], v), scale(w[1], u))
        change = add(
            scale(x, 2 * a), scale(y, 2 * b), multiply(x, x, degree), multiply(y, y, degree)
        )
        inverse = power_series(change, F(-3, 2), degree)
        force = []
        for origin, offset in ((a, x), (b, y)):
            full = multiply(add(constant(origin), offset), inverse, degree)
            force.append({key: value for key, value in full.items() if sum(key) >= 2})
        for accum, direction in ((common, side), (shape, axis)):
            for i, part in enumerate(_project(force, direction, -weight)):
                accum[i] = add(accum[i], part)
    return common, shape


@lru_cache(maxsize=8)
def _graph(masses, orientation, bits, order):
    """Compute outward-rounded coefficients of the velocity series through order."""
    three_b, stable = _stable(masses, orientation, bits)
    x, y, *w = (variable(j) for j in range(4))
    base = _matvec(stable, w)
    if order == 1:
        return base

    (real, imag), shape = _nonlinear(masses, orientation, bits, order, w)
    inv = power_series(x, -1, order)
    f = scale(imag, 2), add(real, multiply(multiply(y, imag, order), inv, order))
    rotated = scale(w[1], -1), w[0]
    linear = _matvec(three_b, w)
    fixed = []
    for i in range(2):
        numerator = add(
            shape[i],
            scale(multiply(real, w[i], order), -1),
            scale(multiply(imag, add(rotated[i], base[i]), order), -1),
            scale(multiply(x, linear[i], order), -1),
        )
        fixed.append(multiply(numerator, inv, order))
    feedback = scale(multiply(imag, inv, order), -1)

    correction = ({}, {})
    for n in range(2, order + 1):
        rhs = []
        for value, source in zip(correction, fixed, strict=True):
            terms = [source, multiply(feedback, value, n)]
            for j, rate in enumerate((*f, *correction)):
                terms.append(scale(multiply(derivative(value, j), rate, n), -1))
            rhs.append(homogeneous(add(*terms), n))
        new = solve(stable, tuple(rhs), n)
        correction = tuple(add(a, b) for a, b in zip(correction, new, strict=True))
    return tuple(add(a, b) for a, b in zip(base, correction, strict=True))


def _size(pair):
    return sum(max(abs(x.lo), abs(x.hi)) for x in pair)


def _enclose(rows, order, gravity, floor):
    masses = tuple(_fraction(m) for m, _, _ in rows)
    bits = 160 * (order + 1)
    while True:
        try:
            orientation, h, x, y, w, p = coordinates(rows, gravity, floor, bits)
            radius = max(_size((x, y)), _size(w))
            if radius > F(1, 10**20):
                raise ValueError("outside the analytic triangle chart")
            g = _graph(masses, orientation, bits, order)
            point = x, y, *w
            diff = tuple(u - evaluate(poly, point) for u, poly in zip(p, g, strict=True))
        except ZeroDivisionError:
            bits *= 2
            continue
        ratio = radius * 10**15
        tail = F(4, 10**6) * _size(w) * ratio**order / (1 - ratio)
        if max(value.hi - value.lo for value in diff) <= tail:
            bounds = tuple((value.lo - tail, value.hi + tail) for value in diff)
            return bounds, h, (x, y), w
        bits *= 2


def residual(rows, order, gravity=1, floor=F(1, 1000)):
    """Return two rational (lower, upper) pairs enclosing p minus the graph velocity.

    Require exact planar rows passing the initial screen of note 158. The
    degree is a positive integer. The bounds include truncation and rounding.
    """
    if type(order) is not int or order < 1:
        raise ValueError("positive integer order required")
    if refine_rows(rows, 0, gravity, floor) is not None:
        raise ValueError("the initial triangle screen already proves a hit")
    return _enclose(rows, order, gravity, floor)[0]


def classify(rows, order, gravity=1, floor=F(1, 1000)):
    """Return 'hit' on certified mismatch or initial exclusion, else None.

    Use exact planar rows and the domain of note 158. A single finite
    truncation cannot prove equality.
    """
    if type(order) is not int or order < 1:
        raise ValueError("positive integer order required")
    if refine_rows(rows, 0, gravity, floor) is not None:
        return "hit"
    bounds = _enclose(rows, order, gravity, floor)[0]
    return "hit" if any(lo > 0 or hi < 0 for lo, hi in bounds) else None
