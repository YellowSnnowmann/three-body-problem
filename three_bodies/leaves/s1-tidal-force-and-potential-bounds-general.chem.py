"""Leaf s1-tidal-force-and-potential-bounds-general: the exact polynomial and mass-fraction steps.

Only the scalar algebra of the hand proof is checked here. The analysis (Taylor with remainder along
the segment, the Gegenbauer expansion of (1+2ct+t^2)^(-3/2), the potential Phi) is in the .md file.

Joins made by reading (no program here checks them):
- J1. That the vector formulas written in the two derivative-norm theorems are D^2F[h,h] and
  D^3F[h,h,h]/6 for F(z) = z/|z|^3 is a hand computation (differentiation and the Gegenbauer
  expansion). The programs now write those vector formulas and check their squared norms, but the
  identification of the formulas with the derivatives stays a read join.
- J1b. The derivative norms are checked at the representative unit pair z = e1,
  h = (c, sqrt(1-c^2), 0). Every unit pair z, h with z.h = c is a rotation of that one, and both
  the dot product and the norm are rotation invariant; that invariance is a read join.
- J2. The Taylor integral remainders and the segment geometry |Y+sq| >= (1-theta) R are hand.
- J3. Mass fractions: l1 = m2/M, l2 = m1/M, l1 + l2 = 1, delta = l2 - l1 = (m1-m2)/M.
Sources: textbook Taylor and Gegenbauer generating function; not read in a text, derived by hand.
"""

from chemlean import *

_c = unknown("c")
_l1 = unknown("l1")
_l2 = unknown("l2")


@theorem
def second_derivative_norm_squared_is_at_most_36():
    """|D^2F[h,h]|^2 = 45c^4 - 18c^2 + 9 <= 36 for |c| <= 1 (z, h unit), equality at c = +-1."""
    with given(_c * _c <= 1, _c * _c >= 0):
        # The representative unit pair z = e1, h = c e1 + sqrt(1-c^2) e2 has z.h = c.
        z = vector(1, 0, 0)
        h = vector(_c, sqrt(1 - _c * _c), 0)
        d2 = h * (-6 * _c) + z * (15 * _c * _c - 3)
        show(norm_squared(d2) == 45 * _c**4 - 18 * _c**2 + 9)
        return show(45 * _c**4 - 18 * _c**2 + 9 <= 36)


@theorem
def second_derivative_polynomial_identity():
    """36 - (45c^4 - 18c^2 + 9) = 9 (1 - c^2)(5 c^2 + 3)."""
    return 36 - (45 * _c**4 - 18 * _c**2 + 9) == 9 * (1 - _c**2) * (5 * _c**2 + 3)


@theorem
def third_derivative_polynomial_identity():
    """With C2 = (15c^2-3)/2 and C3 = (15c-35c^3)/2 (coefficients of t^2, t^3 of (1+2ct+t^2)^(-3/2)):
    16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1-c^2)(35c^4 + 2c^2 + 11)."""
    c2 = (15 * _c**2 - 3) / 2
    c3 = (15 * _c - 35 * _c**3) / 2
    return 16 - (c3**2 + 2 * _c * c3 * c2 + c2**2) == exact("5/4") * (1 - _c**2) * (
        35 * _c**4 + 2 * _c**2 + 11
    )


@theorem
def third_derivative_norm_squared_is_at_most_16():
    """C3^2 + 2c C3 C2 + C2^2 <= 16 for |c| <= 1, so |D^3F[h,h,h]| = 6 sqrt(...) <= 24."""
    with given(_c * _c <= 1, _c * _c >= 0):
        # Same representative unit pair; the t^3 coefficient of F(z+th) is C3 z + C2 h.
        z = vector(1, 0, 0)
        h = vector(_c, sqrt(1 - _c * _c), 0)
        c2 = (15 * _c**2 - 3) / 2
        c3 = (15 * _c - 35 * _c**3) / 2
        d3 = z * c3 + h * c2
        show(norm_squared(d3) == c3**2 + 2 * _c * c3 * c2 + c2**2)
        return show(c3**2 + 2 * _c * c3 * c2 + c2**2 <= 16)


@theorem
def mass_fraction_facts():
    """l1,l2 > 0, l1+l2 = 1 give: l1 l2 <= 1/4, l1^2+l2^2 = 1-2 l1 l2 <= 1, l1^3+l2^3 = 1-3 l1 l2 <= 1,
    l2^2 - l1^2 = delta = l2 - l1, |delta| < 1, l2 l1^2 + l1 l2^2 = l1 l2."""
    with given(_l1 > 0, _l2 > 0, _l1 + _l2 == 1):
        a = show(_l1 * _l2 <= exact("1/4"))
        b = show(_l1**2 + _l2**2 <= 1)
        d = show(_l1**3 + _l2**3 <= 1)
        e = show(_l2**2 - _l1**2 == _l2 - _l1)
        f = show(_l2 * _l1**2 + _l1 * _l2**2 == _l1 * _l2)
        g = show(_l2 - _l1 < 1)
        h = show(_l1 - _l2 < 1)
    return a and b and d and e and f and g and h


@theorem
def constants_at_theta_one_half():
    """With theta = 1/2, 1/(1-theta)^k = 2^k: C1 = 2*8 = 16, C2 = 3*16 = 48, C3 = (3/4)*16 = 12,
    C4 = 8, C5 = 48, C2oct = 4*32 = 128 (times m3 or m_tot)."""
    th = exact("1/2")
    return (
        2 / (1 - th) ** 3 == 16
        and 3 / (1 - th) ** 4 == 48
        and exact("3/4") / (1 - th) ** 4 == 12
        and 1 / (1 - th) ** 3 == 8
        and 4 / (1 - th) ** 5 == 128
    )


@theorem
def taylor_remainder_and_segment_steps():
    """Named sorry for the analytic part, proved by hand in the .md (sections 3 to 6): the Taylor
    remainders along the segment, the bound |Y+sq| >= (1-theta)R, the potential Phi, and Banach-free
    gradient estimate for Psi*. Nothing here checks them."""
    return sorry(
        "Taylor with integral remainder for F(z)=z/|z|^3 along the segment, with the norms 2, 6, 24"
    )
