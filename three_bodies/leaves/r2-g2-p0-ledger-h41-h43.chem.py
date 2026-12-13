"""Scalar steps of the ledger r2-g2-p0-ledger-h41-h43, round 2 attack (see the markdown beside it).

Joins by reading, which no program here checks: the smallness conditions as the leaves write them
(h41-section-chart-uniform (B): 2 C_B p^4 <= d; h43-herman-normal-form: p^3 <= mu d / 8, mu = m_d/2;
h41-graph-transform-gap A2 to A6; h42-area-density-and-crossing J4); the form of the map in note 184
section 3 (lambda shift omega = p^-3 W(t, z), slow eigenvalue 1 - Delta p^2 (sqrt(Lambda) e(t) + o(1)),
Delta = 2 pi a0 p^3 from note 183); the constants of r2-g1-h21-data-exact-weights section 1 and 4.
Notation: d = s^2 with s > 0, so d^(1/2) is s and d^(5/2) is s^5. Real powers are not used.
Each theorem checks one real-number step. Nothing here is about dynamics. No float run is used.
"""

from chemlean import *


# ---------------------------------------------------------------------------------------------
# Entry (i): the closedness condition of H41 (B).


@theorem
def entry_i_the_closedness_condition_is_a_fourth_root_of_d():
    """If q^4 (2 C_B) = d and 0 < p <= q, then 2 C_B p^4 <= d. So p0(i) = (d / (2 C_B))^(1/4): exponent 1/4."""
    p, q, CB, d = (unknown(x) for x in ("p", "q", "CB", "d"))
    with given(p > 0, q > 0, CB > 0, d > 0, 2 * CB * q**4 == d, p <= q,
               example=[p == 1, q == 1, CB == 1, d == 2]):
        return show(2 * CB * p**4 <= d)


@theorem
def entry_i_rederived_from_the_binding_drift():
    """Independent route: the drift C_B p^6 of rho B must be at most half the margin d p^2. That is 2 C_B p^4 <= d."""
    p, CB, d = unknown("p"), unknown("CB"), unknown("d")
    with given(p > 0, CB > 0, d > 0, CB * p**6 <= d * p**2 / 2, example=[p == 1, CB == 1, d == 2]):
        return show(2 * CB * p**4 <= d)


# ---------------------------------------------------------------------------------------------
# Entry (ii): the strip window of h43 is vacuous; the twist error is at most a fourth root.


@theorem
def entry_ii_the_strip_window_bound_grows_as_d_shrinks():
    """mu = m_d/2 with m_d = c / s^5 (c > 0, d = s^2). Then mu d / 8 = c / (16 s^3): LARGER for small d.

    The task's d^(7/6) comes from reading m_d as c s^5, the wrong sign of the exponent.
    """
    c, s, d, mu = (unknown(x) for x in ("c", "s", "d", "mu"))
    with given(c > 0, s > 0):
        with given(d == s**2, mu == c / (2 * s**5), example=[c == 2, s == 1, d == 1, mu == 1]):
            return show(mu * d / 8 == c / (16 * s**3))


@theorem
def entry_ii_the_bound_is_met_once_p_s_is_below_a_constant():
    """If k^3 = c/16 and p s <= k, then p^3 <= c / (16 s^3). So p0(ii-a) = k d^(-1/2): exponent -1/2."""
    p, s, k, c = (unknown(x) for x in ("p", "s", "k", "c"))
    with given(p > 0, s > 0, k > 0, c > 0, k**3 * 16 == c, p * s <= k,
               example=[p == 1, s == 1, k == 1, c == 16]):
        return show(p**3 * s**3 <= c / 16) and show(p**3 <= c / (16 * s**3))


