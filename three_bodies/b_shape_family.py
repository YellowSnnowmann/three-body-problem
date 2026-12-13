"""Uniform planar family thresholds for note 134.

I read notes 117, 119 and 133. The geometric implications and product
over field embeddings are hand joins in notes 133 and 134. The code
computes the rational constants and checks the square classes exactly.
No external sources are used.
"""

from fractions import Fraction as F
from math import comb, factorial, gcd, lcm

from b_critical_energy import _fraction, _rational_sqrt
from b_family_height import plucker_height


def _integer_masses(masses):
    scale = lcm(*(m.denominator for m in masses))
    integers = tuple(int(m * scale) for m in masses)
    divisor = gcd(*integers)
    return tuple(x // divisor for x in integers)


def _in_field_square_classes(radicand, omega2):
    return any(_rational_sqrt(radicand / s) is not None for s in (F(1), F(3), omega2, 3 * omega2))


def binding_cutoff(masses, gravity, floor, basis):
    """Return a sufficient upper cutoff on δ for a strict hit, or None.

    Use relative coordinates (q1-q0, q2-q0, v1-v0, v2-v0) in two fixed
    axes. The independent rational rows of basis must span the launch.
    With the given masses, gravity and floor, this applies to every rational
    start in that span with 0 < δ < cutoff, where δ = 1 + 2Ed/(GP).
    The function accepts a family and does not check membership of a start.
    """
    masses = tuple(map(_fraction, masses))
    gravity, floor = _fraction(gravity), _fraction(floor)
    if len(masses) != 3 or min(*masses, gravity, floor) <= 0:
        raise ValueError("expected three positive masses, positive gravity and a positive floor")
    basis = tuple(tuple(row) for row in basis)
    height = plucker_height(basis)
    rank = len(basis)
    a, b, c = _integer_masses(masses)
    total = a + b + c
    pair_sum = a * b + a * c + b * c
    if 10 * min(a * b, a * c, b * c) < pair_sum or 5 * pair_sum < total**2:
        return None

    omega2 = gravity * sum(masses) / floor**3
    quadratic = _rational_sqrt(omega2) is not None or _rational_sqrt(omega2 / 3) is not None
    if quadratic and rank > 2:
        return None

    entry_bound = 4 * (omega2.denominator + omega2.numerator)
    wedge_bound = comb(8, rank) * factorial(rank) * entry_bound**rank * height
    cutoff = min(F(1, 10**40), F(1, 6000 * wedge_bound**4))
    if rank < 4:
        return cutoff

    rho2 = F(27 * pair_sum, 4 * total**2)
    rho = _rational_sqrt(rho2)
    if rho is not None and _in_field_square_classes((2 * rho - 1) / 4, omega2):
        return None
    degree = 8 if _in_field_square_classes(rho2, omega2) else 16
    factor = 800 * (4 * total) ** 2 * wedge_bound
    return min(cutoff, F(1, 10**19 * factor**degree))
