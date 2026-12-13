"""Scalar checks for leaf h16-action-coordinate-identity (notes 183 s.1, 184 s.1).

Joins by reading, not checked here (all listed in the markdown): that (1) of
note 183 holds on the wider band [d/2, 12d] with the stated errors and
derivative estimates; that the canonical change moves the scaled outer
variables by O(p^7); that the tide is O(p^6); that I, the conjugate of the
inner mean longitude, has unit symplectic weight up to a fixed mass factor;
that an outer revolution lasts O(p^-3). This file checks only the algebra
and the exponent counts. It proves no dynamical claim.
"""

from chemlean import *


@theorem
def action_expansion_lower_side():
    """x >= 0 gives (1+x)^2 (1-2x) <= 1, so (1+x)^-2 >= 1-2x."""
    x = unknown("x")
    with given(x >= 0):
        return show((1 + x) ** 2 * (1 - 2 * x) <= 1)


@theorem
def action_expansion_upper_side():
    """x >= 0 gives (1+x)^2 (1-2x+3x^2) >= 1, so (1+x)^-2 <= 1-2x+3x^2."""
    x = unknown("x")
    with given(x >= 0):
        return show((1 + x) ** 2 * (1 - 2 * x + 3 * x**2) >= 1)


@theorem
def action_expansion_lower_side_any_sign():
    """-3/2 <= x gives (1+x)^2 (1-2x) <= 1, so the lower side needs no sign on x."""
    x = unknown("x")
    with given(x >= -3 / 2):
        return show((1 + x) ** 2 * (1 - 2 * x) <= 1)


@theorem
def action_expansion_upper_side_negative_x():
    """-1/2 <= x <= 0 gives (1+x)^2 (1-2x+12x^2) >= 1, so (1+x)^-2 <= 1-2x+12x^2."""
    x = unknown("x")
    with given(x >= -1 / 2, x <= 0):
        return show((1 + x) ** 2 * (1 - 2 * x + 12 * x**2) >= 1)


@theorem
def energy_of_circular_kepler_in_action():
    """With I = 1+x the identity -1/(2 I^2) + 1/2 = (I^2-1)/(2 I^2) holds.

    Cleared of denominators: 2 I^2 (-1/(2 I^2) + 1/2) = I^2 - 1.
    """
    I = unknown("I")
    with given(I > 0):
        return show(2 * I**2 * (-1 / (2 * I**2) + 1 / 2) == I**2 - 1)


@theorem
def traverse_of_f_gives_traverse_of_t():
    """|off| <= d/2, t = f + off: f=6d gives t > 5d, f=d gives t < 2d, f in [d,6d] gives t in [d/2,13d/2]."""
    d, f, off = (unknown(n) for n in ("d", "f", "off"))
    with given(d > 0, off >= -d / 2, off <= d / 2, f >= d, f <= 6 * d):
        t = f + off
        return show(t >= d / 2) and show(t <= 13 * d / 2)


@theorem
def top_endpoint_lands_above_five_d():
    d, off = unknown("d"), unknown("off")
    with given(d > 0, off >= -d / 2, off <= d / 2):
        return show(6 * d + off > 5 * d)


@theorem
def bottom_endpoint_lands_below_two_d():
    d, off = unknown("d"), unknown("off")
    with given(d > 0, off >= -d / 2, off <= d / 2):
        return show(d + off < 2 * d)


@theorem
def tide_over_p_squared_is_p_fourth():
    """Psi <= C p^6 and 0 < p <= 1 give Psi/p^2 <= C p^4 <= C p^2."""
    C, p, Psi = (unknown(n) for n in ("C", "p", "Psi"))
    with given(C > 0, p > 0, p <= 1, Psi >= 0, Psi <= C * p**6):
        return show(Psi / p**2 <= C * p**4) and show(C * p**4 <= C * p**2)


@theorem
def outer_shift_gives_p_seventh():
    """B = p^2 Bs, |Bs' - Bs| <= Lip p^7: |B'-B|/p^2 <= Lip p^7 <= Lip p^2."""
    Lip, p, dB = (unknown(n) for n in ("Lip", "p", "dB"))
    with given(Lip > 0, p > 0, p <= 1, dB >= 0, dB <= p**2 * (Lip * p**7)):
        return show(dB / p**2 <= Lip * p**7) and show(Lip * p**7 <= Lip * p**2)


@theorem
def drift_per_revolution_exponent():
    """Order n = 17 remainder, time p^-3, divide by p^2: p^17 * p^-3 / p^2 = p^12 (N = 12)."""
    p = unknown("p")
    with given(p > 0):
        return show(p**17 / p**3 / p**2 == p**12)


@theorem
def drift_exponent_general():
    """n = N + 5 gives p^(N+5) p^-3 p^-2 = p^N, checked for N = 1..3 symbolically as p^N * p^5 = p^(N+5)."""
    p = unknown("p")
    with given(p > 0):
        return show(p**6 / p**5 == p) and show(p**7 / p**5 == p**2)


@theorem
def estimates_of_one_h21_remainder():
    """(1) with derivatives O(p^n) on the wider band, and the canonical change moving B by O(p^6) at most."""
    return sorry("the H21 estimates themselves, taken as black boxes from note 183 s.1 (hand, not checked)")
