"""Micro-obligation g3385 for H4-39 and H42R-07 (see m2-g3385.md).

The claim: with a_s = beta, show

    (A + a_x + beta * tau_v) - A = a_x + a_s * tau_v.

The single step is to substitute beta = a_s (equivalently a_s = beta) in the
left-hand side and then cancel A, leaving a_x + a_s * tau_v.

Joins made by reading: none.  The whole claim is exact rational algebra over
the five real unknowns; chemlean checks it symbolically.  There is no sorry, no
hand join, no cited source, no A06 integral, no A15 trigonometry, no
wave-integral composition and no float run.
"""

from chemlean import *


@theorem
def swapping_beta_for_a_s_leaves_the_endpoint_term():
    """With a_s = beta: (A + a_x + beta tau_v) - A = a_x + a_s tau_v.

    The only antecedent is a_s = beta, exactly the hypothesis of the
    micro-implication.  Substituting beta for a_s makes both sides the same
    expression, and the equality is checked for every choice of the reals
    A, a_x, a_s, beta, tau_v satisfying that one equation.
    """
    A, a_x, a_s, beta, tau_v = (unknown(n) for n in ("A", "a_x", "a_s", "beta", "tau_v"))
    with given(a_s == beta):
        pullback = A + a_x + beta * tau_v
        endpoint_rate = a_x + a_s * tau_v
        return show(pullback - A == endpoint_rate)
