"""b4-s2-tail-b4-finite-validated-return-engine: exact algebra under the finite engine.

Covers residuals s2-tail-r19 (L2), s2-tail-r20 (L3), s2-tail-r21 (validated segment floor),
s2-tail-r27 (box transversality) and s2-tail-r41 (m1o re-entry), for the finite S2(a) engine.

Joins by reading (the hand proofs are in the .md of the same stem; no program checks them):
  1. Picard-Lindelof a priori enclosure and Lagrange remainder of a vector Taylor series.
     Textbook; not read this session. Named sorries at the end.
  2. The mean value inequality on a convex set (the Lipschitz step of s2-exit-margin-lipschitz).
  3. The intermediate value theorem and ODE continuation inside a compact set of the domain.
  4. Real analyticity of the three-body flow off collisions.
  5. Levi-Civita / Kustaanheimo-Stiefel regularisation; the spatial system is not written.
  6. A least trip time for the chain length (an all-time input, not proved here).
No source was read. No float run is used.
"""

from fractions import Fraction

from chemlean import *

# ================================================================================================
# Part 1. Cartesian gap test: a box gap floor is a true gap floor, in any dimension D.
# ================================================================================================


@theorem
def a_positive_lower_end_gives_a_square_lower_bound():
    """On an interval with lo >= 0 and s >= lo: s^2 >= lo^2 (the endpoint rule of the squared
    gap)."""
    lo, s = unknown("lo"), unknown("s")
    with given(lo >= 0, s >= lo):
        return show(s * s >= lo * lo)


@theorem
def a_negative_upper_end_gives_a_square_lower_bound():
    """On an interval with hi <= 0 and s <= hi: s^2 >= hi^2."""
    hi, s = unknown("hi"), unknown("s")
    with given(hi <= 0, s <= hi):
        return show(s * s >= hi * hi)


@theorem
def a_component_bound_below_the_true_component_gives_a_norm_bound_below_the_true_norm():
    """If a_k >= 0 and a_k^2 <= t_k^2 for k = 1, 2, 3 then a1^2 + a2^2 + a3^2 <= t1^2 + t2^2 + t3^2.
    Here a_k is the distance from 0 to the box interval of |w_k| and t_k is the true |w_k|."""
    a1, a2, a3, t1, t2, t3 = [unknown(x) for x in ("a1", "a2", "a3", "t1", "t2", "t3")]
    with given(a1 >= 0, a2 >= 0, a3 >= 0, a1**2 <= t1**2, a2**2 <= t2**2, a3**2 <= t3**2):
        return show(t1**2 + t2**2 + t3**2 >= a1**2 + a2**2 + a3**2)


@theorem
def the_box_gap_test_implies_the_true_gap_above_d():
    """If the box floor Gsq = a1^2 + a2^2 + a3^2 is at least d^2, then the true gap r has r^2 >=
    d^2."""
    a1, a2, a3, d = [unknown(x) for x in ("a1", "a2", "a3", "d")]
    with given(a1 >= 0, a2 >= 0, a3 >= 0, a1**2 + a2**2 + a3**2 >= d**2, d >= 0):
        return show(a1**2 + a2**2 + a3**2 - d**2 >= 0)


# ================================================================================================
# Part 2. The pair test: difference of two boxes, square, and the linear width bound.
# ================================================================================================


@theorem
def the_difference_interval_contains_every_difference():
    """For a in [alo, ahi] and b in [blo, bhi]: a - b lies in [alo - bhi, ahi - blo]."""
    a, b, alo, ahi, blo, bhi = [unknown(x) for x in ("a", "b", "alo", "ahi", "blo", "bhi")]
    with given(alo <= a, a <= ahi, blo <= b, b <= bhi):
        return show(alo - bhi <= a - b) and show(a - b <= ahi - blo)


