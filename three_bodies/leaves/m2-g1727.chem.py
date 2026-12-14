"""Micro-obligation g1727 for consumers H4-35 and H42R-03: the outer weight is the mass ratio.

Exact hypotheses: m1, m2, m3 > 0,
    mu1 = m1 m2 / (m1 + m2),
    mu2 = m3 (m1 + m2) / (m1 + m2 + m3),
    nu  = m1 m2 / (m1 + m2)^2,
    gamma = m3 / (m1 + m2),
    K = 1 + gamma.
Exact conclusion: mu2 / mu1 = gamma / (K nu).
Single step: substitute the five definitions and cancel m1 + m2 and m1 m2.

Joins made by reading, which no program here checks:

- None. Every step is exact rational algebra on the unknowns below. The three masses are
  positive, so each denominator (m1 + m2, m1 + m2 + m3, (m1 + m2)^2, K = 1 + gamma) is
  nonzero, and the divisions used are the ordinary ones on the reals.
- No source, no float, no `sorry`, no hand join, no A06/A15/composition dependency.
"""

from chemlean import *

# The three positive masses, exactly the antecedents m1, m2, m3 > 0.
m1 = unknown("m1", above=0)
m2 = unknown("m2", above=0)
m3 = unknown("m3", above=0)


def mu1_of(a, b):
    """mu1 = m1 m2 / (m1 + m2): the first definition of the obligation."""
    return a * b / (a + b)


def mu2_of(a, b, c):
    """mu2 = m3 (m1 + m2) / (m1 + m2 + m3): the second definition."""
    return c * (a + b) / (a + b + c)


def nu_of(a, b):
    """nu = m1 m2 / (m1 + m2)^2: the third definition."""
    return a * b / (a + b) ** 2


def gamma_of(a, b, c):
    """gamma = m3 / (m1 + m2): the fourth definition, with the pair mass a + b."""
    return c / (a + b)


@theorem
def outer_weight_is_the_mass_ratio_of_the_jacobi_momenta():
    """m1, m2, m3 > 0  ==>  mu2 / mu1 = gamma / (K nu).

    This is the exact conclusion, with the five definitions substituted (the single step
    named in the obligation). Substitution gives m3 (m1 + m2)^2 / (m1 m2 (m1 + m2 + m3))
    on both sides; the cancellations are carried by exact rational arithmetic.
    """
    mu1 = mu1_of(m1, m2)
    mu2 = mu2_of(m1, m2, m3)
    nu = nu_of(m1, m2)
    gamma = gamma_of(m1, m2, m3)
    K = 1 + gamma
    return show(mu2 / mu1 == gamma / (K * nu))


@theorem
def the_substituted_left_side_is_the_common_value():
    """mu2 / mu1 = m3 (m1 + m2)^2 / (m1 m2 (m1 + m2 + m3)), definitions put in."""
    mu1 = mu1_of(m1, m2)
    mu2 = mu2_of(m1, m2, m3)
    common = m3 * (m1 + m2) ** 2 / (m1 * m2 * (m1 + m2 + m3))
    return show(mu2 / mu1 == common)


@theorem
def the_substituted_right_side_is_the_common_value():
    """gamma / (K nu) = m3 (m1 + m2)^2 / (m1 m2 (m1 + m2 + m3)), definitions put in."""
    nu = nu_of(m1, m2)
    gamma = gamma_of(m1, m2, m3)
    K = 1 + gamma
    common = m3 * (m1 + m2) ** 2 / (m1 * m2 * (m1 + m2 + m3))
    return show(gamma / (K * nu) == common)


@theorem
def the_positive_masses_make_every_denominator_nonzero():
    """m1, m2, m3 > 0 make m1 + m2 > 0, m1 + m2 + m3 > 0 and K = 1 + gamma > 0."""
    gamma = gamma_of(m1, m2, m3)
    return show(m1 + m2 > 0) and show(m1 + m2 + m3 > 0) and show(1 + gamma > 0)
