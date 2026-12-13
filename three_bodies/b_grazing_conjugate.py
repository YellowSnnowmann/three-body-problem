"""Exact certificate for a strictly positive energy conjugate, note 140.

I read ``b_level_radicals.py`` for rational square-class relations and
``what_could_be_kept_map.py`` for outward interval bounds. Enumerating the
compatible sign changes and using a positive conjugate as a certificate are
hand joins to note 140. No external sources are used.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

from what_could_be_kept_map import PAIRS, _Iv


def _fraction(value, name):
    if type(value) not in (int, F):
        raise TypeError(f"{name} must be an integer or Fraction")
    return F(value)


def _square(value):
    """Whether a positive rational is a square in Q, using integer roots."""
    return (
        value >= 0
        and isqrt(value.numerator) ** 2 == value.numerator
        and isqrt(value.denominator) ** 2 == value.denominator
    )


def _allowed_signs(squared_distances):
    """Enumerate root signs satisfying every rational square-class relation."""
    relations = []
    for mask in range(1, 1 << len(squared_distances)):
        indices = tuple(i for i in range(len(squared_distances)) if mask & (1 << i))
        radicand = F(1)
        for index in indices:
            radicand *= squared_distances[index]
        if _square(radicand):
            relations.append(indices)

    for signs in product((-1, 1), repeat=len(squared_distances)):
        if all(prod(signs[index] for index in relation) == 1 for relation in relations):
            yield signs


def positive_conjugate(rows):
    """Return True if some rationally allowed conjugate total energy is positive.

    Rows are ``(mass, position, velocity)`` with three bodies in a shared
    two- or three-dimensional coordinate system and G=1. False is
    inconclusive: it does not assert that no positive conjugate exists.
    """
    try:
        rows = tuple(rows)
    except TypeError as exc:
        raise ValueError("expected three mass-position-velocity rows") from exc
    if len(rows) != 3:
        raise ValueError("expected exactly three bodies")

    masses, positions, velocities = [], [], []
    dimensions = set()
    for row in rows:
        try:
            if len(row) != 3:
                raise ValueError("each row must contain mass, position and velocity")
            mass, position, velocity = row
            position, velocity = tuple(position), tuple(velocity)
        except TypeError as exc:
            raise ValueError("each row must contain vector position and velocity") from exc
        mass = _fraction(mass, "mass")
        if mass <= 0:
            raise ValueError("masses must be positive")
        if len(position) != len(velocity) or len(position) not in (2, 3):
            raise ValueError("positions and velocities need a shared dimension of two or three")
        dimensions.add(len(position))
        positions.append(tuple(_fraction(x, "position coordinate") for x in position))
        velocities.append(tuple(_fraction(x, "velocity coordinate") for x in velocity))
        masses.append(mass)
    if len(dimensions) != 1:
        raise ValueError("all bodies must use one common dimension")

    total_mass = sum(masses)
    centre_velocity = tuple(
        sum(masses[i] * velocities[i][axis] for i in range(3)) / total_mass
        for axis in range(next(iter(dimensions)))
    )
    kinetic = sum(
        (
            mass
            * sum(
                (component - centre_velocity[axis]) ** 2 for axis, component in enumerate(velocity)
            )
            / 2
            for mass, velocity in zip(masses, velocities, strict=True)
        ),
        F(0),
    )

    squared_distances = []
    weights = []
    inverse_roots = []
    for i, j in PAIRS:
        squared = sum((a - b) ** 2 for a, b in zip(positions[i], positions[j], strict=True))
        if not squared:
            raise ValueError("coincident bodies are not allowed")
        squared_distances.append(squared)
        weights.append(masses[i] * masses[j])
        inverse_roots.append(_Iv(1 / squared).root())

    for signs in _allowed_signs(squared_distances):
        energy = _Iv(kinetic)
        for sign, weight, inverse_root in zip(signs, weights, inverse_roots, strict=True):
            energy = energy - sign * weight * inverse_root
        if energy.lo > 0:
            return True
    return False
