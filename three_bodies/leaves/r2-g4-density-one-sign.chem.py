"""Scalar steps of the lemma r2-g4-density-one-sign (see the markdown beside it).

Joins by reading, which no program here checks: (D) the restriction of the invariant two-form to the
graph M = {z = h(lambda,t)} is 2 pi p^2 (1+eta(lambda,t)) dt^dlambda with |eta| <= C p^J' on 2d <= t
<= 5d (note 184 sec 4, read, not re-derived); (R1 to R3) of h43-herman-normal-form (W_t = Omega0' + o(1)
uniformly, and the chart (lambda,r) with t = T(lambda,r)); (S) the loop integral of the section
one-form is preserved by the graph map (note 184 sec 4, read). The area of an annulus between two
disjoint essential curves is positive: named sorry. Each other theorem checks one real-number step.
"""

from chemlean import *


@theorem
def the_pairing_in_the_new_chart_is_minus_T_r_times_the_old_one():
    """omega(u,v) = K (u_t v_lam - u_lam v_t). With u = d_lam + T_lam d_t = (1, s) and v = d_r = T_r d_t = (0, c)
    in (lam, t) components, omega(u,v) = K (s*0 - 1*c) = -K c. So dt^dlam = T_r dr^dlam = - T_r dlam^dr."""
    K, s, c = (unknown(x) for x in ("K", "s", "c"))
    return show(K * (s * 0 - 1 * c) == -K * c)


@theorem
def the_slope_of_T_in_r_is_p_cubed_over_W_t():
    """r = W/p^3 - n - g, so r_t = W_t/p^3 and T_r = 1/r_t = p^3/W_t."""
    p, Wt = unknown("p"), unknown("Wt")
    with given(p > 0, Wt < 0):
        return show(1 / (Wt / p**3) == p**3 / Wt)


@theorem
def the_density_is_positive_and_equals_two_pi_p_fifth_over_abs_W_t():
    """a = -K T_r with K = tau2 p^2 (1+eta), tau2 = 2 pi: a = tau2 p^5 (1+eta) / (-W_t), positive when W_t < 0, eta > -1."""
    tau2, p, eta, Wt = (unknown(x) for x in ("tau2", "p", "eta", "Wt"))
    with given(tau2 > 0, p > 0, eta > -1, Wt < 0):
        a = -(tau2 * p**2 * (1 + eta)) * (p**3 / Wt)
        return show(a == tau2 * p**5 * (1 + eta) / (-Wt)) and show(a > 0)


@theorem
def the_density_is_between_two_multiples_of_p_fifth():
    """If |eta| <= 1/2 and m <= -W_t <= M (m > 0), then tau2 p^5/(2M) <= a <= 3 tau2 p^5/(2m)."""
    tau2, p, eta, w, m, M = (unknown(x) for x in ("tau2", "p", "eta", "w", "m", "M"))
    with given(tau2 > 0, p > 0, m > 0, w >= m, w <= M, eta >= -exact("1/2"), eta <= exact("1/2")):
        a = tau2 * p**5 * (1 + eta) / w
        lo = tau2 * p**5 / (2 * M)
        hi = 3 * tau2 * p**5 / (2 * m)
        return show(a >= lo) and show(a <= hi)


@theorem
def the_slope_of_the_period_has_one_sign_on_the_strip():
    """W_t = Omega0' + e with -M <= Omega0' <= -m, |e| <= m/4 gives W_t < 0 and 3m/4 <= -W_t <= M + m/4.
    M is the true bound M_d = (3/2) K (rho/2)^(3/2) (2d)^(-5/2), about 9.9 m_d; it is not tied to m."""
    Om, e, m, M = (unknown(x) for x in ("Om", "e", "m", "M"))
    with given(m > 0, Om <= -m, Om >= -M, e >= -m / 4, e <= m / 4):
        return show(Om + e < 0) and show(-(Om + e) >= 3 * m / 4) and show(-(Om + e) <= M + m / 4)


@theorem
def the_factor_p_fifth_cannot_change_the_sign_of_the_stokes_integral():
    """If a >= c p^5 > 0 pointwise and the area A > 0 then the integral I >= c p^5 A is positive for every p > 0.
    The scale p^5 multiplies both sides of 'I = 0', so it cannot rescue a zero."""
    c, p, A, I = (unknown(x) for x in ("c", "p", "A", "I"))
    with given(c > 0, p > 0, A > 0, I >= c * p**5 * A):
        return show(c * p**5 * A > 0) and show(I > 0)


@theorem
def a_density_of_changing_sign_would_allow_a_zero_integral():
    """Why one sign matters: a = +x on one part and -x on a part of equal area gives integral 0."""
    x, A = unknown("x"), unknown("A")
    with given(x > 0, A > 0):
        return show(x * A + (-x) * A == 0)


@theorem
def the_density_formula_and_the_loop_integral_join():
    """(D) the 2-form is 2 pi p^2 (1+eta) dt^dlam with eta small; (S) the graph map preserves loop integrals.

    Not shown. Both are read from note 184 sec 4 and are not re-derived here.
    """
    return sorry(
        "D: restricted invariant 2-form = 2 pi p^2 (1+eta) dt^dlam, |eta|_{C^0} <= C p^J' (note 184 sec 4);"
        " S: the graph map preserves the integral of the section primitive over loops (note 184 sec 4)"
    )


@theorem
def the_annulus_between_disjoint_essential_curves_has_positive_area():
    """Two disjoint essential Jordan curves of the cylinder, both in the strip, bound a region of non-empty interior.

    Not shown. Plane topology (Jordan-Schoenflies on the cylinder); stated, not proved, here.
    """
    return sorry("annulus between two disjoint essential simple closed curves in the strip has positive Lebesgue area")


@theorem
def the_lemma_r2_g4_density_one_sign():
    """Scalar steps and the named sorries together give the lemma of the markdown."""
    return (
        the_pairing_in_the_new_chart_is_minus_T_r_times_the_old_one()
        and the_slope_of_T_in_r_is_p_cubed_over_W_t()
        and the_density_is_positive_and_equals_two_pi_p_fifth_over_abs_W_t()
        and the_density_is_between_two_multiples_of_p_fifth()
        and the_slope_of_the_period_has_one_sign_on_the_strip()
        and the_factor_p_fifth_cannot_change_the_sign_of_the_stokes_integral()
        and a_density_of_changing_sign_would_allow_a_zero_integral()
        and the_density_formula_and_the_loop_integral_join()
        and the_annulus_between_disjoint_essential_curves_has_positive_area()
    )
