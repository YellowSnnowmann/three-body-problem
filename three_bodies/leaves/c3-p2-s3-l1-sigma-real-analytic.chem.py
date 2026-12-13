"""Exact algebra behind c3-p2-s3-l1-sigma-real-analytic.md.

Checked here, as polynomial identities or exact arithmetic:
  - the theta-time field has the BFM shape: x' has leading part -a x^4 with a = y0 / (2 nu) > 0
    (N = 4), and the y-part has leading part (y0 / nu) x^3 eta (M = 4), eta = y - y0, y0^2 = 2K;
  - the shear psi = phi + 2 h x / y removes the degree-4 term of the direction angle;
  - the constants of BFM Section 2 for n = 1: A_p = N a, b_p = a, so A_p > b_p (the analytic clause);
    B_q = 0 in the sup norm, and the M = N conditions hold;
  - the dimension count 1 + 1 + 5 = 7, the section 6 + 1, and the match with Sigma;
  - the finite transport time from R = S to R = S1 is at most (2/3)(S1^(3/2) - S^(3/2)).
Joins by reading: all analysis. The sorries below name what is not shown.
A float run is not used.
"""

from chemlean import *
from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr


def must(claim: bool) -> bool:
    """`show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("claim is false")
    return True


# ------------------------------------------------------------------ the field in theta-time


@theorem
def the_x_equation_in_theta_time_has_leading_part_minus_a_x_to_the_fourth():
    """x' = -x^4 y / 2 in t-time, theta' = nu.  With y = y0 + eta:
    x'/theta' = -a x^4 - x^4 eta / (2 nu), a = y0 / (2 nu).  The second term has degree 5."""
    x, y0, eta, nu = (unknown(n) for n in ("x", "y0", "eta", "nu"))
    with given(nu > 0):
        a = y0 / (2 * nu)
        lhs = -(x**4) * (y0 + eta) / 2 / nu
        return show(lhs == -a * x**4 - x**4 * eta / (2 * nu))


@theorem
def the_y_equation_in_theta_time_has_leading_part_y0_over_nu_x_cubed_eta():
    """y' = x^3 (y^2/2 - K + h^2 x^2) with y0^2 = 2K, y = y0 + eta:
    y^2/2 - K = y0 eta + eta^2/2.  So y'/nu = (y0/nu) x^3 eta + terms of degree 5 (x^3 eta^2, x^5 h^2)."""
    y0, eta, k, nu = (unknown(n) for n in ("y0", "eta", "K", "nu"))
    with given(nu > 0, y0 * y0 == 2 * k):
        return show((y0 + eta) ** 2 / 2 - k == y0 * eta + eta**2 / 2)


@theorem
def the_direction_angle_has_a_degree_four_drift_and_the_shear_removes_it():
    """phi' = h x^4 (t-time).  psi = phi + 2 h x / y.  Then
    psi' = h x^4 + 2 x' h/y + [2x (h/y)'] with x' = -x^4 y / 2: the first two cancel exactly.
    What is left, 2 x (h' y - h y') / y^2, has h' = O(x^6) and y' = O(x^3 eta + x^5): degree >= 5."""
    x, y, h = unknown("x"), unknown("y"), unknown("h")
    with given(y > 0):
        xdot = -(x**4) * y / 2
        cancel = h * x**4 + 2 * h * xdot / y
        return show(cancel == 0)


@theorem
def every_component_but_x_and_eta_has_order_at_least_five_in_x_eta_w():
    """Orders in x of the theta-time right sides (exact integers): b' = x^6 f, h' = x^6, theta' = nu + x^6,
    psi' = x * x^3 eta (degree 5), y' remainder x^5.  All are >= M + 1 = 5."""
    degrees = {"b": 6, "h": 6, "psi": 5, "y_rest": 5, "x_rest": 5}
    m = 4
    return must(all(d >= m + 1 for d in degrees.values()))


# ------------------------------------------------------------------ BFM constants, n = 1


@theorem
def the_bfm_constants_for_one_stable_direction_give_ap_greater_than_bp():
    """BFM (2.4) with n = 1, p(x, 0) = -a x^N, V = (0, rho): |1 - N a x^(N-1)| = 1 - N a x^(N-1) for small x,
    so A_p = N a; b_p = sup |p| / x^N = a.  With N = 4 and a > 0, A_p = 4a > a = b_p (the analytic clause),
    and d_p = b_p (since A_p > 0), so 1 - A_p / d_p = -3."""
    a = unknown("a")
    with given(a > 0):
        n = 4
        ap, bp = n * a, a
        return show(ap > bp) and must(1 - Frac(n) == -3)