@theorem
def entry_ii_b_the_twist_sign_needs_at_most_a_fourth_root():
    """Twist sign: relative error C (p + p^4/d) times the ratio Q = M_d/m_d (a pure number) at most 1/4.

    It holds if 8 C Q p <= 1 and 8 C Q p^4 <= s^2 = d. So the exponent is 1/4 (reading p^4/d of the
    scaled-secular leaf) or 0 (reading note 185 (5)). In both readings it is at most 1/4.
    """
    C, Q, p, s = (unknown(x) for x in ("C", "Q", "p", "s"))
    with given(C > 0, Q > 0, p > 0, s > 0, 8 * C * Q * p <= 1, 8 * C * Q * p**4 <= s**2,
               example=[C == 1, Q == 1, p == exact("1/8"), s == 1]):
        return show(C * Q * p <= exact("1/8")) and show(C * Q * p**4 / s**2 <= exact("1/8")) and show(
            C * Q * (p + p**4 / s**2) <= exact("1/4"))


@theorem
def the_ratio_of_the_twist_derivative_on_the_band_is_a_pure_number():
    """|Omega0'| = a t^(-5/2) on [d, 6d]: max^2 = a^2/s^10 (t = d), min^2 = a^2/(6^5 s^10) (t = 6d).

    The squared ratio is 6^5 = 7776, free of d.
    """
    s, a = unknown("s"), unknown("a")
    with given(s > 0, a > 0, example=[s == 1, a == 1]):
        return show((a**2 / s**10) / (a**2 / (7776 * s**10)) == 7776)


# ---------------------------------------------------------------------------------------------
# Entry (v): the graph transform. In the chart T = t/p^12 it costs d^(5/8). In T = t/ell with
# ell = c p^12 d^(5/2) it costs nothing.


@theorem
def entry_v_in_the_p12_chart_the_constant_is_at_least_the_twist():
    """T = t/p^12: the shear p^12 * omega_t = p^9 W_t, with W_t >= mu. If A2 covers it (C p^9 >= p^9 W_t), C >= mu."""
    C, p, Wt, mu = (unknown(x) for x in ("C", "p", "Wt", "mu"))
    with given(p > 0, mu > 0, Wt >= mu, C * p**9 >= p**9 * Wt,
               example=[C == 1, p == 1, Wt == 1, mu == 1]):
        return show(p**12 * (Wt / p**3) == p**9 * Wt) and show(C >= mu)


@theorem
def entry_v_in_the_p12_chart_a6_gives_p_to_the_fourth_below_d_to_the_five_halves():
    """From C >= c/(2 s^5) and 3 C p^4 <= kappa/2: p^4 <= kappa s^5 / (3 c). Exponent (5/2)/4 = 5/8."""
    C, p, s, c, kappa = (unknown(x) for x in ("C", "p", "s", "c", "kappa"))
    with given(p > 0, s > 0, c > 0, kappa > 0):
        with given(C >= c / (2 * s**5), 3 * C * p**4 <= kappa / 2,
                   example=[C == 1, p == 1, s == 1, c == 2, kappa == 6]):
            return show(3 * (c / (2 * s**5)) * p**4 <= kappa / 2) and show(p**4 <= kappa * s**5 / (3 * c))


@theorem
def entry_v_the_ell_chart_shear_is_free_of_d():
    """T = t/ell, ell = c p^12 s^5. The lambda shift omega = W/p^3 has |W_t| <= A / s^5 on the band.

    Its T-derivative is ell * omega_t, at most c A p^9: no power of d.
    """
    c, A, p, s, Wt = (unknown(x) for x in ("c", "A", "p", "s", "Wt"))
    with given(c > 0, A > 0, p > 0, s > 0, Wt >= 0):
        with given(Wt <= A / s**5, example=[c == 1, A == 1, p == 1, s == 1, Wt == 1]):
            return show(c * p**12 * s**5 * (Wt / p**3) == c * p**9 * s**5 * Wt) and show(
                c * p**9 * s**5 * Wt <= c * A * p**9)


@theorem
def entry_v_the_ell_chart_second_order_is_below_the_first():
    """Order 2: ell^2 p^-3 d^(-7/2) = c^2 p^21 s^3. For p, s, c <= 1 it is at most c p^9. (Order k: p^(12k-3) d^(3(k-1)/2).)"""
    c, p, s = unknown("c"), unknown("p"), unknown("s")
    with given(c > 0, c <= 1, p > 0, p <= 1, s > 0, s <= 1, example=[c == 1, p == 1, s == 1]):
        return (show((c * p**12 * s**5) ** 2 / (p**3 * s**7) == c**2 * p**21 * s**3)
                and show(s**3 <= 1) and show(p**12 <= 1) and show(c <= 1)
                and show(c**2 * p**21 * s**3 <= c**2 * p**21) and show(c**2 * p**21 <= c * p**21)
                and show(c * p**21 <= c * p**9))


