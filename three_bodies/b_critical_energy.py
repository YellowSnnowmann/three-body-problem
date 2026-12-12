"""Exact sign test for the fixed critical energy-angular momentum expression.

The proof that irrational pair distances cannot yield equality when spin is
nonzero is a hand join: the positive inverse-distance coefficients are grouped
by rational square class. This module supplies the exact comparison only.
"""

from fractions import Fraction as F
from math import isqrt

CRITICAL_I = F(32549, 168100)


def _fraction(value):
    if type(value) not in (int, F):
        raise TypeError("integers or fractions required")
    return F(value)


def _rational_sqrt(value):
    """Return the exact rational square root, or None if it is irrational."""
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if numerator**2 == value.numerator and denominator**2 == value.denominator:
        return F(numerator, denominator)
    return None


def compare(rows):
    """Return the sign of E*|L|² + I³/2 for three exact 3D states.

    Rows have the form ``(mass, position, velocity)``. Energy and angular
    momentum are computed in the centre-of-mass frame. Distances and all
    other input data are exact rationals; irrational square roots are enclosed
    with increasingly fine rational bounds until the sign is determined.
    """
    if len(rows) != 3:
        raise ValueError("exactly three bodies required")
    masses, positions, velocities = [], [], []
    for row in rows:
        if len(row) != 3:
            raise ValueError("each row needs mass, position and velocity")
        mass, position, velocity = row
        mass = _fraction(mass)
        if mass <= 0:
            raise ValueError("masses must be positive")
        if len(position) != 3 or len(velocity) != 3:
            raise ValueError("positions and velocities must be three-dimensional")
        masses.append(mass)
        positions.append(tuple(map(_fraction, position)))
        velocities.append(tuple(map(_fraction, velocity)))

    total = sum(masses)
    centre = tuple(
        sum(masses[i] * positions[i][axis] for i in range(3)) / total for axis in range(3)
    )
    drift = tuple(
        sum(masses[i] * velocities[i][axis] for i in range(3)) / total for axis in range(3)
    )
    rel_p = [tuple(p[a] - centre[a] for a in range(3)) for p in positions]
    rel_v = [tuple(v[a] - drift[a] for a in range(3)) for v in velocities]

    angular = [F(0), F(0), F(0)]
    kinetic = F(0)
    for mass, p, v in zip(masses, rel_p, rel_v, strict=True):
        kinetic += mass * sum(component**2 for component in v) / 2
        cross = (
            p[1] * v[2] - p[2] * v[1],
            p[2] * v[0] - p[0] * v[2],
            p[0] * v[1] - p[1] * v[0],
        )
        for axis in range(3):
            angular[axis] += mass * cross[axis]
    spin2 = sum(component**2 for component in angular)
    constant = CRITICAL_I**3 / 2

    pairs = []
    potential_terms = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        squared = sum((rel_p[i][a] - rel_p[j][a]) ** 2 for a in range(3))
        if squared == 0:
            raise ValueError("coincident bodies")
        coefficient = masses[i] * masses[j]
        distance = _rational_sqrt(squared)
        pairs.append((coefficient, squared, distance))
        if distance is not None:
            potential_terms.append(coefficient / distance)

    if spin2 == 0:
        return 1

    if all(distance is not None for _, _, distance in pairs):
        energy = kinetic - sum(potential_terms)
        value = energy * spin2 + constant
        return (value > 0) - (value < 0)

    # At each precision, enclose every inverse distance. The interval for the
    # target is nested and converges to the exact value.
    bits = 8
    while any(
        distance is None and squared * (1 << (2 * bits)) < 1 for _, squared, distance in pairs
    ):
        bits *= 2
    while True:
        scale = 1 << bits
        potential_lo = F(0)
        potential_hi = F(0)
        for coefficient, squared, distance in pairs:
            if distance is not None:
                low = high = coefficient / distance
            else:
                root_floor = isqrt((squared.numerator * scale**2) // squared.denominator)
                root_lo = F(root_floor, scale)
                root_hi = F(root_floor + 1, scale)
                low = coefficient / root_hi
                high = coefficient / root_lo
            potential_lo += low
            potential_hi += high
        value_lo = (kinetic - potential_hi) * spin2 + constant
        value_hi = (kinetic - potential_lo) * spin2 + constant
        if value_lo > 0:
            return 1
        if value_hi < 0:
            return -1
        bits *= 2
