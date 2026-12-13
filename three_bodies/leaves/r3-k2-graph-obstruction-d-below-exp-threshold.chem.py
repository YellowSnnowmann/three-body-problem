"""Scalar steps of leaf r3-k2-graph-obstruction-d-below-exp-threshold (necessary threshold for the chart route).

Joins by reading, not checked here (listed in the .md file): formula (5) of note 185 (the size
M >= m0 p^-3 d^(-3/2)); the lower bound on the drift (a quoted HYPOTHESIS, nothing proves it);
that d = exp(-a/p^3) and the exponentials combine as exp(x) exp(y) = exp(x + y). Checked here:
only the exponent arithmetic and the final comparison with 1/12. Exponentials are named as
positive unknowns; a nonnegative exponent is entered as the fact E >= 1.
"""

from chemlean import *


@theorem
def the_c1_exponent_threshold_is_two_fifths_of_b0():
    """M sup|e2| has exponent (3/2) a + a - b0 = (5/2) a - b0, and it is >= 0 iff a >= 2 b0/5."""
    a, b0, ex = (unknown(x) for x in ("a", "b0", "ex"))
    with given(ex == 5 / 2 * a - b0, a >= 2 / 5 * b0):
        return show(ex >= 0)


@theorem
def below_the_threshold_the_c1_exponent_is_negative():
    """The converse: a < 2 b0/5 and b0 > 0 give a negative exponent, so the product can be small."""
    a, b0, ex = (unknown(x) for x in ("a", "b0", "ex"))
    with given(b0 > 0, ex == 5 / 2 * a - b0, a < 2 / 5 * b0):
        return show(ex < 0)


@theorem
def the_c4_exponent_threshold_is_b0_over_49():
    """M^32 sup|e2| has exponent 32 (3/2) a + a - b0 = 49 a - b0, and it is >= 0 iff a >= b0/49."""
    a, b0, ex = (unknown(x) for x in ("a", "b0", "ex"))
    with given(ex == 32 * (3 / 2) * a + a - b0, a >= b0 / 49):
        return show(ex >= 0) and show(ex == 49 * a - b0)


@theorem
def the_general_power_q_gives_threshold_b0_over_three_halves_q_plus_one():
    """With M^q, the coefficient is (3q/2 + 1); at q = 1 it is 5/2 and at q = 32 it is 49."""
    q, co = unknown("q"), unknown("co")
    with given(co == 3 / 2 * q + 1):
        return show(q != 1 or co == 5 / 2) and show(q != 32 or co == 49)


@theorem
def the_drift_in_j_units_is_the_drift_in_t_units_over_d():
    """If |e2| >= D_t / d with D_t = L p^-5 exp(-b0/p^3) and 1/d = exp(a/p^3): exponent of the drift is a - b0."""
    a, b0, e = (unknown(x) for x in ("a", "b0", "e"))
    with given(e == a - b0):
        return show(e == -(b0 - a))


@theorem
def a_drift_at_or_above_the_threshold_breaks_the_relative_hypothesis():
    """M >= m0 P3 Mx, sup|e2| >= L P5 Dx with Mx Dx = E >= 1, and P3 P5 = P8 : the product is >= m0 L P8 E.

    With E >= 1 and m0 L P8 > 1/12 (true for p small, since P8 = p^-8 is large), M sup|e2| > 1/12."""
    m0, ll, p8, e, prod = (unknown(x) for x in ("m0", "L", "P8", "E", "prod"))
    with given(m0 > 0, ll > 0, p8 > 0, e >= 1, m0 * ll * p8 > 1 / 12, prod >= (m0 * ll * p8) * e):
        return show(prod > 1 / 12)


@theorem
def the_prefactor_beats_one_twelfth_for_small_p():
    """m0 L p^-8 > 1/12 once p^8 < 12 m0 L; with u = p^8 > 0 this is m0 L > u/12."""
    m0, ll, u, p8 = (unknown(x) for x in ("m0", "L", "u", "P8"))
    with given(m0 > 0, ll > 0, u > 0, u < 12 * m0 * ll, p8 * u == 1):
        return show(m0 * ll * p8 > 1 / 12)


@theorem
def the_endpoint_a_equal_two_fifths_b0_is_also_excluded():
    """At a = 2 b0/5 the exponent is 0, E = 1, and the polynomial prefactor alone decides: the threshold is open."""
    a, b0, ex = (unknown(x) for x in ("a", "b0", "ex"))
    with given(a == 2 / 5 * b0, ex == 5 / 2 * a - b0):
        return show(ex == 0)


@theorem
def if_the_drift_is_exponent_in_j_units_the_threshold_would_be_two_thirds_of_b0():
    """Alternative reading: drift_j itself ~ exp(-b0/p^3). Then the exponent is (3/2) a - b0, zero at a = 2 b0/3."""
    a, b0, ex = (unknown(x) for x in ("a", "b0", "ex"))
    with given(ex == 3 / 2 * a - b0, a >= 2 / 3 * b0):
        return show(ex >= 0)


@theorem
def the_sufficiency_direction_needs_exp_to_beat_a_power():
    """Below the threshold, p^-8 exp(-kappa/p^3) -> 0 and exp(x) >= x^4/24 would show it; not proved here."""
    return sorry("below threshold: p^-8 exp(-kappa/p^3) < 1/12 for small p, from exp(x) >= x^4/24 (textbook); and it also needs a matching UPPER bound on the drift, which is not available")
