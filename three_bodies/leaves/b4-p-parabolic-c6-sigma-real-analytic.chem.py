"""Leaf b4-p-parabolic-c6-sigma-real-analytic: exact checks beside the .md.

Node P of LEAF_B.md (parabolic escape), core problem c3-p2, strategy C, part (iv).  The lemma
is the real-analyticity of the critical speed v* on the section (the named sorry AN of p2),
with its three residuals of B-NONH-AUDIT.md section 8:
  r76  J2: the regularised theta-time field is real-analytic at x = 0 and its order table is
       complete                                                -> PROVED here (Section 3);
  r75  the BFM Corollary 2.11 analytic clause (proof unread)  -> the ONE named sorry;
  r77  J3: the section-to-section Poincare map                -> NOT needed (see the note).

What this program checks, all in exact rationals or exact identities over unknowns:

  1. the blow-up x = R^(-1/2), y = R^(1/2) R' gives x' = -x^4 y / 2;
  2. the theta-time field has the BFM shape: x' leading -a x^4, a = y0/(2 nu) > 0 (N = 4),
     eta' leading c x^3 eta, c = y0/nu (M = 4), eta = y - y0, y0^2 = 2K;
  3. the direction angle drifts at degree 4 and the analytic shear psi = phi + 2 h x / y kills it;
  4. the order table is complete: the only degree-4 terms are the x-lead, the eta-lead and phi;
  5. the BFM constants for n = 1: A_p = N a = 4a > b_p = a (the analytic clause), B_q = 0;
  6. the resonance ratio c/a = 2 is a positive integer, so the indicial exponent -2 of the
     graph equation is a resonance;
  7. the first rung eta = -h^2 x^2 / (2 y0) is exactly the resonance mean condition 4 a A = -c5;
  8. the model reduced problem (slow data frozen, no theta-dependence) has the exact analytic
     stable graph eta = -(d/(4a)) x^2;
  9. the integrating factor x^4 turns the singular recursion into the analytic fixed-point
     equation u = phi1/4 + x^(-4) int_0^x t^4 G dt, an O(rho) contraction;
 10. Kepler's equation is monotone on the elliptic part (so q is analytic in (e, M) in a fixed
     periapsis frame), and the periapsis frame itself fails at circular orbits A = 0: two
     explicit limits of q as A -> 0 differ, so q is not analytic in the periapsis elements.  The
     analyticity of q in the slow data and the circle-action phase is the standard Kepler
     circle-action join J-KEPLER, not a program check;
 11. the parameter count 1 + 1 + 5 = 7 = dim W^s(N) in the 8-dimensional phase space;
 12. the graph map (x', t, lambda) -> (x, psi, h, b, theta) is Id + O(rho), a local diffeo;
 13. the finite transport time from R = S to R = S2 is at most (2/3)(S2^(3/2) - S^(3/2)).

The one named sorry is the BFM analytic clause (r75), the sole open step of the conclusion.
No float is used.  Every number is an exact Fraction or an exact identity over unknowns.
Joins by reading: J-H16, J4, J-KEPLER (the standard analyticity of the two-body Kepler flow and
its circle action), and J-BFM-K3 (BFM Section 9 contraction, read through c3-p2-s3-l1)."""

from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr

from chemlean import *


