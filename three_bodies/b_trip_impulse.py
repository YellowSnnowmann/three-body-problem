"""Enclose net angular momentum and pericentre changes on both legs of note 105.

I read notes 18, 37, 49 and 51 and the clock and re-entry code. The
Newton equations, torque average, norms, integrals and prefix certificates
are joined by hand. Floats select the starts only. No outside source.
"""

import json
from dataclasses import dataclass
from fractions import Fraction as F

import b_reentry_box as box
from b_reentry_box import Iv, Vector, _cross, _linear, _norm, _widen
from what_could_be_kept_map import _dot as dot


def _anisotropic(direction, spin, ecc, axis, mass):
    """Apply M₂ minus its isotropic term to a vector."""
    return _linear(
        -axis * dot(spin, direction) / (2 * mass),
        spin,
        5 * axis.square() * dot(ecc, direction) / 2,
        ecc,
    )


def _torque(direction, spin, ecc, axis, mass):
    """(M₂ N) cross N."""
    return _cross(_anisotropic(direction, spin, ecc, axis, mass), direction)


def _octupole(direction, spin, ecc, axis, mass):
    """Average (5(q·N)² - |q|²) q cross N on an ellipse."""

    def apply(x):
        return _linear(
            axis.square() * (1 - dot(ecc, ecc)) / 2, x, 1, _anisotropic(x, spin, ecc, axis, mass)
        )

    b = tuple(axis * x for x in ecc)
    mn = apply(direction)
    p = dot(b, direction)
    trace = axis.square() + F(3, 2) * dot(b, b)
    first = 5 * (5 * p.square() - dot(b, b)) - F(5, 4) * (5 * dot(direction, mn) - trace)
    third = _linear(first, b, F(5, 2), _linear(1, apply(b), -5 * p, mn))
    return _cross(third, direction)


def _paired(data, spin, ecc, axis, slices):
    """Integral after division by 3c, with z = sqrt(1/R - 1/M)."""
    sec, peak, r = data.trip.section, data.trip.maximum, data.trip.pair_max
    s = sec.lo
    force = 3 * data.alpha * data.beta * r**2 / (1 - r / s) ** 4
    h0 = _cross(data.y, data.v)
    h = _widen(h0, data.dh)
    j = _norm(h0).widen(data.dh).square()
    d = _widen(_linear(1, _cross(data.v, h0), -1 / sec, data.y), data.dd)
    d2 = _norm(d).square()
    hd = _cross(h, d)
    b = 1 / peak
    top = (1 / sec - b).root()
    width = top / slices
    along = _torque(d, spin, ecc, axis, data.m)
    across = _torque(hd, spin, ecc, axis, data.m)
    mixed = _linear(
        1,
        _cross(_anisotropic(d, spin, ecc, axis, data.m), hd),
        1,
        _cross(_anisotropic(hd, spin, ecc, axis, data.m), d),
    )
    # The two branches have opposite mixed coefficients. Only their
    # difference contributes, even with a wide interval for z.
    ratio = tuple(x / d2.square() for x in mixed)

    def difference(vec):
        return tuple(x - x for x in vec)

    plain = difference(ratio)
    tilted = difference(tuple(j * x for x in ratio))
    result = (Iv(0),) * 3
    for k in range(slices):
        z = width * Iv(k, k + 1)
        inv = b + z.square()
        speed = (2 - j * (inv + b)).widen(2 * force / s**2)
        if speed.lo <= 0 or d2.lo <= 0:
            raise ArithmeticError("unresolved turn or outer eccentricity")
        scale = speed.root()
        t = j * inv - 1
        even = _linear(t.square() / scale, along, z.square() * scale, across)
        odd = _linear(inv, tilted, -1, plain)
        paired = _linear(2 / d2.square(), even, z, odd)
        for sign in (1, -1):
            direction = _linear(t / d2, d, sign * z * scale / d2, hd)
            third = _octupole(direction, spin, ecc, axis, data.m)
            paired = _linear(1, paired, (data.alpha - data.beta) * inv / (2 * scale), third)
        # Integrate 1/R exactly over the slice.
        weight = width * (b + width.square() * F(3 * k * k + 3 * k + 1, 3))
        result = _linear(1, result, 2 * weight, paired)
    return result


def _error(data, a):
    """Norm cost after division by 3c."""
    sec, peak, r = data.trip.section, data.trip.maximum, data.trip.pair_max
    s = sec.lo
    tau = (Iv(a**3) / data.m).root().hi
    drift = data.c * tau / s**3
    length = data.both
    skew = abs(data.alpha - data.beta)
    # Kernel norms at both endpoints plus integrated variation.
    w2 = 1 / s**3 + (1 / s**3 - 1 / peak.hi**3) + data.h * length / s**2
    w3 = 8 / s**4 + (8 / s**4 - 8 / peak.hi**4) + 14 * data.h * length / s**3
    quad = a**2 * tau * (F(63, 10) * w2 + 405 * drift * length)
    cubic = skew / 2 * a**3 * tau * (13 * w3 + 9200 * drift * length / s)
    tail = F(4, 3) * (1 - 3 * data.alpha * data.beta) * r**4 * length / (s**2 * (1 - r / s) ** 5)
    return quad + cubic + tail


@dataclass(frozen=True)
class Impulse:
    """Final minus initial binary elements on a complete trip."""

    spin: Vector
    spin_square: Iv
    pericentre: Iv


def impulse(record, *, slices=16):
    """Changes in specific spin, its squared length and osculating pericentre."""
    if type(slices) is not int or slices < 1:
        raise ValueError("positive integer slice count required")
    data = box._trip_inputs(record)
    spin = _cross(data.q, data.u)
    ecc = _linear(1 / data.m, _cross(data.u, spin), -1 / _norm(data.q), data.q)
    axis = data.m / data.g.square()
    change = data.dh * data.f / data.n
    mean = _paired(data, _widen(spin, change), _widen(ecc, data.de), axis, slices)
    cost = _error(data, axis.hi)
    delta = tuple(3 * data.c * x.widen(cost) for x in mean)
    linear = 6 * data.c * dot(spin, mean).widen(_norm(spin).hi * cost)
    square = linear + sum(x.square() for x in delta)
    r, s = data.trip.pair_max, data.trip.section.lo
    potential = data.alpha * data.beta * r**2 / ((1 - r / s) ** 3 * s**3)
    binding0 = 1 / data.trip.section - dot(data.v, data.v) / 2
    energy = data.f / data.n * (data.binding - binding0).widen(2 * potential)
    e = _norm(ecc).widen(data.de)
    if not 0 < e.lo <= e.hi < 1:
        raise ArithmeticError("need eccentric, elliptic endpoints")
    radius = axis * (1 - e)
    pericentre = (square - 2 * radius.square() * energy) / (2 * data.m * e)
    return Impulse(delta, square, pericentre)


if __name__ == "__main__":
    for row in json.loads(box.sample.DATA.read_text()):
        out = impulse(row)
        print(
            row["number"],
            box._signs(out.spin),
            box._signs((out.spin_square, out.pericentre)),
            *[
                (int(x.lo * 10**9 // 1), int(-(-x.hi * 10**9 // 1)))
                for x in (out.spin_square, out.pericentre)
            ],
        )
