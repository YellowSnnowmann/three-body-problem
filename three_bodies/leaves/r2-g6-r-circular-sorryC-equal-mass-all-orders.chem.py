"""Exact algebra behind r2-g6-r-circular-sorryC-equal-mass-all-orders.md.

Checked here: (1) the exact minimum of |g(u)|, g = -(1/2) z + (9/4) z^-1 + (1/4) z^3,
z = e^(iu): |g|^2 = (9c^2 - 10c + 17)/4 with c = cos 2u, so min |g|^2 = 32/9 (c = 5/9),
max |g|^2 = 9 (c = -1); (2) the one-line closure step used in the backward Gronwall
argument: M <= theta M + b with theta <= 1/2 gives M <= 2 b; The equivariance parity count is by hand (markdown, section 2).
Joins by reading (no program checks them): the markdown file, sections 2 to 5. They are
the existence of the finite-order equivariant normal form with remainder O(t^-N)
(sorry N1), and the passage from sup-norms to the stated bounds (sorry N2).
No float run. No source read beyond the repo files named in the markdown.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_modulus_squared_of_the_quadrupole_oscillation_is_a_quadratic_in_cos_2u():
    """z = x + i y, x^2 + y^2 = 1, c = x^2 - y^2 = cos 2u:
    |g|^2 = (9 c^2 - 10 c + 17)/4."""
    x, y = unknown("x"), unknown("y")
    with given(x**2 + y**2 == 1):
        re = -x / 2 + 9 * x / 4 + (x**3 - 3 * x * y**2) / 4
        im = -y / 2 - 9 * y / 4 + (3 * x**2 * y - y**3) / 4
        c = x**2 - y**2
        return show(re**2 + im**2 == (9 * c**2 - 10 * c + 17) / 4)


@theorem
def the_sharp_lower_bound_is_32_over_9_for_the_square():
    """9c^2 - 10c + 17 = 9 (c - 5/9)^2 + 128/9, so |g|^2 >= 32/9 = (4 sqrt2/3)^2
    for every c, with equality at c = 5/9 (which lies in [-1, 1])."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return (
            show((9 * c**2 - 10 * c + 17) / 4 == 9 * (c - Fraction(5, 9)) ** 2 / 4 + Fraction(32, 9))
            and show((9 * c**2 - 10 * c + 17) / 4 >= Fraction(32, 9))
        )


@theorem
def the_upper_bound_is_9_for_the_square_and_the_constants_are_right():
    """On [-1, 1], 9c^2 - 10c + 17 <= 36 (at c = -1), so |g|^2 <= 9 = 3^2.
    And (4 sqrt2/3)^2 = 32/9."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return (
            show(36 - (9 * c**2 - 10 * c + 17) == (1 + c) * (19 - 9 * c))
            and show((1 + c) * (19 - 9 * c) >= 0)
            and show(Fraction(16 * 2, 9) == Fraction(32, 9))
        )


@theorem
def the_old_constant_three_halves_is_valid_but_below_the_true_minimum():
    """(3/2)^2 = 9/4 < 32/9: the old lower constant is not sharp."""
    return show(Fraction(9, 4) < Fraction(32, 9))


@theorem
def the_backward_closure_step_gives_twice_the_forcing():
    """M <= theta M + b, 0 <= theta <= 1/2, M >= 0 gives M <= 2 b."""
    m, theta, b = unknown("M"), unknown("theta"), unknown("b")
    with given(m >= 0, theta >= 0, theta <= Fraction(1, 2), m <= theta * m + b):
        return show((1 - theta) * m <= b) and show(m <= 2 * b)


@theorem
def the_equivariant_normal_form_exists_to_every_finite_order_with_remainder():
    """sorry N1: for every N there are an equivariant near-identity change of variables and
    a normal form E~' = F_N(E~, slow) with F_N odd in E~, |dF_N/dE~| <= C R^-3, and an
    unnormalised remainder with |r_N| <= C_N t^-(2+N), on the circular-limit orbit.
    Standard non-resonant averaging with slowly varying frequency; not written out."""
    return sorry("finite-order equivariant averaging with remainder t^-(2+N), planar equal masses")


@theorem
def the_sup_norm_bound_passes_to_the_osculating_eccentricity():
    """sorry N2: E = E~ + (oscillating terms of the change of variables) and the oscillating
    terms equal (3.3) of r6 up to relative O(t^-1). Hence e(R) = mu3 (a/R)^3 |g(u)|
    (1 + O(R^-3/2)) + O(R^-M) for every M."""
    return sorry("composition of the change of variables with the first-order oscillation")