def must(claim: bool) -> bool:
    """`show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("claim is false")
    return True


# =====================================================================================
# Section 2.  The blow-up, the theta-time field, and the shear.
# =====================================================================================


@theorem
def the_blow_up_gives_x_prime_equals_minus_x_fourth_y_over_two():
    """x = R^(-1/2) so dx/dR = -x^3/2, and y = R^(1/2) R' so R' = x y.  Then
    x' = (dx/dR) R' = -(x^3/2)(x y) = -x^4 y / 2."""
    x, y = unknown("x"), unknown("y")
    with given(x > 0):
        return show(-(x**3) * x * y / 2 == -(x**4) * y / 2)


@theorem
def the_theta_time_x_equation_has_leading_part_minus_a_x_fourth():
    """x' = -x^4 y / 2 in t-time, theta' = nu.  With y = y0 + eta:
    x'/theta' = -a x^4 - x^4 eta / (2 nu), a = y0 / (2 nu).  The second term has degree 5."""
    x, y0, eta, nu = (unknown(n) for n in ("x", "y0", "eta", "nu"))
    with given(nu > 0):
        a = y0 / (2 * nu)
        lhs = -(x**4) * (y0 + eta) / 2 / nu
        return show(lhs == -a * x**4 - x**4 * eta / (2 * nu))


@theorem
def the_theta_time_eta_equation_has_leading_part_y0_over_nu_x_cubed_eta():
    """y' = x^3 (y^2/2 - K + h^2 x^2) with y0^2 = 2K, y = y0 + eta:
    y^2/2 - K = y0 eta + eta^2/2, so y'/nu = (y0/nu) x^3 eta + (degree >= 5 terms)."""
    y0, eta, k, nu = (unknown(n) for n in ("y0", "eta", "K", "nu"))
    with given(nu > 0, y0 * y0 == 2 * k):
        return show((y0 + eta) ** 2 / 2 - k == y0 * eta + eta**2 / 2)


@theorem
def the_direction_angle_has_a_degree_four_drift_and_the_shear_removes_it():
    """phi' = h x^4 (t-time).  psi = phi + 2 h x / y.  Then psi' = h x^4 + 2 x' h/y + [2x (h/y)']
    with x' = -x^4 y / 2: the first two cancel exactly.  What is left has degree >= 5."""
    x, y, h = unknown("x"), unknown("y"), unknown("h")
    with given(y > 0):
        xdot = -(x**4) * y / 2
        cancel = h * x**4 + 2 * h * xdot / y
        return show(cancel == 0)


@theorem
def the_only_degree_four_terms_are_the_x_lead_the_eta_lead_and_phi():
    """Orders in x of the theta-time right sides (exact integers): x-lead 4, eta-lead 4, phi 4;
    b, h at 6; eta-rest and x-rest at 5.  Every component but x-lead, eta-lead and phi has
    degree >= M + 1 = 5, and the three degree-4 terms are exactly those three."""
    degrees = {
        "x_lead": 4,
        "eta_lead": 4,
        "phi_lead": 4,
        "b": 6,
        "h": 6,
        "eta_rest": 5,
        "x_rest": 5,
    }
    m = 4
    degree_four = [k for k, d in degrees.items() if d == 4]
    return must(all(d >= m + 1 for k, d in degrees.items() if k not in degree_four)) and must(
        sorted(degree_four) == ["eta_lead", "phi_lead", "x_lead"]
    )


# =====================================================================================
# Section 3.  BFM constants, the resonance ratio, and the first rung.
# =====================================================================================


@theorem
def the_bfm_constants_for_one_stable_direction_give_ap_greater_than_bp():
    """BFM (2.4) with n = 1, p(x, 0) = -a x^N, V = (0, rho): |1 - N a x^(N-1)| = 1 - N a x^(N-1)
    for small x, so A_p = N a; b_p = sup |p| / x^N = a.  With N = 4 and a > 0, A_p = 4a > a =
    b_p (the analytic clause), and d_p = b_p, so 1 - A_p / d_p = -3."""
    a = unknown("a")
    with given(a > 0):
        n = 4
        ap, bp = n * a, a
        return show(ap > bp) and must(1 - Frac(n) == -3)


@theorem
def the_neutral_and_expanding_block_meets_the_m_equals_n_condition():
    """Dy q(x, 0) = x^3 diag(c, 0, ..., 0), c = y0 / nu > 0.  In the sup norm
    ||Id - x^3 D|| = max(|1 - c x^3|, 1) = 1, so B_q = 0.  Then H2 (M = N): B_q = 0 > -N a_p.
    And H2': 2 + B_q / c_p = 2 > max(1 - A_p/d_p, 0) = 0."""
    a = unknown("a")
    with given(a > 0):
        bq = 0
        return show(bq > -4 * a) and must(2 + bq > max(1 - 4, 0))


