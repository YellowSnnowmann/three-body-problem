"""Bound the B2 angle lift on two boundary circles. See note 22 for the hand joins.

Read kam_b2_fence.py and kam_b2_taylor.py. The stored Taylor models are inputs
here. b2_barrier.py --replay recomputes them. Analytic continuation, maximum
modulus and the variation bounds are arguments on paper. No floating estimates.
"""

from fractions import Fraction as F
from math import ceil, isqrt

import kam_b2_fence as fence
import kam_b2_taylor as tm
from chemlean import cos, digits, pi, quantity, sin

_BITS = 32
_ONE = 1 << _BITS
_N = 20
_RADIUS = F(15011, 200000)


def _powers(z, degree, rho):
    x, y = z
    m = isqrt(x * x + y * y) + 1
    # For each k store Re z^k, Im z^k, m^k and (m + rho)^k in units 2^(-32k).
    out = [(1, 0, 1, 1)]
    for _ in range(degree):
        a, b, c, d = out[-1]
        out.append((x * a - y * b, y * a + x * b, c * m, d * (m + rho)))
    return out


def _bound(models, xi, rho):
    """Bound |u - iv|, |u + iv| and |growth| in one cell, rounded out."""
    degree = models[0].s.degree
    shift = _BITS * degree
    px, py = (_powers(z, degree, rho) for z in xi)
    rows = []
    for i, j, k in models[0].s.powers:
        if k:
            continue
        a, b, c, d = px[i]
        e, f, g, h = py[j]
        # Align all monomials to one denominator before summing with signed coefficients.
        pad = shift - _BITS * (i + j)
        rows.append(((a * e - b * f) << pad, (a * f + b * e) << pad, (d * h - c * g) << pad))

    def evaluate(m):
        real, imag, err = 0, 0, m.e << shift
        terms = (t for t, (_, _, k) in zip(m.c, m.s.powers, strict=True) if not k)
        for t, (a, b, c) in zip(terms, rows, strict=True):
            real += t * a
            imag += t * b
            err += abs(t) * c
        return real, imag, err

    def upper(x, y, err):
        return F(isqrt(x * x + y * y) + 1 + err, tm.ONE << shift)

    (a, b, c), (e, f, g), growth = map(evaluate, models)
    return upper(a + f, b - e, c + g), upper(a - f, b + e, c + g), upper(*growth)


def _short(interval):
    lo, hi = interval
    value = F(round(lo * 2**50), 2**50)
    if not value - F(1, 10**13) <= lo <= hi <= value + F(1, 10**13):
        raise ValueError("insufficient precision at a cell centre")
    return value


def _circle(turn):
    with digits(60):
        angle = 2 * pi * turn * quantity("1")
        return _short(fence._bounds(cos(angle))), _short(fence._bounds(sin(angle)))


def _read(record, j, centre):
    if (
        record["j"],
        record["n"],
        record["bits"],
        F(record["radius"]),
        tuple(map(F, record["centre"])),
    ) != (j, _N, tm.BITS, _RADIUS, centre):
        raise ValueError("wrong disc")
    models = [fence._model_from(record[k]) for k in ("u", "v", "growth")]
    for m in models:
        if (
            (m.s.degree, m.s.eta_degree) != (14, 4)
            or m.e < 0
            or any(t and k for t, (_, _, k) in zip(m.c, m.s.powers, strict=True))
        ):
            raise ValueError("expected a folded model")
    return models


def cover(records, along=8, across=40):
    """Check every disc, returning angle and action bounds in turns and units of J."""
    if min(along, across) < 1 or fence.needed_radius(_N) > _RADIUS:
        raise ValueError("incomplete cover")
    c = fence.Numbers()
    r = F(tm._up(_RADIUS), tm.ONE)
    R = fence.BAND / (1 + fence._lower_root(1 - fence.BAND))
    root = _short(c.r0)
    ch = _short(c.cosh)
    lo, hi = c.grow
    sh = _short(((lo - 1 / lo) / 2, (hi - 1 / hi) / 2))
    # The half-angles of the two arcs are pi/(2 n along) and pi/across.
    travel = c.two_pi[1] / 2 * ((1 + R) / (2 * _N * along) + R / across)
    # Note 22 section 3 accounts for the 1e-8 centre rounding allowance.
    rho = ceil(_ONE * (c.r0[1] * c.cosh[1] * travel / r + F(1, 10**8)))
    circle = [_circle(F(j, across)) for j in range(across)]
    small = c.r0[0] * (1 - R)
    worst = growth = F(0)
    for j, (record, (centre, _)) in enumerate(zip(records, fence.centres(_N), strict=True)):
        models = _read(record, j, centre)
        for p in range(along):
            C, S = _circle(F(2 * (j * along + p) + 1, 4 * _N * along))
            for a, b in circle:
                sr, si = 1 + R * a, R * b
                xi = []
                for x, y, mid in ((C * ch, -S * sh, centre[0]), (-S * ch, -C * sh, centre[1])):
                    real = root * (sr * x - si * y)
                    imag = root * (sr * y + si * x)
                    xi.append((round(_ONE * (real - mid) / r), round(_ONE * imag / r)))
                minus, plus, g = _bound(models, xi, rho)
                worst = max(worst, minus * hi / small, plus / (lo * small))
                growth = max(growth, g / (2 * fence.UNIT))
    return fence.rest_from({"a": worst, "b": worst, "size": growth}, c)
