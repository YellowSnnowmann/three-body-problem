"""Exact rational family for the forced-pair example in note 95.

The construction and its equal-energy and equal-spin comparisons are joined
by reading in note 95; the joins are not checked by this program. This module
computes the initial data and parameters; it supplies no theorem verdict or
threshold. No external sources are used.
"""

from fractions import Fraction
from math import isqrt


def family(n, aligned, d=Fraction(1, 1000)):
    """Return the exact three-body state and parameters for note 95.

    The pair's relative position and velocity are ``q=position2-position1``
    ``=(g**2, 0)`` and ``u=velocity2-velocity1``
    ``=(-s*c/(P*g), 1/g)``, where ``s`` is 1 for aligned and -1 otherwise.
    The pair centre is at rest at the origin. The outer body has position
    ``Y=(P, 0)`` and velocity ``V=(-e/n, 1/n)``. Positions are scaled by d;
    velocities are not. All masses and parameters are exact rationals.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    if not isinstance(aligned, bool):
        raise TypeError("aligned must be a bool")
    if isinstance(d, bool) or not isinstance(d, int | Fraction):
        raise TypeError("d must be a rational number")
    d = Fraction(d)
    if d <= 0:
        raise ValueError("d must be positive")

    P = Fraction(4 * n**2, 3)
    e = Fraction(1, 2)
    c = Fraction(5, 16)
    D = 2 * c
    g = 1 + D / (2 * P)
    sign = 1 if aligned else -1
    q = (g**2, Fraction(0))
    u = (-sign * c / (P * g), 1 / g)

    rows = [
        (d * Fraction(3, 4), (-d * q[0] / 4, -d * q[1] / 4), (-u[0] / 4, -u[1] / 4)),
        (
            d * Fraction(1, 4),
            (3 * d * q[0] / 4, 3 * d * q[1] / 4),
            (3 * u[0] / 4, 3 * u[1] / 4),
        ),
        (d * Fraction(1, 3), (d * P, Fraction(0)), (-e / n, Fraction(1, n))),
    ]
    return {"rows": rows, "P": P, "g": g, "c": c, "e": e, "D": D}


def resonant(n, d=Fraction(1, 1000)):
    """Return the exact rational resonant family used for asymptotic analysis.

    Here ``q=position2-position1`` is ``(g**2, 0, 0)`` and
    ``u=velocity2-velocity1`` is ``(0, C/g, S/g)``. The outer body, masses
    and position scaling match :func:`family`. This function constructs
    initial data only and gives no theorem verdict or threshold. Its
    asymptotic purpose and comparison joins are by reading in note 95.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    if isinstance(d, bool) or not isinstance(d, int | Fraction):
        raise TypeError("d must be a rational number")
    d = Fraction(d)
    if d <= 0:
        raise ValueError("d must be positive")

    P = Fraction(4 * n**2, 3)
    e = Fraction(1, 2)
    g = 1 + Fraction(1, n * isqrt(n))
    t = Fraction(isqrt(3 * n * n) - isqrt(2 * n * n), n)
    C = (1 - t**2) / (1 + t**2)
    S = 2 * t / (1 + t**2)
    q = (g**2, Fraction(0), Fraction(0))
    u = (Fraction(0), C / g, S / g)

    rows = [
        (
            d * Fraction(3, 4),
            (-d * q[0] / 4, -d * q[1] / 4, -d * q[2] / 4),
            (-u[0] / 4, -u[1] / 4, -u[2] / 4),
        ),
        (
            d * Fraction(1, 4),
            (3 * d * q[0] / 4, 3 * d * q[1] / 4, 3 * d * q[2] / 4),
            (3 * u[0] / 4, 3 * u[1] / 4, 3 * u[2] / 4),
        ),
        (
            d * Fraction(1, 3),
            (d * P, Fraction(0), Fraction(0)),
            (-e / n, Fraction(1, n), Fraction(0)),
        ),
    ]
    return {"rows": rows, "P": P, "g": g, "e": e, "C": C, "S": S}