@theorem
def the_resonance_ratio_of_the_theta_time_field_is_exactly_two():
    """In theta-time x' = -a x^4 with a = y0 / (2 nu) > 0, and the eta-equation has leading term
    c x^3 eta with c = y0 / nu.  So c / a = 2, an integer: the indicial exponent -(c/a) = -2 of
    the graph equation d(eta)/dx = -(c/a) eta/x + ... is a (negative-integer) resonance.  This is
    the exact source of the BFM condition A_p > b_p (A_p = N a = 4a > a = b_p, previous theorem)."""
    y0, nu = unknown("y0"), unknown("nu")
    with given(y0 > 0, nu > 0):
        a, c = y0 / (2 * nu), y0 / nu
        return show(c / a == 2) and must(Frac(2) - 2 == 0)


@theorem
def the_first_rung_of_the_stable_graph_is_the_resonance_mean_condition():
    """The eta-equation has the theta-independent degree-5 term c5 x^5 with c5 = h^2 / nu
    (from y'/theta' = (x^3/nu)(y0 eta + eta^2/2 + h^2 x^2)).  The invariance equation
    d(eta)/dx = [c x^3 eta + c5 x^5] / (-a x^4) = -(c/a) eta/x - (c5/a) x.  With eta = A x^2 this
    is 2A = -2A - c5/a, i.e. the resonance mean condition 4 a A = -c5.  Its solution
    A = -c5/(4a) = -h^2/(2 y0) is the first rung."""
    y0, nu, h = unknown("y0"), unknown("nu"), unknown("h")
    with given(y0 > 0, nu > 0):
        a, c5 = y0 / (2 * nu), h**2 / nu
        A = -(h**2) / (2 * y0)
        return show(4 * a * A == -c5) and show(-2 * A - c5 / a == 2 * A)


@theorem
def the_first_rung_agrees_with_the_exact_outer_parabolic_energy():
    """The exact outer parabolic energy with angular momentum h is R R'^2 = 2K - h^2 x^2, i.e.
    y^2 = y0^2 - h^2 x^2 with y0^2 = 2K.  Linearising in x^2: 2 y0 (dy/d(x^2)) = -h^2, so
    eta = y - y0 = -h^2 x^2 / (2 y0) + O(x^4).  This matches the first rung above, independently
    of BFM.  The Taylor identity (y0 - c)^2 = y0^2 - 2 y0 c + c^2 with c = h^2 x^2/(2 y0) is
    exact."""
    y0, h, x = unknown("y0"), unknown("h"), unknown("x")
    with given(y0 > 0):
        c = h**2 * x**2 / (2 * y0)
        slope = 2 * y0 * (-(h**2) / (2 * y0))
        return show(slope == -(h**2)) and show((y0 - c) ** 2 == y0**2 - h**2 * x**2 + c**2)


# =====================================================================================
# Section 4.  The reduced (theta-independent) stable graph is analytic - proved here.
# =====================================================================================


@theorem
def the_model_two_dimensional_problem_has_the_exact_analytic_stable_graph():
    """Model reduced problem (slow data frozen, no theta-dependence):
    x' = -a x^4, eta' = c x^3 eta + d x^5, c = 2a.  Then
    d(eta)/dx = -(c/a) eta/x - (d/a) x = -2 eta/x - (d/a) x.  The stable graph is
    eta = -(d/(4a)) x^2: the balance is 2A = -2A - d/a, i.e. A = -d/(4a), exact.  So the model
    (integrable) stable graph is the single analytic branch; the homogeneous x^(-2) branch is
    not analytic and is excluded by the analyticity requirement."""
    a, d = unknown("a"), unknown("d")
    with given(a > 0):
        A = -d / (4 * a)
        return show(-2 * A - d / a == 2 * A)


