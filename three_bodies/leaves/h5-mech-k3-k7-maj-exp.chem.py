"""Exact expansion of the k3 majorant for the k7 turn time (leaf h5-mech-k3-k7-maj-exp).

The obligation is the polynomial identity behind the sharp majorant of
h4-k7-clock-lifted-hit section 6.3, equation (16):

    u (1 + (A + 8 lam u) + 2 (A + 8 lam u)^2)
        = (1 + A + 2 A^2) u + (8 lam + 32 A lam) u^2 + 128 lam^2 u^3,

where A stands for the eccentricity-drift constant and u = 1 - e cos(theta).
In the parent's notation the three coefficients are

    c1 = 1 + A + 2 A^2,   c2 = 8 lam + 32 A lam,   c3 = 128 lam^2,

so the identity says u (1 + y + 2 y^2) = c1 u + c2 u^2 + c3 u^3 with
y = A + 8 lam u.  It is exact polynomial algebra in the symbols u, A, lam:
no inequality direction, no hypothesis, no integral, and no float.

Joins by reading (no program checks them):
  1. The parent applies the identity to y = A + 8 lam u with 0 <= y <= 1/2,
     where the bound 1/(1-y) <= 1 + y + 2 y^2 holds.  That inequality is
     checked separately in h4-k7-clock-lifted-hit.chem.py
     (one_over_one_minus_y_below_quadratic).  It is not needed for the
     identity proved here: the identity holds for every u, A, lam.
No outside source was read.  Every step is exact.
"""

from chemlean import *


@theorem
def square_of_the_increment():
    """(A + 8 lam u)^2 = A^2 + 16 A lam u + 64 lam^2 u^2."""
    u, A, lam = (unknown(n) for n in ("u", "A", "lam"))
    return show((A + 8 * lam * u) ** 2 == A**2 + 16 * A * lam * u + 64 * lam**2 * u**2)


@theorem
def bracket_is_c1_c2_c3():
    """1 + (A + 8 lam u) + 2 (A + 8 lam u)^2
    = (1 + A + 2 A^2) + (8 lam + 32 A lam) u + 128 lam^2 u^2."""
    u, A, lam = (unknown(n) for n in ("u", "A", "lam"))
    return show(
        1 + (A + 8 * lam * u) + 2 * (A + 8 * lam * u) ** 2
        == (1 + A + 2 * A**2) + (8 * lam + 32 * A * lam) * u + 128 * lam**2 * u**2
    )


@theorem
def maj_expansion():
    """The k3 obligation, exactly:
    u (1 + (A + 8 lam u) + 2 (A + 8 lam u)^2)
    = (1 + A + 2 A^2) u + (8 lam + 32 A lam) u^2 + 128 lam^2 u^3."""
    u, A, lam = (unknown(n) for n in ("u", "A", "lam"))
    return show(
        u * (1 + (A + 8 * lam * u) + 2 * (A + 8 * lam * u) ** 2)
        == (1 + A + 2 * A**2) * u + (8 * lam + 32 * A * lam) * u**2 + 128 * lam**2 * u**3
    )