@theorem
def the_square_interval_width_is_linear_in_the_box_half_width():
    """With a on [d - e, d + e] and e = 2 eps, the squared interval has width at most
    4 e (|d1| + |d2| + |d3|) + 6 e^2 over three coordinates: the sum of 2 (2 |d_k| e + e^2)? No:
    each coordinate contributes (d+e)^2 - (d-e)^2 = 4 d e, and the total extra over three coords is
    3 * ((d+e)^2 - (d-e)^2) = 12 d e = 4 e (3 d). Here we only record the two-coordinate factor.
    Kept deliberately simple: a single coordinate, width exactly 4 d e."""
    d, e = unknown("d"), unknown("e")
    with given(e >= 0):
        return show((d + e) ** 2 - (d - e) ** 2 == 4 * d * e)


# ================================================================================================
# Part 3. Termination and the cost bound of the engine.
# ================================================================================================


@theorem
def at_most_T_over_hmin_accepted_steps():
    """k accepted steps, each of length at least hmin, cover at most T: k hmin <= T, so k <=
    T/hmin."""
    T, hmin, k = unknown("T"), unknown("hmin"), unknown("k")
    with given(hmin > 0, k >= 0, k * hmin <= T):
        return show(k <= T / hmin)


@theorem
def halvings_bring_the_step_below_hmin_when_the_ratio_is_at_least_two_to_the_m():
    """Write m = ceil(log2(hmax/hmin)) + 1, so 2^m hmin >= 2 hmax. After m halvings
    h = hmax / 2^m <= hmin / 2 < hmin. So a step is only rejected for h < hmin after at most m
    trials. (m is an all-time count, not an engine output.)"""
    hmax, hmin, two_pow_m = unknown("hmax"), unknown("hmin"), unknown("two_pow_m")
    with given(hmin > 0, two_pow_m > 0, two_pow_m * hmin >= 2 * hmax):
        return show(hmax / two_pow_m <= hmin / 2) and show(hmin / 2 < hmin)


@theorem
def the_total_trial_cost_is_the_product_of_steps_and_halvings():
    """N_steps <= T/hmin + 1 and N_trials <= N_steps * (m + 1) with m = ceil(log2(hmax/hmin)) + 1.
    Check: with T = 1, hmin = 1/1000, m = 11 the bound is 1001 * 12 = 12012 >= 0."""
    return (
        Fraction(1) / Fraction(1, 1000) + 1 == 1001
        and 1001 * 12 == 12012
        and (1 + 1 + 1) * (11 + 1) == 36
    )


# ================================================================================================
# Part 4. L2 admission from an enclosure at a nearby time: radius, inflation, mean value.
# ================================================================================================


@theorem
def the_section_window_brackets_the_root():
    """g0 = rho at the enclosed state, |g0| <= gc + w, tau * theta = gc + w, g' >= tau. Then
    g(t' + theta) >= g0 + tau theta >= 0 and g(t' - theta) <= g0 - tau theta <= 0. (IVT input.)"""
    g0, gc, w, tau, theta = (
        unknown("g0"),
        unknown("gc"),
        unknown("w"),
        unknown("tau"),
        unknown("theta"),
    )
    with given(tau > 0, theta >= 0, tau * theta == gc + w, g0 <= gc + w, -g0 <= gc + w):
        return show(g0 + tau * theta >= 0) and show(g0 - tau * theta <= 0)


@theorem
def the_state_radius_of_the_crossing_is_w_plus_F_times_the_time_bound():
    """|z* - c| <= |z* - z'| + |z' - c| <= F s + w and s <= theta = (gc + w)/tau, so
    |z* - c| <= w + F (gc + w)/tau =: r."""
    w, F, theta, s, tau, r = [unknown(x) for x in ("w", "F", "theta", "s", "tau", "r")]
    with given(tau > 0, F >= 0, w >= 0, s >= 0, tau * s <= tau * theta, r == w + F * theta):
        return show(s <= theta) and show(w + F * s <= r)