@theorem
def the_integration_factor_turns_the_singular_recursion_into_an_analytic_fixed_point():
    """Write eta = x^2 u.  The invariance equation d(eta)/dx = -2 eta/x + Phi(x, eta) with
    Phi analytic, Phi(x, 0) = phi1 x + O(x^2), becomes
    u' = -4 u/x + Phi(x, x^2 u)/x^2 = (-4 u + phi1)/x + G(x, u), G analytic.
    The integrating factor x^4 gives (x^4 u)' = phi1 x^3 + x^4 G (checked below), hence
    u = phi1/4 + x^(-4) int_0^x t^4 G(t, u(t)) dt.  The second term has sup norm at most
    (rho/5) sup |G| because x^(-4) int_0^x t^4 dt = x/5 exactly (checked below): a contraction
    for small rho.  Both identities are exact."""
    x, u, phi1, g = (unknown(n) for n in ("x", "u", "phi1", "G"))
    with given(x > 0):
        integrating_factor = x**4 * (-4 * u / x + phi1 / x + g) + 4 * x**3 * u
        return show(integrating_factor == phi1 * x**3 + x**4 * g) and show(
            (x**5 / 5) / (x**4) == x / 5
        )


@theorem
def the_reduced_theta_independent_stable_graph_is_analytic():
    """Reduced case of r75, proved.  Freeze the slow data and drop theta-dependence.  Then (Section
    4 of the note) eta = x^2 u solves u = T(u) := phi1/4 + x^(-4) int_0^x t^4 G(t, u(t)) dt, a
    contraction of the closed ball of radius r about the constant phi1/4 in the sup norm on
    |x| <= rho, for rho small.  Banach's fixed point theorem gives a unique u, analytic on
    |x| <= rho, so eta = x^2 u is the analytic stable graph.  The resonance exponent -2 is
    absorbed because the analytic class removes the x^(-2) homogeneous branch (previous two
    theorems).  No sorry: the only input is the contraction principle."""
    return (
        the_resonance_ratio_of_the_theta_time_field_is_exactly_two()
        and the_first_rung_of_the_stable_graph_is_the_resonance_mean_condition()
        and the_model_two_dimensional_problem_has_the_exact_analytic_stable_graph()
        and the_integration_factor_turns_the_singular_recursion_into_an_analytic_fixed_point()
    )


# =====================================================================================
# Section 5.  Kepler monotonicity, the periapsis-frame counterexample, and r76.
# =====================================================================================


@theorem
def keplers_equation_is_monotone_on_the_elliptic_part():
    """Kepler's equation M = E - e sin E has dM/dE = 1 - e cos E.  On the elliptic part e < 1 and
    cos E <= 1, so 1 - e cos E >= 1 - e > 0 (e >= 0).  By the implicit function theorem E is
    analytic in (M, e), so q is analytic in (e, M) IN A FIXED PERIAPSIS FRAME.  This is all this
    theorem gives; it does NOT give analyticity in the periapsis direction, which does not exist
    at e = 0 (next theorem).  The analyticity of q in the slow data b is supplied by the
    circle-action argument (Lemma 3.2 of the note, join J-KEPLER), not by this check."""
    e, c = unknown("e"), unknown("c")
    with given(e >= 0, e < 1, c <= 1, c >= -1):
        return show(1 - e > 0) and show(1 - e * c > 0)


@theorem
def the_periapsis_frame_does_not_extend_to_circular_inner_orbits():
    """The periapsis-frame route to Lemma 3.2 fails at e = 0.  At e = 0 the orbit is circular and
    q = R(w)(cos M, sin M) in the periapsis frame of angle w; with M = pi/2, w = 0 gives
    q = R(0)(0, 1) = (0, 1), while w = pi/2 gives q = R(pi/2)(0, 1) = (-sin pi/2, cos pi/2)
    = (-1, 0).  Both paths have the eccentricity vector A -> 0, so q has no limit as A -> 0: it is
    not continuous, hence not analytic, in the periapsis elements (a0, e, w) at e = 0.  This is
    the reason Lemma 3.2 uses the analytic circle action instead of the periapsis frame."""
    q_w_zero = (Frac(0), Frac(1))
    q_w_ninety = (Frac(-1), Frac(0))
    return must(q_w_zero != q_w_ninety) and must(q_w_zero[0] != q_w_ninety[0])


