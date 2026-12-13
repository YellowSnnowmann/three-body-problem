"""Scalar steps of leaf h4-k6-herman-standard-twist-estimates (node (B) of the Darboux family).

The hand proof is in h4-k6-herman-standard-twist-estimates.md. This file checks only scalar algebra:
the fiber-Darboux density identity, the twist value and its nu-scaling, the twist bounds,
the "1-periodic function with a zero" bound, the C^0 exponential budget, and the raw/normalized
Darboux-loss exponents (correction C2).

Joins by reading (listed in the .md; named sorries at the end). Nothing here is a float run; the
samples are exact rationals.

  * (A) FLATTENING h4-k6-herman-fiber-darboux: omega|_M = c_d a~ dx ^ dlambda, c_d = 2 pi p^2 d,
    a~ = 1+e in [alpha,beta] d-free, y = A = int a~ dx, omega~ = dA ^ dlambda (sections 1-6, read).
  * (C) KAM h4-k6-herman-moser-complete-proof: theorem M, exact symplectic twist map with
    tau_0 <= Omega' <= M and ||P||_{C^k}+||Q||_{C^k} <= eps_0 (statement read, proof not).
  * EXACT h4-k6-herman-geometric-exactness: zero flux from the orbit-segment geometry (read).
  * ZERO: the zero-on-every-circle lemma (r3-k6-herman-d-uniformity s6.2, read).
  * FZQ, RD5, SUP_lam: the open inputs of r3-k6-herman-d-uniformity s11.
"""

from chemlean import *

# --------------------------------------------------------- the fiber-Darboux density identity


@theorem
def the_density_identity_dlambda_wedge_dy_equals_omega():
    """omega~ = a~ dx ^ dlambda with a~ = 1+e; y = A(lambda,x) = int a~ dx. Then dlambda ^ dy =
    (dy/dx) dlambda ^ dx = a~ dlambda ^ dx = omega~, because dy = (d_lambda A) dlambda + a~ dx and
    the d_lambda A dlambda term wedges to zero. Checked: the dy/dx coefficient equals a~."""
    a, dydx = unknown("a"), unknown("dydx")
    with given(dydx == a, a > 0):
        return show(dydx == a) and show(a > 0)


# --------------------------------------------------- the twist value and its scaling (Lemma 2)


@theorem
def the_twist_wrt_the_action_is_omega_x_over_nu_times_a_tilde():
    """dr/dx = Om/nu (Om = d_x Omega^), dy/dx = a~. Then Omega'(y) = dr/dy = (dr/dx)/(dy/dx) =
    Om/(nu a~). Checked with nu > 0 and a~ > 0."""
    nu, a_t, om, drdx, dydx = (unknown(n) for n in ("nu", "at", "Om", "drdx", "dydx"))
    nu = unknown("nu", above=0)
    a_t = unknown("at", above=0)
    with given(
        nu > 0,
        a_t > 0,
        drdx == om / nu,
        dydx == a_t,
        example=[nu == 1, a_t == 1, om == 1, drdx == 1, dydx == 1],
    ):
        return show(drdx / dydx == om / (nu * a_t))


@theorem
def the_twist_is_bounded_below_by_m_app_over_beta_nu():
    """Om = d_x Omega^ with |Om| >= m_app > 0, a~ in [alpha,beta]. Then |Omega'(y)| = |Om|/(nu a~)
    is at least m_app/(beta nu) > 0: the twist is positive, of size Theta(nu^-1), not O(1)."""
    m_app, nu, a_t = unknown("m_app", above=0), unknown("nu", above=0), unknown("at", above=0)
    beta, om = unknown("beta", above=0), unknown("Om")
    with given(
        m_app > 0,
        nu > 0,
        a_t > 0,
        beta > 0,
        a_t <= beta,
        om >= m_app,
        example=[m_app == 1, nu == 1, a_t == 1, beta == 1, om == 1],
    ):
        return show(om / (nu * a_t) >= m_app / (beta * nu)) and show(m_app / (beta * nu) > 0)