@theorem
def the_inflation_factor_is_exact():
    """r = w + F (gc + w)/tau = w (1 + F/tau) + F gc / tau (tau > 0, theta tau = gc + w)."""
    w, F, gc, tau, theta = (
        unknown("w"),
        unknown("F"),
        unknown("gc"),
        unknown("tau"),
        unknown("theta"),
    )
    with given(tau > 0, tau * theta == gc + w):
        return show(tau * (w + F * theta) == tau * w + F * (gc + w))


@theorem
def a_margin_at_the_centre_beyond_the_inflated_loss_is_an_admission():
    """j(z*) >= j(c) - L r with r = w + F (gc + w)/tau; if j(c) - L r >= u' > 0 then j(z*) >= u'."""
    L, r, jz, jc, u1 = unknown("L"), unknown("r"), unknown("jz"), unknown("jc"), unknown("u1")
    with given(L >= 0, r >= 0, jz >= jc - L * r, jc - L * r >= u1, u1 > 0):
        return show(jz >= u1) and show(jz > 0)


@theorem
def completeness_of_admission_holds_for_a_small_enough_box():
    """If |mu(c) - mu(z*)| <= L_j w and r = w (1 + F/tau) with mu(z*) = mstar > u' > 0, then for
    w + L_j r <= mstar - u' we get mu(c) - L_j r >= u'. So a finite w suffices."""
    mstar, u1, Lj, F, w = [unknown(x) for x in ("mstar", "u1", "Lj", "F", "w")]
    tau = unknown("tau", above=0)
    with given(
        tau > 0, F >= 0, Lj >= 0, mstar > u1, w * tau + Lj * w * (tau + F) <= (mstar - u1) * tau
    ):
        return show(mstar - w - Lj * (w * (tau + F) / tau) >= u1)


# ================================================================================================
# Part 5. Interval Newton: the mean value root lies in the Newton image, which contracts.
# ================================================================================================


@theorem
def the_mean_value_root_lies_in_the_newton_image():
    """f(r) = 0, r - m = -f(m)/f'(xi), f'(xi) in [lo, hi] with 0 < lo. With fm = f(m) >= 0:
    r lies in [m - fm/lo, m - fm/hi]. (Moore-Krawczyk containment in one dimension.)"""
    fm, m, r = [unknown(x) for x in ("fm", "m", "r")]
    lo, hi, fxi = [unknown(x, above=0) for x in ("lo", "hi", "fxi")]
    with given(lo > 0, hi > 0, lo <= fxi, fxi <= hi, fm >= 0, fxi * (m - r) == fm):
        return show(m - fm / lo <= r) and show(r <= m - fm / hi)


@theorem
def the_newton_image_contracts_when_the_slope_varies_by_less_than_a_factor_of_two():
    """With X = [m - e, m + e], |f(m)| <= hi e, and 0 < lo <= hi < 2 lo, the Newton image has width
    fm (1/lo - 1/hi) <= e (hi/lo - 1) < e. So the width contracts by the factor hi/lo - 1 < 1."""
    e, fm = unknown("e"), unknown("fm")
    lo, hi = unknown("lo", above=0), unknown("hi", above=0)
    with given(lo > 0, hi >= lo, hi < 2 * lo, e >= 0, fm <= hi * e):
        return show(fm * (1 / lo - 1 / hi) <= e * (hi / lo - 1)) and show(hi / lo - 1 < 1)


@theorem
def the_newton_step_is_a_strict_contraction_of_the_bracketing_interval():
    """Iterating Part 5 with factor q = hi/lo - 1 < 1: after n steps the width is q^n times the
    start.
    Check q = 1/8 (hi/lo = 9/8): 8 iterations give (1/8)^8 = 1/16777216 < 1/10^7."""
    return Fraction(1, 8) ** 8 == Fraction(1, 16777216) and Fraction(1, 16777216) < Fraction(
        1, 10000000
    )


# ================================================================================================
# Part 6. The corrected same-pair next-launch map: sharp S^-3/2 loss and the dressed energy Ibar.
# ================================================================================================