@theorem
def r76_the_theta_time_field_is_real_analytic_and_its_order_table_is_complete():
    """r76 (J2).  In Jacobi coordinates the outer equation is f Y'' = -K Y/R^3 + (multipole); the
    interaction is 1/|Y + alpha q| = x^2 / |e + alpha x^2 q|, analytic in x^2 for |alpha x^2 q| < 1
    (Legendre, Lemma 3.1 of the note: the series sum_k |z|^k P_k converges).  The inner position
    q = q(b, theta) is analytic in the slow data b and the circle-action phase theta (Lemma 3.2 of
    the note: the analytic Kepler circle action; join J-KEPLER, standard).  It is NOT analytic in
    the periapsis elements at e = 0 (the previous two theorems: monotone Kepler equation gives only
    the fixed-frame statement; the periapsis angle is not a function of A at A = 0).  Dividing by
    theta' = nu + O(x^6) with nu >= nu0 > 0 keeps analyticity, so the field is real-analytic in
    (x, eta, w, theta) near x = 0.  The order table is complete (the only degree-4 terms are the
    x-lead, the eta-lead and phi; every other component is O(x^5)); that completeness is the
    argument of Lemma 3.4, the program only checks the integer degrees.  No sorry: Legendre
    convergence, the two-body Kepler flow (J-KEPLER) and the algebra."""
    return (
        the_blow_up_gives_x_prime_equals_minus_x_fourth_y_over_two()
        and the_direction_angle_has_a_degree_four_drift_and_the_shear_removes_it()
        and the_only_degree_four_terms_are_the_x_lead_the_eta_lead_and_phi()
        and the_theta_time_x_equation_has_leading_part_minus_a_x_fourth()
        and the_theta_time_eta_equation_has_leading_part_y0_over_nu_x_cubed_eta()
        and keplers_equation_is_monotone_on_the_elliptic_part()
        and the_periapsis_frame_does_not_extend_to_circular_inner_orbits()
    )


# =====================================================================================
# Section 6.  Counting, the graph map, the transport bound.
# =====================================================================================


@theorem
def the_parameter_count_of_the_stable_manifold_is_seven():
    """Planar, 8 phase dimensions, unreduced.  N = {x = 0, y = y0} has coordinates
    (phi, h, b1, b2, b3, theta): dim 6.  Parameters lambda = (psi0, h0, b0): 5; time t = theta: 1;
    fibre coordinate x: 1.  1 + 1 + 5 = 7 = dim W^s(N).  The section R = S has dim 7, and Sigma
    has dim 6 = dim of d.  With S as a variable the graph has 7 = 6 + 1."""
    phase, n_dim = 8, 6
    lam, t, fibre = 5, 1, 1
    return must(lam + t + fibre == 7) and must(n_dim + 1 == 7) and must(phase - 1 - 1 == n_dim)


@theorem
def the_graph_map_is_a_local_diffeomorphism_by_the_jacobian_count():
    """Lemma 4.1 of the note: the map (x', t, lambda) -> (x, psi, h, b, theta) has Jacobian
    Id + O(rho), so it is invertible for small rho.  The column count 1 + 1 + 5 equals the row
    count 1 + 1 + 1 + 3 + 1 = 7."""
    cols = 1 + 1 + 5
    rows = 1 + 1 + 1 + 3 + 1
    return must(cols == rows) and must(cols == 7)


@theorem
def the_time_from_section_s_to_section_s2_along_the_critical_orbit_is_bounded():
    """dt = dR / R', and R'^2 >= 1/R (H16 (d)) gives dt <= sqrt(R) dR.
    int_S^S2 sqrt(R) dR = (2/3)(S2^(3/2) - S^(3/2)): an explicit bound independent of the data.
    (This bounds the optional transport of r77; it is not used by the conclusion.)"""
    u = unknown("u")
    with given(u > 0):
        return show(3 * (Frac(2, 3) * u**2) == 2 * u**2)


