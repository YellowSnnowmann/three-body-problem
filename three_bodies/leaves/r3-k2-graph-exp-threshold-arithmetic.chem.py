"""Scalar steps of leaf r3-k2-graph-exp-threshold-arithmetic (serves r3-k2-graph-exp-small-drift-in-nf-chart).

Joins by reading, not checked here (listed in the .md file): that the twist is
M <= C p^-m d^(-3/2) with the stated m, that the drift is eps <= K exp(-(b0-a)/p^3), that the
cutoff is a = b0/(B+J+11), and the Faa di Bruno exponent 32 of the C^4 claim.
Checked here: the exponent arithmetic of (i), (ii), (iii) and the verdict on B+J+11 >= 49.
One sorry: exp(y) >= y^N / N! (textbook, series of exp with positive terms).
"""

from chemlean import *


@theorem
def i_the_cutoff_is_below_two_fifths_of_b0():
    """a = b0/N with N = B+J+11 > 5/2 gives a < 2 b0/5; scaled so that a = 1, b0 = N."""
    b, j = unknown("B"), unknown("J")
    with given(b > 0, j > 0):
        return show(b + j + 11 > 5 / 2) and show((b + j + 11) - 1 > 3 / 2)


@theorem
def i_equivalence_of_the_two_forms_of_the_c1_condition():
    """b0 - a > 3a/2 is the same as a < 2 b0/5 (b0 > 5a/2)."""
    a, b0 = unknown("a"), unknown("b0")
    with given(a > 0, b0 > 5 * a / 2):
        return show(b0 - a > 3 * a / 2) and show(2 * b0 / 5 > a)


@theorem
def ii_the_floor_in_d_bounds_the_power_of_d():
    """d >= exp(-a/p^3) and 0 < d: d^(-3/2) <= exp(3a/(2p^3)); in logs, (3/2)(-log d) <= (3/2)(a y), y = 1/p^3."""
    ld, a, y = (unknown(x) for x in ("logd", "a", "y"))
    with given(a > 0, y > 0, ld >= -a * y):
        return show(-3 * ld / 2 <= 3 * a * y / 2)


@theorem
def ii_the_net_exponent_is_b0_minus_five_halves_a():
    """(b0 - a) - 3a/2 = b0 - 5a/2, positive exactly when a < 2 b0/5."""
    a, b0 = unknown("a"), unknown("b0")
    return show((b0 - a) - 3 * a / 2 == b0 - 5 * a / 2)


@theorem
def iii_the_net_exponent_at_the_c4_power_is_b0_minus_49a():
    """(b0 - a) - 32 (3a/2) = b0 - 49 a."""
    a, b0 = unknown("a"), unknown("b0")
    return show((b0 - a) - 32 * (3 * a / 2) == b0 - 49 * a)


@theorem
def iii_the_c4_condition_is_a_below_b0_over_49():
    """b0 - 49 a > 0 and a > 0 give a < b0/49 (this direction only)."""
    a, b0 = unknown("a"), unknown("b0")
    with given(a > 0, b0 - 49 * a > 0):
        return show(b0 / 49 > a)


@theorem
def iii_the_cutoff_meets_the_c4_condition_iff_N_exceeds_49():
    """With b0 = N a, a > 0: b0 - 49 a = (N - 49) a is positive iff N > 49; at N = 49 it is zero."""
    a, n = unknown("a"), unknown("N")
    with given(a > 0, n > 49):
        return show((n - 49) * a > 0)


@theorem
def iii_at_equality_the_exponent_is_zero_and_a_power_of_p_is_left():
    """N = 49 gives b0 - 49 a = 0: the factor is C p^-m' times a constant, not small."""
    a = unknown("a")
    with given(a > 0):
        return show(49 * a - 49 * a == 0)


@theorem
def iii_the_condition_in_B_and_J_is_B_plus_J_above_38():
    """N = B + J + 11 > 49 iff B + J > 38."""
    b, j = unknown("B"), unknown("J")
    with given(b + j > 38):
        return show(b + j + 11 > 49)


@theorem
def iii_the_condition_fails_for_B_plus_J_at_most_38():
    """B + J <= 38 gives B + J + 11 <= 49, so b0 - 49 a <= 0."""
    b, j, a = (unknown(x) for x in ("B", "J", "a"))
    with given(a > 0, b + j <= 38):
        return show((b + j + 11 - 49) * a <= 0)


@theorem
def iii_variant_with_d_to_the_minus_B_the_condition_is_J_above_38():
    """If the drift also carries d^-B <= exp(aB/p^3), the loss is (B+1)a: b0 - (B+1)a - 48 a = (J - 38) a with b0 = (B+J+11) a."""
    b, j, a = (unknown(x) for x in ("B", "J", "a"))
    with given(a > 0, j > 38):
        return show(((b + j + 11) - (b + 1) - 48) * a == (j - 38) * a) and show((j - 38) * a > 0)


@theorem
def ii_the_polynomial_prefactor_is_absorbed_by_the_exponential():
    """exp(delta y) >= (delta y)^N / N! with N > m'/3, y = p^-3: C' y^(m'/3) / exp(delta y) <= C' N! delta^-N y^(m'/3 - N)."""
    return sorry("exp(x) >= x^N/N! for x >= 0 (all terms of the series are positive): textbook")


@theorem
def ii_once_the_gap_in_powers_is_positive_the_bound_is_below_one_twelfth():
    """C'' y^-g <= 1/12 for y >= (12 C'')^(1/g): given y^g >= 12 C'', then C'' / y^g <= 1/12."""
    c, yg = unknown("C2"), unknown("yg")
    with given(c > 0, yg > 0, yg >= 12 * c):
        return show(c <= yg / 12)