@theorem
def entry_v_the_ell_chart_margin_m2_is_free_of_d():
    """M2 of the d-dependent graph transform: 300 E <= kp/8 with E = C2 p^9 and kp = kappa p^5.

    It holds once 2400 C2 p^4 <= kappa: exponent 0.
    """
    C2, kappa, p = unknown("C2"), unknown("kappa"), unknown("p")
    with given(C2 > 0, kappa > 0, p > 0, 2400 * C2 * p**4 <= kappa,
               example=[C2 == 1, kappa == 2400, p == 1]):
        return show(300 * C2 * p**9 <= kappa * p**5 / 8)


@theorem
def entry_v_the_ell_chart_derivative_of_d_is_small():
    """D entries are 1 +- O(p^3) with t-derivatives at most B p^3 (smooth in e, e' bounded).

    In T: ell B p^3 = c B p^15 s^5 <= kappa p^5 / 8 once 8 c B <= kappa and p, s <= 1. Exponent 0.
    """
    c, B, kappa, p, s = (unknown(x) for x in ("c", "B", "kappa", "p", "s"))
    with given(c > 0, B > 0, kappa > 0, p > 0, p <= 1, s > 0, s <= 1, 8 * c * B <= kappa,
               example=[c == 1, B == 1, kappa == 8, p == 1, s == 1]):
        return show(c * B * p**15 * s**5 <= c * B * p**5) and show(c * B * p**5 <= kappa * p**5 / 8)


@theorem
def entry_v_the_ell_chart_y_row_is_free_of_d():
    """The y-derivative of the lambda shift: ell p^-3 |d_z W| |P|. With |d_z W| <= A/s^5 and |P| <= 1 it is <= c A p^9."""
    c, A, p, s, Wz = (unknown(x) for x in ("c", "A", "p", "s", "Wz"))
    with given(c > 0, A > 0, p > 0, s > 0, Wz >= 0):
        with given(Wz <= A / s**5, example=[c == 1, A == 1, p == 1, s == 1, Wz == 1]):
            return show(c * p**12 * s**5 * Wz / p**3 <= c * A * p**9)


@theorem
def entry_v_the_way_back_to_t_costs_a_fixed_power():
    """Five t-derivatives of h(lambda, t/ell) cost ell^-5 = c^-5 p^-60 s^-25: a fixed power, the same for every N."""
    c, p, s = unknown("c"), unknown("p"), unknown("s")
    with given(c > 0, p > 0, s > 0, example=[c == 1, p == 1, s == 1]):
        return show(1 / (c * p**12 * s**5) ** 5 == 1 / (c**5 * p**60 * s**25))


@theorem
def the_slow_eccentricity_stays_above_one_over_root_two():
    """1 - e^2 = 2 t/(rho K), t <= 6 d and 24 d <= rho K give e^2 >= 1/2. So kappa ~ sqrt(Lambda) e is d-free at leading order."""
    e2, t, d, rK = (unknown(x) for x in ("e2", "t", "d", "rK"))
    with given(d > 0, rK > 0, t > 0):
        with given(t <= 6 * d, 24 * d <= rK, e2 == 1 - 2 * t / rK,
                   example=[d == 1, rK == 24, t == 6, e2 == exact("1/2")]):
            return show(2 * t / rK <= exact("1/2")) and show(e2 >= exact("1/2"))


# ---------------------------------------------------------------------------------------------
# The Cartesian tube can be chosen free of d (correcting the constants of r2-g1-h21-data-exact-weights).


