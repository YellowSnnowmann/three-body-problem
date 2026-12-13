"""Exact arithmetic behind c3-p2-s2-l1-decidable-iff-computable-separation.md.

Checked here, as exact inequalities (A = rational approximation of Delta, e = its error bound):
  - (witness) if |Delta - A| <= e and A > e, then Delta >= A - e > 0; same for A < -e;
  - (decide, direction <=) with e = phi/3: if Delta = 0 then |A| <= phi/3 < phi/2;
    if |Delta| >= phi then |A| >= 2 phi/3 > phi/2. So the threshold phi/2 separates;
  - (separation from a decision, direction =>) phi = |A| - e is positive and <= |Delta|.
Not checked (named sorries): that Delta is a computable real on the section domain (H16(a+),
H16(c), J1, J3 of r2-g5-p2-open-searches-halt-off-sigma, J5), Post's theorem, the global version.
A float run is not used. No outside source was read; the van der Hoeven material is an excerpt.
"""

from chemlean import *


@theorem
def a_nonzero_approximation_beyond_its_error_proves_the_sign():
    """|Delta - A| <= e and A > e give Delta >= A - e > 0."""
    d, a, e = unknown("Delta"), unknown("A"), unknown("e")
    with given(e >= 0, d - a <= e, a - d <= e, a > e):
        return show(d >= a - e) and show(a - e > 0) and show(d > 0)


@theorem
def a_negative_approximation_beyond_its_error_proves_the_other_sign():
    d, a, e = unknown("Delta"), unknown("A"), unknown("e")
    with given(e >= 0, d - a <= e, a - d <= e, a < 0 - e):
        return show(d <= a + e) and show(a + e < 0) and show(d < 0)


@theorem
def the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third():
    """Delta = 0: |A| <= phi/3 < phi/2.  |Delta| >= phi (Delta >= phi): A >= 2 phi/3 > phi/2."""
    d, a, p = unknown("Delta"), unknown("A"), unknown("phi")
    with given(p > 0, d - a <= p / 3, a - d <= p / 3, d >= p):
        return show(a >= 2 * p / 3) and show(2 * p / 3 > p / 2)
    

@theorem
def a_zero_delta_gives_a_small_approximation():
    d, a, p = unknown("Delta"), unknown("A"), unknown("phi")
    with given(p > 0, d == 0, d - a <= p / 3, a - d <= p / 3):
        return show(a <= p / 3) and show(a >= 0 - p / 3) and show(p / 3 < p / 2)


@theorem
def the_separation_value_taken_from_a_search_is_positive_and_below_delta():
    """Search stops at A > e. phi := A - e > 0, and Delta >= A - e = phi."""
    d, a, e = unknown("Delta"), unknown("A"), unknown("e")
    with given(e >= 0, d - a <= e, a - d <= e, a > e):
        phi = a - e
        return show(phi > 0) and show(d >= phi)


# ------------------------------------------------------------------ steps that are not shown


@theorem
def delta_is_a_computable_real_on_rational_section_states():
    """From r2-g5-p2-open-searches: T = (0, v*) and F = (v*, vmax] are both c.e. open, so v*(d) is a
    computable real by dovetailed bisection. Rests on H16(a+), H16(c), J1, J3, J5 there."""
    return sorry("Delta = v - v*(d) is uniformly computable on K x (0, vmax] (H16(a+), H16(c), J1, J3, J5)")


@theorem
def post_theorem_c_e_and_co_c_e_is_decidable():
    return sorry("Post's theorem: a set and its complement both c.e. is decidable (textbook)")


@theorem
def global_delta_at_the_k_th_crossing_is_computable_on_the_promise():
    """Needs v* continuous in d with a computable modulus (H16(e), (f), here a new join J6) and
    validated enclosures of the k-th crossing state (a7)."""
    return sorry("Delta_k(x0) computable on D_glob: continuity modulus of v* (J6) and a7 enclosures")