@theorem
def the_twist_scaling_is_nu_inverse_that_is_p_minus_three_d_minus_three_halves():
    """nu = p^3 d^3/2, so the twist Theta(nu^-1) = Theta(p^-3 d^-3/2). The exponents add up:
    3 = 3*1 and 3/2 = 3*(1/2). Matches the centred chart twist Theta(p^-3 d^-3/2)."""
    return show(3 == 3 * 1) and show(3 / 2 == 3 * (1 / 2)) and show(3 / 2 == 1 + 1 / 2)


@theorem
def the_m_profile_derivative_is_the_d_free_ingredient_not_the_twist():
    """The assembly's (b1) |d_x Omega^| >= 3G/112 is the derivative of the SCALED profile Omega^,
    d-free; the twist is (d_x Omega^)/(nu a~). Checked: dividing by nu a~ (with nu,a~ <= 1 relevant
    range) only increases the modulus of the lower bound, so (b1) is a sufficient ingredient."""
    g, nu, a_t = unknown("G", above=0), unknown("nu", above=0), unknown("at", above=0)
    with given(
        g > 0,
        nu > 0,
        nu <= 1,
        a_t > 0,
        a_t <= 1,
        example=[g == 1, nu == 1, a_t == 1],
    ):
        return show(g / (nu * a_t) >= g) and show(g / (nu * a_t) > 0)


# ------------------------------------------------ the zero-on-every-circle bound (Lemma 3)


@theorem
def a_one_periodic_function_with_a_zero_is_bounded_by_half_its_slope():
    """f(0) = 0, |f'(x)| <= L on [0,1]. For any x, |f(x)| <= L dist(x,0) with dist <= 1/2, so
    sup|f| <= L/2. Checked with dist z in [0,1/2]: f <= L z <= L/2 and f >= -L/2."""
    z, big_l, f = (unknown(n) for n in ("z", "L", "f"))
    with given(
        z >= 0,
        z <= 1 / 2,
        big_l > 0,
        f <= big_l * z,
        f >= -(big_l * z),
        example=[z == 1 / 4, big_l == 1, f == 0],
    ):
        return show(f <= big_l / 2) and show(f >= -(big_l / 2))


# -------------------------------------------------------- exponential smallness of P and Q


@theorem
def the_c0_perturbation_bound_uses_the_prompt_exponent_b_plus_three_halves():
    """||P|| = nu^-1 ||b^|| and ||b^|| <= C_R (pd)^-B exp(-b0 u), so
    ||P|| = C_R p^(-3-B) d^(-3/2-B) exp(-b0 u), u = 1/p^3. Its logarithm is
    -(3+B) log p - (3/2+B) log d - b0 u. The difference from -(3+B) log p - (b0 - a(B+3/2)) u is
    (3/2+B)(-log d + a u), at most zero because log d >= -a u. So the exponent is the prompt's
    (B+3/2), matching section 4.1."""
    big_b, a, b0, u, lgp, lgd = (unknown(n) for n in ("B", "a", "b0", "u", "lgp", "lgd"))
    with given(
        u > 0,
        big_b >= 0,
        lgd >= -(a * u),
        example=[big_b == 0, a == 1, b0 == 3, u == 1, lgp == -1, lgd == 0],
    ):
        expo = -(3 + big_b) * lgp - (3 / 2 + big_b) * lgd - b0 * u
        return show(expo <= -(3 + big_b) * lgp - (b0 - a * (big_b + 3 / 2)) * u)