@theorem
def the_tube_bound_is_relative_to_the_point():
    """For |y| = Y >= r0 > 0 and 0 <= sigma <= r0/17: 2 Y sigma + sigma^2 <= Y^2/8. No upper bound R0 on Y enters."""
    Y, r0, sg = unknown("Y"), unknown("r0"), unknown("sg")
    with given(r0 > 0, Y >= r0, sg >= 0, 17 * sg <= r0, example=[r0 == 17, Y == 17, sg == 1]):
        return (show(17 * sg <= Y) and show(2 * Y * sg <= 2 * Y**2 / 17)
                and show(sg**2 <= Y**2 / 289) and show(2 * Y * sg + sg**2 <= Y**2 / 8))


@theorem
def the_cross_term_bound_is_relative_to_the_point():
    """With t* (16 Rq (r0 + sigma + Rq)) = r0^2 and 0 < t <= t*, Y >= r0:

    t Rq (2 (Y + sigma) + Rq) <= Y^2 / 8. So t* = r0^2 / (16 Rq (r0 + sigma + Rq)) works for every Y >= r0.
    """
    t, ts, Rq, r0, sg, Y = (unknown(x) for x in ("t", "ts", "Rq", "r0", "sg", "Y"))
    with given(Rq > 0, r0 > 0, sg >= 0, Y >= r0, t > 0, t <= ts,
               ts * 16 * Rq * (r0 + sg + Rq) == r0**2,
               example=[Rq == 1, r0 == 1, sg == 0, Y == 1, t == exact("1/32"), ts == exact("1/32")]):
        return (show(t * Rq * (2 * (Y + sg) + Rq) <= ts * Rq * 2 * (Y + sg + Rq))
                and show(r0**2 * (Y + sg + Rq) <= Y**2 * (r0 + sg + Rq))
                and show(ts * Rq * 2 * (Y + sg + Rq) <= Y**2 / 8))


@theorem
def the_old_tube_width_shrinks_like_d():
    """The old choice sigma0 = r0^2 / (24 R0) with R0 = a / s^2 (|Y'| up to ~1/d) is r0^2 s^2 / (24 a): one power of d."""
    r0, a, s = unknown("r0"), unknown("a"), unknown("s")
    with given(r0 > 0, a > 0, s > 0, example=[r0 == 1, a == 1, s == 1]):
        return show(r0**2 / (24 * (a / s**2)) == r0**2 * s**2 / (24 * a))


@theorem
def a_tube_of_width_d_costs_a_power_of_d_per_lie_step():
    """Model of the slope: n Cauchy steps on a tube of width w s^2 cost (w s^2 / n)^(-n) times n!-type factors.

    Two steps (n = 2): (w s^2 / 2)^(-2) = 4 / (w^2 s^4) = 4 w^-2 d^-2. So B_n grows like n: b1 = 1 per step.
    With a d-free width the same factor is 4 / w^2: b1 = 0.
    """
    w, s = unknown("w"), unknown("s")
    with given(w > 0, s > 0, example=[w == 1, s == 1]):
        return show(1 / (w * s**2 / 2) ** 2 == 4 / (w**2 * s**4))


# ---------------------------------------------------------------------------------------------
# The parametric entries: a fixed d-power gives an exponent that shrinks with N.


@theorem
def a_fixed_d_power_gives_an_exponent_that_shrinks_with_the_order():
    """If the remainder is c p^n / s^(2b) and p^n <= s^(2b) / (4 c), it is at most 1/4. Model b = 3, n = 24.

    Exponent b/n per power of d: 3/24 = 1/8 <= 1/4. As n grows with b fixed, b/n tends to 0.
    """
    p, s, c = unknown("p"), unknown("s"), unknown("c")
    with given(p > 0, s > 0, c > 0):
        with given(p**24 <= s**6 / (4 * c), example=[p == 1, s == 1, c == exact("1/4")]):
            return show(c * p**24 / s**6 <= exact("1/4")) and show(exact("3/24") <= exact("1/4"))


@theorem
def entry_iii_the_herman_closeness_thresholds_are_ordered():
    """Thresholds on phi: C^0 and C^1 at most 1/4 (h42 J6), C^0 at most 1/2 (h43 (a)), C^1..C^4 at most 7/8.

    The tightest is 1/4, so one bound ||phi||_{C^4} <= 1/4 covers the three leaves.
    """
    x = unknown("x")
    with given(x >= 0, x <= exact("1/4"), example=[x == 0]):
        return show(x <= exact("1/2")) and show(x <= exact("7/8"))