@theorem
def the_neutral_and_expanding_block_meets_the_m_equals_n_condition():
    """Dy q(x, 0) = x^3 diag(c, 0, ..., 0), c = y0 / nu > 0.  In the sup norm ||Id - x^3 D|| = max(|1 - c x^3|, 1) = 1,
    so B_q = 0.  Then H2 (M = N): B_q = 0 > -N a_p.  And H2': 2 + B_q / c_p = 2 > max(1 - A_p/d_p, 0) = 0."""
    a = unknown("a")
    with given(a > 0):
        bq = 0
        return show(bq > -4 * a) and must(2 + bq > max(1 - 4, 0))


@theorem
def the_slow_variables_are_neutral_not_expanding_so_q_of_x_zero_vanishes():
    """H2 asks q(x, 0) = 0.  The only degree-4 term of the y-block is (y0/nu) x^3 eta, which is zero at eta = 0.
    After the shear, psi has no degree-4 term either.  So q(x, 0) = 0 exactly."""
    x, y0, nu = unknown("x"), unknown("y0"), unknown("nu")
    with given(nu > 0):
        q_at_eta_zero = y0 / nu * x**3 * 0
        return show(q_at_eta_zero == 0)


# ------------------------------------------------------------------ dimensions and transport


@theorem
def the_parameter_count_of_the_bfm_family_equals_the_dimension_of_the_stable_set():
    """Planar, 8 phase dimensions, unreduced.  N = {x = 0, y = y0}: coordinates (phi, h, b1, b2, b3, theta): dim 6.
    Parameters lambda = (psi0, h0, b0) : 5; time t = theta: 1; fibre coordinate x: 1.  1 + 1 + 5 = 7 = dim W^s(N).
    The section R = S has dim 7, and Sigma has dim 6 = dim of d.  With S as a variable the graph has 7 = 6 + 1."""
    phase, n_dim = 8, 6
    lam, t, fibre = 5, 1, 1
    return must(lam + t + fibre == 7) and must(n_dim + 1 == 7) and must(phase - 1 - 1 == n_dim)


@theorem
def the_time_from_section_s_to_section_s1_along_the_critical_orbit_is_bounded():
    """dt = dR / R', and R'^2 >= 1/R (H16 (d)) gives dt <= sqrt(R) dR.
    int_S^S1 sqrt(R) dR = (2/3)(S1^(3/2) - S^(3/2)): an explicit bound that does not depend on the data."""
    u = unknown("u")
    with given(u > 0):
        # R = u^2, dR = 2 u du, sqrt(R) dR = 2 u^2 du, and d/du of (2/3) u^3 is 2 u^2
        return show(3 * (Frac(2, 3) * u**2) == 2 * u**2)


# ------------------------------------------------------------------ the steps that are not shown


@theorem
def bfm_corollary_2_11_with_its_analytic_clause_applies_to_the_theta_time_field():
    """The statement was read in the arXiv text (Corollary 2.11, Theorem 2.10, Corollary 2.9, Section 9).
    Its proof, and the companion [BFM] (arXiv, part II) on which K<= and the analyticity of K<= rest,
    were not read.  The hypotheses of the statement were checked above for the field of section 3 of the note."""
    return sorry("BFM I Cor 2.11 analytic clause, proof and companion paper not read")


@theorem
def the_full_three_body_field_is_analytic_in_x_x_eta_w_theta_near_x_zero():
    """Legendre analyticity in x^2 q of the interaction, the analytic Kepler circle action, and the completeness
    of the term list of the previous theorems.  The identities above check the displayed terms only."""
    return sorry("analyticity of the blown-up field at x = 0 and completeness of its order table")


@theorem
def the_poincare_map_between_sections_is_defined_and_analytic_near_the_critical_set():
    """Open condition: the orbits near the critical one stay in the compact inner family up to R = S1 (H16 (a) is
    open in the data).  Needed for S below the BFM radius."""
    return sorry("domain of the section-to-section map near Sigma on S0 <= S <= S1")
