"""Leaf m2-g0110: powers of p and xi fall as the exponent rises, for 0 < p, xi <= 1.

Micro-obligation g0110, consumer H61 (note 185 section 2, "One exponentially accurate
coordinate") under parent H6 (note 185 section 1).

Exact hypotheses: 0 < p <= 1, 0 < xi <= 1.
Exact conclusion: p**10 <= p**7, p**9 <= p**6, xi**5 <= xi**4.
Single step: p**10 = p**7 * p**3 <= p**7 (and likewise p**9, xi**5), because the extra factor
p**3 or xi is at most 1 and the power it multiplies is positive.

Joins made by reading: none.  Every step is exact algebra on the two unknowns.  No source is
used, no float is used, and there is no integral (A06), trigonometry (A15) or composition.
"""

from chemlean import *

p = unknown("p")
xi = unknown("xi")


@theorem
def power_identities():
    """p**10 = p**7 p**3, p**9 = p**6 p**3, xi**5 = xi**4 xi, by the exponent laws."""
    return show(p**10 == p**7 * p**3) and show(p**9 == p**6 * p**3) and show(xi**5 == xi**4 * xi)


@theorem
def cube_of_p_is_at_most_one():
    """From 0 < p <= 1: p**3 <= 1."""
    with given(p > 0, p <= 1):
        return show(p**3 <= 1)


@theorem
def seventh_power_of_p_is_positive():
    """From p > 0: p**7 > 0."""
    with given(p > 0):
        return show(p**7 > 0)


@theorem
def sixth_power_of_p_is_positive():
    """From p > 0: p**6 > 0."""
    with given(p > 0):
        return show(p**6 > 0)


@theorem
def fourth_power_of_xi_is_positive():
    """From xi > 0: xi**4 > 0."""
    with given(xi > 0):
        return show(xi**4 > 0)


@theorem
def tenth_power_of_p_is_at_most_the_seventh():
    """From 0 < p <= 1: p**10 <= p**7, since p**10 = p**7 p**3 and p**3 <= 1."""
    with given(p > 0, p <= 1):
        return show(p**10 <= p**7, using=[p**10 == p**7 * p**3, p**3 <= 1, p**7 > 0])


@theorem
def ninth_power_of_p_is_at_most_the_sixth():
    """From 0 < p <= 1: p**9 <= p**6, since p**9 = p**6 p**3 and p**3 <= 1."""
    with given(p > 0, p <= 1):
        return show(p**9 <= p**6, using=[p**9 == p**6 * p**3, p**3 <= 1, p**6 > 0])


@theorem
def fifth_power_of_xi_is_at_most_the_fourth():
    """From 0 < xi <= 1: xi**5 <= xi**4, since xi**5 = xi**4 xi and xi <= 1."""
    with given(xi > 0, xi <= 1):
        return show(xi**5 <= xi**4, using=[xi**5 == xi**4 * xi, xi <= 1, xi**4 > 0])


@theorem
def g0110():
    """0 < p <= 1 and 0 < xi <= 1 imply p**10 <= p**7, p**9 <= p**6, xi**5 <= xi**4."""
    with given(p > 0, p <= 1, xi > 0, xi <= 1):
        return (
            show(p**10 <= p**7, using=[p**10 == p**7 * p**3, p**3 <= 1, p**7 > 0])
            and show(p**9 <= p**6, using=[p**9 == p**6 * p**3, p**3 <= 1, p**6 > 0])
            and show(xi**5 <= xi**4, using=[xi**5 == xi**4 * xi, xi <= 1, xi**4 > 0])
        )


p_dom = unknown("p_dom", above=0)
xi_dom = unknown("xi_dom", above=0)


@theorem
def g0110_under_the_stated_hypotheses():
    """The same claim with positivity in the domains: p_dom, xi_dom > 0 and <= 1."""
    with given(p_dom <= 1, xi_dom <= 1):
        return (
            show(p_dom**10 <= p_dom**7)
            and show(p_dom**9 <= p_dom**6)
            and show(xi_dom**5 <= xi_dom**4)
        )