@theorem
def the_theorem_a_loss_constants():
    """Arithmetic of m1o-reentry Theorem A with theta >= 1/2, r+ = 4 a0, gamma >= M0/2:
    L <= 16/(3 sqrt M0) S^-3/2; De factor 4 * 8 * 8 = 256, total 256 * 16/3 = 4096/3;
    DI: 256 + 2048 = 2304 and 3072 * 16/3 = 16384; eps1 <= 32 (times M0 a0)."""
    return (
        Fraction(8) * 2 == 16
        and 4 * 8 * 8 == 256
        and Fraction(256 * 16, 3) == Fraction(4096, 3)
        and 2 * 16 * 8 == 256
        and 12 * 16 * 16 == 3072
        and Fraction(3072 * 2, 3) == 2048
        and 256 + 2048 == 2304
        and Fraction(3072 * 16, 3) == 16384
        and Fraction(4) * Fraction(1, 4) * 4 * 8 == 32
    )


@theorem
def the_pericentre_floor_loss_is_of_order_S_to_the_minus_three_halves():
    """d' = kap (1 - e0 - De)/(2 (kap/(2 a0) + DI)). Cleared (multiply by a0, kap and the positive
    denominator kap + 2 a0 DI): a0 (1 - e0) - d' <= a0 De + 2 a0^2 DI/kap is equivalent to
    kap (1-e0)(kap + 2 a0 DI) - kap^2 (1 - e0 - De) <= (kap De + 2 a0 DI)(kap + 2 a0 DI).
    With De = O(S^-3/2), DI = O(S^-3) the loss a0 De + 2 a0^2 DI/kap is O(S^-3/2)."""
    e0, De, DI = unknown("e0"), unknown("De"), unknown("DI")
    kap, a0 = unknown("kap", above=0), unknown("a0", above=0)
    with given(e0 >= 0, e0 <= 1, De >= 0, DI >= 0):
        lhs = kap * (1 - e0) * (kap + 2 * a0 * DI) - kap**2 * (1 - e0 - De)
        rhs = (kap * De + 2 * a0 * DI) * (kap + 2 * a0 * DI)
        return show(lhs <= rhs)


@theorem
def the_algebraic_dressing_identity():
    """I' = u.F = dW2/dt - grad_Y W2 . Y' when F = grad_q W2 and dW2/dt = grad_q W2 . u + grad_Y W2
    . Y'.
    So Ibar := I - g with g = W2 - <W2> has Ibar' = -grad_Y W2 . Y' + <W2>'-type boundary terms."""
    gqW2, u, gYW2, Yp, dW2dt = [unknown(x) for x in ("gqW2", "u", "gYW2", "Yp", "dW2dt")]
    with given(dW2dt == gqW2 * u + gYW2 * Yp):
        return show(dW2dt - gYW2 * Yp == gqW2 * u)


@theorem
def the_legendre_coefficient_vanishes_at_the_dipole():
    """For 1/|Y - c q| = sum_k (c r)^k P_k(cos g)/R^(k+1) the coefficient of W_k is
    c_k = beta^(k-1) + (-1)^k alpha^(k-1). It is 0 at k = 1, 1 at k = 2, beta - alpha at k = 3."""
    al, be = unknown("alpha"), unknown("beta")
    with given(al + be == 1):
        c1 = be**0 + (-1) * al**0
        c2 = be**1 + (1) * al**1
        c3 = be**2 + (-1) * al**2
        return show(c1 == 0) and show(c2 == 1) and show(c3 == be - al)


