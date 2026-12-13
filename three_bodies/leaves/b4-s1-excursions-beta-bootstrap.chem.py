"""Leaf b4-s1-excursions-beta-bootstrap (node S1, group s1-excursions, residual s1-excursions-r21).

Discharges the named sorry `leg_time_integral` of r2-g1-drift-bootstrap-nohit.

Claim, proved by hand in the .md (section 2), by the split at x = 1/2 and rational
majorants:

    for 0 < x0 <= 1,   int_{x0}^1 x^(-5/2) (1-x)^(-1/2) dx <= 9 x0^(-3/2).

chemlean has no integrals, so this program checks the *scalar* content of the hand proof:
the rational majorants the split needs, the exact value of 2 sqrt2, and the closure in the
single variable z = x0^(-3/2) >= 1. The two elementary integral evaluations are hand joins.

Joins (no program checks them; the .md lists them with their sources):
  J1  int x^(-5/2) dx = -(2/3) x^(-3/2) and int (1-x)^(-1/2) dx = -2 (1-x)^(1/2)  (FTC);
  J2  the Riemann integral is monotone: 0 <= f <= g on [a,b] gives int f <= int g;
  J3  the substitution R = B x and the B^(+-3/2) cancellation in the bootstrap leg
      integral (parent leaf r2-g1-drift-bootstrap-nohit, section 4).

No float is used. The float supremum 2 sqrt2 / 3 quoted in the parent leaf is evidence
only, not used.
"""

from fractions import Fraction

from chemlean import *


def _sqrt2():
    """The exact square root of two, as an amplitude: turn(1/8) + turn(-1/8) = sqrt2."""
    return turn(1 / 8) + turn(-1 / 8)


# ---- 1. The exact facts the two cases reduce to --------------------------------------------------


@theorem
def sqrt2_is_exact():
    """(turn(1/8) + turn(-1/8))^2 = 2, so the object below is exactly the square root of two."""
    r = _sqrt2()
    return r * r == 2


@theorem
def two_sqrt2_le_three():
    """2 sqrt2 <= 3, since both sides are positive and (2 sqrt2)^2 = 8 <= 9 = 3^2."""
    r = _sqrt2()
    return 2 * r <= 3 and 8 <= 9


@theorem
def two_sqrt2_over_three_le_one():
    """(2 sqrt2)/3 <= 1, the case-A coefficient bound, since 2 sqrt2 <= 3."""
    r = _sqrt2()
    return 2 * r <= 3


@theorem
def sixteen_over_three_le_eight():
    """16/3 <= 8, the case-A constant bound, since 16 <= 24."""
    return Fraction(16, 3) <= 8 and 16 <= 24


# ---- 2. The closure in z = x0^(-3/2) >= 1 --------------------------------------------------------

x0 = unknown("x0", above=0)
z = unknown("z", above=0)
c = unknown("c", above=0)
d = unknown("d", above=0)


@theorem
def z_is_at_least_one():
    """z = x0^(-3) >= 1 for 0 < x0 <= 1 (z = x0^(-3/2) squared, both positive)."""
    with given(x0 > 0, x0 <= 1, z == x0 ** (-3)):
        return show(z >= 1)


@theorem
def case_hi_closure():
    """Case x0 <= 1/2: F <= c z + 16/3 with c = (2 sqrt2)/3 <= 1 and z >= 1 gives F <= 9 z."""
    with given(c <= 1, c > 0, z >= 1):
        return show(c * z + Fraction(16, 3) <= 9 * z)


@theorem
def case_lo_closure():
    """Case x0 > 1/2: F <= d z with d = 2 sqrt2 <= 3 and z >= 0 gives F <= 9 z."""
    with given(d <= 3, d > 0, z >= 0):
        return show(d * z <= 9 * z)


# ---- 3. The two-leg constant c3 = 18 / sqrt(mt) --------------------------------------------------

mt = unknown("mt", above=0)


@theorem
def two_legs_constant():
    """Each leg gives 9 S^(-3/2)/sqrt(mt); two legs give c3/sqrt(mt) with c3 = 18."""
    with given(mt > 0):
        return show(9 / sqrt(mt) + 9 / sqrt(mt) == 18 / sqrt(mt)) and show(2 * 9 == 18)