@theorem
def entry_iv_the_density_error_margin_is_p_squared_over_ten():
    """K p^4 <= p^2 / 10 for K <= 10 and 0 < p <= 1/10. Absolute: exponent 0."""
    K, p = unknown("K"), unknown("p")
    with given(K > 0, K <= 10, p > 0, p <= exact("1/10"), example=[K == 1, p == exact("1/10")]):
        return show(K * p**4 <= p**2 / 10)


@theorem
def entry_iv_the_two_missing_constraints_by_dimension_count():
    """Phase space 12; section 6 = (lambda, t, z in R^4). Constraints: L vector (3), E (1), section (1), slice (1).

    The leaf names |L|, slice, section, H' - E: four. The two missing are the other two components of L.
    """
    n = unknown("n")
    with given(n == 12 - 6):
        return show(n == 3 + 1 + 1 + 1) and show(n - 4 == 2) and show(3 - 1 == 2)


# ---------------------------------------------------------------------------------------------
# Named sorries.


@theorem
def cartesian_normal_form_constants_are_free_of_d():
    """S-cart. The induction of r2-g1-h21-induction-and-p-analyticity, run on the data of
    r2-g1-h21-data-exact-weights with the relative constants above (sigma0 = r0/17,
    t* = r0^2/(16 Rq (r0 + sigma0 + Rq)), M = 2.3 lambda/(r0 t*^2), r0 = 1/16 the pericentre bound),
    gives Phi_n and the remainder Z_n with |Z_n| <= C_n |p|^n on a tube of width sigma_n, C_n and sigma_n free of d.

    Not run here. The induction leaf is itself proved-conditional, and the inner tube of the circle action
    (D4) is taken from it. The hand argument is section 4 of the markdown.
    """
    return sorry("S-cart: Cartesian normal form of H21 with d-free constants (induction leaf with relative tube)")


@theorem
def passage_to_the_section_costs_a_fixed_power():
    """CL-fixed. From the Cartesian normal form to the return map in (lambda, t, z), in C^8:
    error <= C_N d^(-b_fix) p^(N - a_fix), with b_fix, a_fix independent of N, for p <= c d^(e_cmp).
    And e_cmp <= 1/4.

    Not shown. It needs the comparison over one return without an exp(d^(-B)) Gronwall factor
    (CL_triangular of the contract leaf) and the chart costs (Ch of the domain leaf).
    """
    return sorry("CL-fixed: chart and one-return comparison cost a fixed power of d, regime exponent e_cmp <= 1/4")


@theorem
def the_relative_twist_error_is_p_plus_p4_over_d():
    """TWIST-ERR. |W - 2 pi Omega0| and its first t-derivative are at most C (p + p^4/d) times the size of
    Omega0 and of Omega0' on the band, C free of d (C0_return_time of the contract leaf, with one derivative).

    Not shown. Note 185 (5) would give C p^4 (read only); the scaled-secular leaf gives p^4/d (float evidence).
    """
    return sorry("TWIST-ERR: relative twist error C (p + p^4/d) with one t-derivative, C free of d")


@theorem
def the_slow_rate_correction_is_small_for_p_below_a_fourth_root():
    """K-unif. The o(1) in the slow eigenvalue 1 - Delta p^2 (sqrt(Lambda) e(t) + o(1)) of note 184 is at most
    sqrt(Lambda)/4 for p <= c d^(e_kappa), with e_kappa <= 1/4.

    Not shown. h332 states its error constants with eps(d) and not uniformly.
    """
    return sorry("K-unif: the o(1) of the slow eigenvalue is below sqrt(Lambda)/4 for p <= c d^(e_kappa), e_kappa <= 1/4")


@theorem
def the_eigenbasis_and_the_y_row_are_free_of_d():
    """P-free. The eigenbasis P(t) of note 184 and its inverse have d-free C^6 bounds on the band (they are smooth
    in e up to e = 1, and e has d-free t-derivatives), and |d_z (p^3 omega)| <= A d^(-5/2).

    Read from note 184 section 3 ("uniformly as d decreases"). Not rederived.
    """
    return sorry("P-free: note 184 eigenbasis d-free in C^6, and |d_z(p^3 omega)| <= A d^(-5/2); read only")


