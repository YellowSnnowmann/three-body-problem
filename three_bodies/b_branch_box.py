"""Propagate rational boxes for the branch calculation in note 65.

I read _Run in three_body_ellipsoid, the step clearance calculation in
settled_by, b_departure and the interval code in what_could_be_kept_map.
The hand joins are the ellipsoid step proof, its implementation, the
embedding of the initial boxes below, the centre-of-mass translation and
the permanent escape criterion. No external source is used. All input
bounds and computations are rational. This module does not prove that
the true unstable branch reaches any particular initial box.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from math import isqrt
from types import SimpleNamespace

import b_departure
import settled_map
from chemlean import exact, quantity
from what_could_be_kept_map import PAIRS
from what_could_be_kept_map import _Iv as Iv

Box = tuple[tuple[tuple[F, F], ...], ...]


@dataclass(frozen=True)
class Endpoint:
    """Bounds throughout a segment and boxes at its exact physical end time."""

    positions: Box
    velocities: Box
    minimum: F
    time: F
    steps: int
    energy_upper: F
    departure: b_departure.Departure | None


def _fraction(x):
    if type(x) not in (int, F):
        raise TypeError("integers or fractions required")
    return F(x)


def _box(values):
    box = tuple(tuple((_fraction(lo), _fraction(hi)) for lo, hi in row) for row in values)
    if len(box) != 3 or any(lo > hi for row in box for lo, hi in row):
        raise ValueError("three ordered boxes required")
    return box


def _squared_upper(x, y):
    return sum(max(abs(a - d), abs(b - c)) ** 2 for (a, b), (c, d) in zip(x, y, strict=True))


def _energy(masses, positions, velocities, floor):
    """Check the initial clearance and bound every centre-frame energy from above."""
    total = sum(masses)
    energy = F(0)
    for i, j in PAIRS:
        left, right = positions[i], positions[j]
        least = sum(max(0, a - d, c - b) ** 2 for (a, b), (c, d) in zip(left, right, strict=True))
        if least <= floor**2:
            raise ArithmeticError("initial box does not clear the floor")
        distance = Iv(_squared_upper(left, right)).root().hi
        speed2 = _squared_upper(velocities[i], velocities[j])
        energy += masses[i] * masses[j] * (speed2 / (2 * total) - 1 / distance)
    return energy


@cache
def _program():
    """Load just the integrator, using the same cuts as settled_map."""
    settled_map._load("three_body_fates", settled_map.CUT)
    ell = SimpleNamespace(**settled_map._load("three_body_ellipsoid", settled_map.CUT).names)

    class Tracked(ell._Run):
        """Keep the pairs of the accepted step, as in settled_by._Watched."""

        def _expand(self, h):
            data = super()._expand(h)
            self.pairs = data[0]
            return data

    return ell, Tracked


def _centres(box):
    return tuple(tuple((lo + hi) / 2 for lo, hi in row) for row in box)


def _radii(box):
    return tuple(tuple((hi - lo) / 2 for lo, hi in row) for row in box)


def _seed(run, positions, velocities):
    """Add a diagonal cover in the solver's scaled Jacobi coordinates.

    The stored arrows are 0 to 1 and 0 to 2, each rounded down in units
    of 2^-bits. The first Jacobi error therefore costs one such unit in
    addition to the two input radii. In the second Jacobi error the two
    rounding errors enter with coefficients 1 and -part, so one unit still
    suffices. Initially h = 1. If |e_i| <= b_i then Cauchy gives
    (c.e)^2 <= len(e) sum_i c_i^2 b_i^2. Round each diagonal addition up.
    """
    weight = run.part
    length = run.length.value
    speed = length / run.time.value
    one = F(1, 1 << run.bits)
    bounds = []
    for radii, unit in ((positions, length), (velocities, speed)):
        a, b, c = radii
        bounds.extend(run.scales[0] * ((x + y) / unit + one) for x, y in zip(a, b, strict=True))
        bounds.extend(
            run.scales[1] * (((1 - weight) * x + weight * y + z) / unit + one)
            for x, y, z in zip(a, b, c, strict=True)
        )
    for i, bound in enumerate(bounds):
        diagonal = (len(bounds) << run.fine) * bound**2
        run.errors[i][i] += -(-diagonal // 1)


def _advance(run, ell):
    """Take an adaptive step, truncating at the exact dyadic horizon one."""
    remaining = 1 - run.passed
    log = run._guess() if run.next is None else run.next
    top, down = ell._as_step(log)
    if F(top, 1 << down) <= remaining:
        run.step()
        return
    for _ in range(40 + run.bits // 16):
        try:
            run.step((remaining.numerator, remaining.denominator.bit_length() - 1))
            return
        except ell._Long:
            remaining /= 2
    raise ArithmeticError("unable to finish the last step")


def _unpack(bodies, masses, time, positions, velocities):
    """Allow for the uncertainty in the free centre-of-mass motion."""

    def centre(radii):
        return tuple(
            sum(m * x for m, x in zip(masses, row, strict=True)) / sum(masses)
            for row in zip(*radii, strict=True)
        )

    dv = centre(velocities)
    dx = tuple(a + time * b for a, b in zip(centre(positions), dv, strict=True))

    def bounds(key, error):
        return tuple(
            tuple((z.least - r, z.most + r) for z, r in zip(getattr(body, key), error, strict=True))
            for body in bodies
        )

    return bounds("place", dx), bounds("velocity", dv)


def _departure(masses, positions, velocities, energy, floor):
    # An exact centre trajectory alone would give the wrong initial energy.
    p, v = ([[Iv(a, b) for a, b in row] for row in box] for box in (positions, velocities))
    for k in range(3):
        result = b_departure._trial(masses, p, v, energy, k, floor)
        if result is not None:
            return result
    return None


def propagate(masses, positions, velocities, time, *, bits=160, floor=F(1, 1000)):
    """Enclose every trajectory of the initial boxes through the specified time.

    Each box has three rows of (lower, upper) rational coordinate pairs.
    The masses are exact and G is one. A successful return certifies strict
    separation above floor through time, even if departure is None.
    """
    masses = tuple(map(_fraction, masses))
    time, floor = map(_fraction, (time, floor))
    if len(masses) != 3 or min(*masses, time, floor) <= 0:
        raise ValueError("three positive masses, positive time and floor required")
    if type(bits) is not int or bits < 64:
        raise ValueError("at least 64 bits required")
    positions, velocities = map(_box, (positions, velocities))
    dims = {len(row) for row in positions + velocities}
    if len(dims) != 1 or not dims <= {2, 3}:
        raise ValueError("common dimension two or three required")
    energy = _energy(masses, positions, velocities, floor)
    ell, tracked = _program()
    metre, second = quantity("1 m"), quantity("1 s")
    # The solver accepts exact units. With this time unit every requested
    # physical endpoint has solver time one, reachable by dyadic steps.
    units = SimpleNamespace(length=metre, time=exact(time) * second)
    centres = zip(masses, _centres(positions), _centres(velocities), strict=True)
    bodies = [
        ell.body(
            exact(m) * quantity("1 kg"),
            [exact(x) * metre for x in p],
            [exact(x) * metre / second for x in v],
        )
        for m, p, v in centres
    ]
    errors = _radii(positions), _radii(velocities)
    with ell._keep(bits):
        run = tracked(bodies, quantity("1 m^3 kg^-1 s^-2"), bits, like=units)
        _seed(run, *errors)
        minimum = None
        while run.passed < 1:
            _advance(run, ell)
            # _one checks the error is less than 1/256 of each polynomial arrow.
            # pair.least bounds its squared length in the pair's own units.
            gap = min(
                F(255 * isqrt(pair.least << 64), 256 << 64) / F(2) ** pair.closer
                for pair in run.pairs
            )
            minimum = gap if minimum is None else min(minimum, gap)
            if minimum <= floor:
                raise ArithmeticError(f"unproved separation at step {run.steps}")
        if run.clock().value != time:
            raise ArithmeticError("missed the requested physical time")
        p, v = _unpack(run.now(), masses, time, *errors)
    departure = _departure(masses, p, v, energy, floor)
    return Endpoint(p, v, minimum, time, run.steps, energy, departure)
