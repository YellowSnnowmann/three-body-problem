"""Taylor steps in the radial coordinates of notes 67 and 138.

I read notes 65, 67, 68 and 113. The force projection, complex-time disc,
tail and propagation of endpoint errors are hand joins in note 138. The
scalar product rules are in b_euler_refine.totum.py. No external sources.
"""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt

from b_euler_phase import INERTIA, MASSES, SECOND_INERTIA, SHAPE, XI


class _Series:
    """Coefficient balls in units 1/unit, evaluated in topological order."""

    def __init__(self, ops, unit, rule=None):
        self.ops = ops
        self.unit = unit
        self.terms = []
        if rule:
            ops.append((self.terms, rule))

    def _new(self, rule):
        return _Series(self.ops, self.unit, rule)

    def __add__(self, other):
        def add(n):
            a, e = self.terms[n]
            b, f = other.terms[n]
            return a + b, e + f

        return self._new(add)

    def __sub__(self, other):
        def subtract(n):
            a, e = self.terms[n]
            b, f = other.terms[n]
            return a - b, e + f

        return self._new(subtract)

    def scale(self, scalar):
        p, q = scalar.numerator, scalar.denominator

        def scaled(n):
            a, e = self.terms[n]
            return a * p // q, (e * abs(p) + q - 1) // q + (q != 1)

        return self._new(scaled)

    def __mul__(self, other):
        def product(n):
            value = error = 0
            for (a, e), (b, f) in zip(self.terms, reversed(other.terms), strict=True):
                value += a * b
                error += abs(a) * f + (abs(b) + f) * e
            return value // self.unit, error // self.unit + 2

        return self._new(product)

    def inverse_power(self, power):
        """Return a^(-power/2) for power 2 or 3, using 2ab' + power a'b = 0."""
        unit = self.unit

        def coefficient(n):
            a0, e0 = self.terms[0]
            if n == 0:
                if a0 <= e0:
                    raise ArithmeticError("power series has no positive constant bound")

                def lower(x):
                    return isqrt(unit ** (power + 2) // x**power)

                lo, hi = lower(a0 + e0), lower(a0 - e0) + 1
                return lo, hi - lo

            value = error = 0
            for i, ((a, e), (b, f)) in enumerate(
                zip(self.terms[1:], reversed(result.terms), strict=True), 1
            ):
                weight = 2 * n + (power - 2) * i
                value -= weight * a * b
                error += weight * (abs(a) * f + (abs(b) + f) * e)
            centre, remainder = divmod(value, 2 * n * a0)
            error += remainder + 2 * n * abs(centre) * e0
            return centre, error // (2 * n * (a0 - e0)) + 1

        result = self._new(coefficient)
        return result


def _rates(state):
    """Return derivatives in scaled physical time, with angular momentum I."""
    d, radial, x, y, p, q = state[:6]
    spatial = len(state) == 10
    if spatial:
        height, speed, tilt, tilt_speed = state[6:]
    one = d._new(lambda n: (0 if n else d.unit, 0))
    r = one + d
    inverse_r = r.inverse_power(2)
    spin = x * (q + x) - y * (p - y)
    j = (one - spin.scale(SECOND_INERTIA / INERTIA)) * inverse_r
    omega = j * inverse_r
    common = shape_x = shape_y = common_z = shape_z = one.scale(0)
    for i, k in combinations(range(3), 2):
        a, b = XI[k] - XI[i], SHAPE[k] - SHAPE[i]
        dx = r.scale(a) + x.scale(b)
        dy = y.scale(b)
        squared = dx * dx + dy * dy
        if spatial:
            dz = height.scale(a) + tilt.scale(b)
            squared = squared + dz * dz
        inverse_cube = squared.inverse_power(3)
        fx, fy = dx * inverse_cube, dy * inverse_cube
        mass = MASSES[i] * MASSES[k]
        common = common - fx.scale(mass * a / INERTIA)
        shape_x = shape_x - fx.scale(mass * b / SECOND_INERTIA)
        shape_y = shape_y - fy.scale(mass * b / SECOND_INERTIA)
        if spatial:
            fz = dz * inverse_cube
            common_z = common_z - fz.scale(mass * a / INERTIA)
            shape_z = shape_z - fz.scale(mass * b / SECOND_INERTIA)
    drift = omega - one
    rates = (
        radial,
        common + j * omega,
        p + drift * y,
        q - drift * x,
        shape_x + x + q.scale(2) + drift * q,
        shape_y + y - p.scale(2) - drift * p,
    )
    if spatial:
        return (*rates, speed, common_z, tilt_speed, shape_z)
    return rates


def _step(start, order, bits):
    """Enclose the degree-order Taylor sum at time 2 about a rational point."""
    unit = 1 << bits
    ops = []
    state = tuple(_Series(ops, unit) for _ in start)
    rates = _rates(state)
    for z, x in zip(state, start, strict=True):
        centre, remainder = divmod(x.numerator * unit, x.denominator)
        z.terms.append((centre, int(bool(remainder))))

    for n in range(order):
        for terms, rule in ops:
            terms.append(rule(n))
        # One step has time 2. Gather all rates before extending any input series.
        values = [v.terms[n] for v in rates]
        for z, (a, e) in zip(state, values, strict=True):
            centre, remainder = divmod(2 * a, n + 1)
            z.terms.append((centre, (2 * e + remainder + n) // (n + 1)))

    end = tuple(F(sum(a for a, _ in z.terms), unit) for z in state)
    error = F(max(sum(e for _, e in z.terms) for z in state), unit)
    return end, error


def step(start, tolerance):
    """Enclose the true time-two endpoint with maximum error at most tolerance."""
    if len(start) not in (6, 10) or any(type(x) not in (F, int) for x in start):
        raise TypeError("six or ten rational entries required")
    if type(tolerance) not in (F, int):
        raise TypeError("positive rational tolerance required")
    if tolerance <= 0:
        raise ValueError("positive rational tolerance required")
    if max(map(abs, start)) > F(1, 10**36):
        raise ValueError("outside the time disc estimate")
    tolerance = F(tolerance)
    order = 1
    while F(1, 7 * 10**15 * 8**order) > tolerance / 2:
        order += 1
    bits = 3 * order + 144
    while True:
        end, error = _step(start, order, bits)
        if error <= tolerance / 2:
            return end
        bits *= 2