# ---------------------------------------------------------------------------------------------


@theorem
def the_ledger_exponent_is_one_quarter_given_the_named_entries():
    """Entries: (i) 1/4, (ii-a) -1/2, (ii-b) at most 1/4, (iv-a) 0, (v) 0 in the ell chart, M3, M4, y-row 0,
    e_cmp <= 1/4, e_kappa <= 1/4, beta_N = b_fix/(N - a_fix) <= 1/4 for N >= a_fix + 4 b_fix. The maximum is 1/4.
    """
    e1, e2a, e2b, e5, ec, ek, bN = (unknown(x) for x in ("e1", "e2a", "e2b", "e5", "ec", "ek", "bN"))
    q = exact("1/4")
    with given(e1 == q, e2a == -exact("1/2"), e2b <= q, e5 == 0, ec <= q, ek <= q, bN <= q,
               example=[e1 == q, e2a == -exact("1/2"), e2b == q, e5 == 0, ec == 0, ek == 0, bN == 0]):
        return (show(e2a <= e1) and show(e2b <= e1) and show(e5 <= e1)
                and show(ec <= e1) and show(ek <= e1) and show(bN <= e1))


@theorem
def the_order_that_makes_beta_at_most_one_quarter():
    """beta_N = b/(N - a) <= 1/4 iff N >= a + 4 b (N > a, b >= 0)."""
    N, a, b = unknown("N"), unknown("a"), unknown("b")
    with given(b >= 0, N > a):
        with given(N >= a + 4 * b, example=[N == 1, a == 0, b == 0]):
            return show(4 * b <= N - a) and show(b / (N - a) <= exact("1/4"))


@theorem
def the_ledger_h41_h43_p0():
    """The shown scalar steps and the named sorries together give the ledger of the markdown."""
    return (
        entry_i_the_closedness_condition_is_a_fourth_root_of_d()
        and entry_i_rederived_from_the_binding_drift()
        and entry_ii_the_strip_window_bound_grows_as_d_shrinks()
        and entry_ii_the_bound_is_met_once_p_s_is_below_a_constant()
        and entry_ii_b_the_twist_sign_needs_at_most_a_fourth_root()
        and the_ratio_of_the_twist_derivative_on_the_band_is_a_pure_number()
        and entry_v_in_the_p12_chart_the_constant_is_at_least_the_twist()
        and entry_v_in_the_p12_chart_a6_gives_p_to_the_fourth_below_d_to_the_five_halves()
        and entry_v_the_ell_chart_shear_is_free_of_d()
        and entry_v_the_ell_chart_second_order_is_below_the_first()
        and entry_v_the_ell_chart_margin_m2_is_free_of_d()
        and entry_v_the_ell_chart_derivative_of_d_is_small()
        and entry_v_the_ell_chart_y_row_is_free_of_d()
        and entry_v_the_way_back_to_t_costs_a_fixed_power()
        and the_slow_eccentricity_stays_above_one_over_root_two()
        and the_tube_bound_is_relative_to_the_point()
        and the_cross_term_bound_is_relative_to_the_point()
        and the_old_tube_width_shrinks_like_d()
        and a_tube_of_width_d_costs_a_power_of_d_per_lie_step()
        and a_fixed_d_power_gives_an_exponent_that_shrinks_with_the_order()
        and entry_iii_the_herman_closeness_thresholds_are_ordered()
        and entry_iv_the_density_error_margin_is_p_squared_over_ten()
        and entry_iv_the_two_missing_constraints_by_dimension_count()
        and cartesian_normal_form_constants_are_free_of_d()
        and passage_to_the_section_costs_a_fixed_power()
        and the_relative_twist_error_is_p_plus_p4_over_d()
        and the_slow_rate_correction_is_small_for_p_below_a_fourth_root()
        and the_eigenbasis_and_the_y_row_are_free_of_d()
        and the_ledger_exponent_is_one_quarter_given_the_named_entries()
        and the_order_that_makes_beta_at_most_one_quarter()
    )