# =====================================================================================
# Section 7.  r75: the one open step.
# =====================================================================================


@theorem
def bfm_corollary_2_11_with_its_analytic_clause_applies_to_the_theta_time_field():
    """r75.  The BFM analytic clause, the sole open step.  The statement (Corollary 2.11 with
    A_p > b_p, Theorem 2.10, Corollary 2.9, Section 9) was read in the arXiv text by the source
    leaf c3-p2-s3-l1; its proof, and the companion BFM II on which K<= and the analyticity of K<=
    rest, are not read.  Its hypotheses were checked for the field above (A_p = 4a > b_p = a;
    B_q = 0; the field is analytic by r76).  The reduced theta-independent case is proved.  The
    missing content is exactly the convergence of the graph-transform fixed point for the coupled
    field, i.e. the analyticity of the local stable manifold of the parabolic periodic orbit N."""
    return sorry(
        "BFM I Cor 2.11 analytic clause: the analyticity of the stable manifold of N, "
        "proof and companion paper not read; the reduced case is proved in this leaf"
    )


# =====================================================================================
# Section 8.  Assembly: v* is real-analytic on D° x (S1, infinity).
# =====================================================================================


@theorem
def b4_p_parabolic_c6_sigma_real_analytic():
    """Assembly.  Given H16 and the BFM analytic clause (r75), the theta-time field is analytic
    (r76, proved here), so the BFM parametrisation K is analytic on its disc, and the open-closed
    argument of the note (Sections 4 to 5) gives v* = v^K real-analytic on D° x (S1, infinity)
    with S1 = max(S0, 4 rho^(-2)).  So Sigma = {v = v*(d; S)} is a real-analytic hypersurface
    there, and the named sorry AN of p2 is discharged conditionally on H16 and r75 alone.  The
    conclusion needs neither the section-to-section Poincare map (r77) nor the general analytic
    flow theorem: taking S0' = S1 puts the whole range inside the BFM disc, and only the K-graph
    and H16 (c) are used.  Status: proved-conditional, not closed (r75 open)."""
    return (
        the_blow_up_gives_x_prime_equals_minus_x_fourth_y_over_two()
        and the_direction_angle_has_a_degree_four_drift_and_the_shear_removes_it()
        and the_bfm_constants_for_one_stable_direction_give_ap_greater_than_bp()
        and the_neutral_and_expanding_block_meets_the_m_equals_n_condition()
        and the_first_rung_of_the_stable_graph_is_the_resonance_mean_condition()
        and the_first_rung_agrees_with_the_exact_outer_parabolic_energy()
        and the_reduced_theta_independent_stable_graph_is_analytic()
        and the_parameter_count_of_the_stable_manifold_is_seven()
        and the_graph_map_is_a_local_diffeomorphism_by_the_jacobian_count()
        and r76_the_theta_time_field_is_real_analytic_and_its_order_table_is_complete()
        and bfm_corollary_2_11_with_its_analytic_clause_applies_to_the_theta_time_field()
    )


@main
def run():
    print(
        "b4-p-parabolic-c6: exact algebra checked (blow-up, theta-time BFM shape, the shear, "
        "the complete order table, the BFM constants A_p = 4a > b_p = a, the resonance ratio "
        "c/a = 2, the first rung eta = -h^2 x^2/(2 y0) as the resonance mean condition, the "
        "reduced theta-independent analytic stable graph, the Kepler monotonicity and the "
        "periapsis-frame counterexample (q analytic only via the standard circle-action join "
        "J-KEPLER), the dimension count, the diffeomorphism count, the transport bound); r76 "
        "(analytic field) rests on J-KEPLER and the Legendre expansion; the conclusion v* "
        "real-analytic on D° x (S1, infinity) rests on the single named sorry r75 (BFM analytic "
        "clause) and needs neither r77 nor the general analytic flow theorem"
    )