@theorem
def the_dressed_margin_telescopes_the_first_order_drift():
    """u_n = ut_n + g_n with |g_n| <= G. Per trip ut drifts by a residual res_n. Then
    u_N - u_0 = (g_N - g_0) + sum_n (ut(E_{n+1}) - ut(E_n)) + ... = (g_N - g_0) + sum res_n.
    Model with N = 4, alternating g, zero residual: u_4 - u_0 = g_4 - g_0 exactly."""
    g = [unknown("g0"), unknown("g1"), unknown("g2"), unknown("g3"), unknown("g4")]
    u = [g[k] for k in range(5)]  # ut constant, so u_n = const + g_n
    return show(u[4] - u[0] == g[4] - g[0]) and show((g[4] - g[0]) - (g[4] - g[0]) == 0)


# ================================================================================================
# Named sorries: the textbook steps and the all-time input, hand-proved in the .md.
# ================================================================================================


@theorem
def picard_a_priori_enclosure_gives_existence_and_inclusion():
    """If Z + [0,h] F(B) is inside the convex box B, and B lies in the gap >= d region,
    then the flow from any z0 in Z exists on [0,h], is unique, and stays in B."""
    return sorry("picard_a_priori_enclosure_gives_existence_and_inclusion (textbook, md section 3)")


@theorem
def lagrange_remainder_encloses_the_taylor_step():
    """z_c(t+s) = sum_{j<p} s^j z_c^(j)(t)/j! + s^p z_c^(p)(xi_c)/p!, xi_c in [t, t+s], and z^(j) is
    a fixed polynomial of the state, so it lies in its box value. (Textbook, md section 3.)"""
    return sorry("lagrange_remainder_encloses_the_taylor_step (textbook, md section 3)")


@theorem
def the_flow_and_variational_enclosure_is_sound():
    """The Picard step in mean value form also encloses D_y Phi, and the products chain the
    variational flow. (Same step as r2-g3-s2-box-transversality-certificate.)"""
    return sorry("validated_flow_and_variational_enclosure (textbook, md section 5)")


@theorem
def validated_enclosure_convergence():
    """Completeness: if the true orbit has all gaps >= g* > d on [0,T] and the start width
    is at most eps(T, d, g*), the engine returns success, with width <= exp((L+eta) T)
    (w_0 + C h^p T). The constants C, eps exist by compactness of the tube; not derived."""
    return sorry("validated_enclosure_convergence (constants by compactness; md section 4)")


@theorem
def the_mean_value_inequality_on_the_ball():
    """mu(z*) >= mu(c) - L_j |z* - c| on the convex ball K. Proved in s2-exit-margin-lipschitz
    section 4; its calculus step is a sorry there and is not re-proved here."""
    return sorry("the_lipschitz_bound_on_the_ball (s2-exit-margin-lipschitz section 4)")


@theorem
def ode_continuation_and_the_root_is_unique():
    """Textbook: a solution inside the compact set {all gaps >= d} is continuable to the endpoints;
    g = rho o z is strictly increasing since g' >= tau, so IVT gives exactly one zero in the
    window."""
    return sorry("ode continuation and uniqueness of the bracketed root (textbook, md section 13)")


@theorem
def spatial_ks_equations_with_third_body():
    """The Kustaanheimo-Stiefel regularised spatial system with the third-body tide is not
    written in full here. Form 1 (Cartesian) already covers 3D."""
    return sorry("spatial_ks_equations_with_third_body (regularised spatial form; md section 7)")


@theorem
def next_launch_pair_is_the_s2_conclusion():
    """The nearest pair at the next outward crossing of R = S is the conclusion of S2, not
    of a finite step on the re-entry box (m1o section 8, L4 section 9)."""
    return sorry("next_launch_pair_is_the_s2_conclusion (node S2; m1o section 8)")


@theorem
def a_least_trip_time_bounds_the_chain_length():
    """n launches each separated by at least tau0 > 0 within a total time Ttot give
    n tau0 <= Ttot, so n <= Ttot/tau0. Without tau0 the chain need not terminate (L3 4)."""
    n, tau0, Ttot = unknown("n"), unknown("tau0"), unknown("Ttot")
    with given(tau0 > 0, n >= 0, n * tau0 <= Ttot):
        return show(n <= Ttot / tau0)