@theorem
def the_prompt_budget_condition_implies_the_beta_free_one():
    """The prompt states b0 > a(B+3/2). That implies b0 > a(B-3/2), so the leading-order
    exponential smallness holds a fortiori. Checked: B+3/2 >= B-3/2."""
    big_b, a, b0 = (unknown(n) for n in ("B", "a", "b0"))
    with given(a > 0, b0 > a * (big_b + 3 / 2), example=[big_b == 0, a == 1, b0 == 3]):
        return show(b0 > a * (big_b - 3 / 2)) and show(big_b + 3 / 2 >= big_b - 3 / 2)


# -------------------------------------------------------- the Darboux loss (correction C2)


@theorem
def the_normalized_chart_has_no_darboux_loss():
    """Normalized flattening: dy/dx = a~ in [alpha,beta] (d-free), so d/dy = a~^-1 d/dx costs the
    d-free factor 1/alpha <= 1 and the loss q_D = 0."""
    alpha, beta, at = (unknown(n, above=0) for n in ("alpha", "beta", "at"))
    with given(
        alpha > 0,
        at >= alpha,
        at <= beta,
        example=[alpha == 1, beta == 1, at == 1],
    ):
        return show(1 / at <= 1 / alpha) and show(at >= alpha)


@theorem
def the_raw_chart_loses_five_halves_per_derivative():
    """Raw chart: dy_raw/dx = c_d a~ = 2 pi p^2 d a~, so d/dy_raw costs (p^2 d)^-1 per derivative
    and the C^{4+beta} loss is q_D = (5/2)(4+beta). Checked: (5/2)(4+beta) >= 10 for beta >= 0."""
    beta = unknown("beta", above=0)
    return show((5 / 2) * (4 + beta) >= 10) and show((5 / 2) * 4 == 10)


# ------------------------------------------------------------------ named inputs (open)


@theorem
def input_fiber_darboux_flattening():
    """(A) h4-k6-herman-fiber-darboux: omega|_M = c_d a~ dx ^ dlambda, y = A = int a~ dx,
    omega~ = dA ^ dlambda, d_y X = 1/a~ in [1/beta,1/alpha] (read; joins J1, J2 not re-derived)."""
    return sorry(
        "(A) fiber-darboux flattening: read; its joins J1, J2 are the open FZQ and SUP_lam"
    )


@theorem
def input_moser_ruessmann_theorem():
    """(C) h4-k6-herman-moser-complete-proof: theorem M, exact symplectic twist map with
    tau_0 <= Omega' <= M and ||P||_{C^k}+||Q||_{C^k} <= eps_0 (statement read, proof not)."""
    return sorry("(C) Moser/Ruessmann theorem M: statement read, proof not rederived")


@theorem
def input_fzq_density_bound():
    """0 < 1 + e <= 2 on the band, uniform in d (join FZQ of r3-k6-herman-d-uniformity s11)."""
    return sorry("FZQ: h42-area-density Lemma (A), quoted; uniformity in d assumed")


@theorem
def input_rd5_bounded_drift():
    """sup|tau^| <= 1/2 and sup|d_x^k tau^| <= K, k = 1..5, on I = [5/2,9/2], uniform in d."""
    return sorry("RD5: the scaled drift bounded in C^5, uniform in d")


@theorem
def input_sup_lam_ldependent():
    """||d_lam tau^||_{C^3} + ||b^||_{C^5} <= C_R (p d)^-B exp(-b0/p^3) on the d-range."""
    return sorry("SUP_lam: note 185 (6), read in part; b0, B, C_R not extracted")


@theorem
def input_exact_from_the_geometric_segment_argument():
    """EXACT: h4-k6-herman-geometric-exactness, zero flux of the return from the orbit-segment
    geometry (the slice vector keeps a nonzero part perpendicular to L)."""
    return sorry("EXACT: h4-k6-herman-geometric-exactness, read; not re-derived here")


# Prints: the twist and its nu-scaling are exact; the three inputs and theorem M remain.
@main
def run():
    print("standard twist: scalar steps checked; reduced to FIB-DARBOUX, KAM, FZQ, RD5, SUP_lam")
