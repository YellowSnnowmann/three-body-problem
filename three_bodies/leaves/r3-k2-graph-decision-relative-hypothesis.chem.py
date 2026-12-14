"""Scalar steps of leaf r3-k2-graph-decision-relative-hypothesis (decision for k2-graph), round 3, second pass.

Main point (the .md file, sections 3 to 5): for a return map that preserves an area form rho dlambda^dj
with rho nearly constant, and has zero flux, the relative bound M sup|e2| <~ 1 is not a hypothesis. It
follows from the absolute bound N <= 1/(60 kappa + 60) on the C^1 size of the error. The twist M drops out.

Joins by reading, not checked here (listed in the .md file): the chart of r2-g3-shear-chart-c1-small
(claims (a), (b)); the chain rule formulas for F, phi_r, phi_lambda; the mean value theorem; Stokes for the
signed area between a circle and its image; the mean over the circle of the distance to a point is 1/4.
Checked here: the arithmetic of every bound, the Jacobian identity, the model twist ratio, the examples.
Sorries: the joins about the real map (J-area, J-flux, J-twist), the open C^1 bound of the real error
on the whole range, and the open twist-free C^4 bound.
"""

from chemlean import *

# ---------------------------------------------------------------- the twist ratio kappa = M / m


def _coefficient(k):
    """|d^k/dj^k j^(-3/2)| = c_k j^(-3/2-k), c_k = (3/2)(5/2)...((2k+1)/2)."""
    c = 1
    for i in range(k):
        c = c * (3 + 2 * i) / 2
    return c


@theorem
def the_model_twist_ratio_is_below_five():
    """omega0 = A j^(-3/2) on I0 = [31/10, 39/10]. m = min|omega0'| = (3/2) A (39/10)^(-5/2) and
    |omega0^(k)| <= c_k A (31/10)^(-3/2-k). Squared ratio (c_k / (3/2))^2 (39/10)^5 / (31/10)^(3+2k) <= 25
    for k = 1..5, so kappa_model <= 5 (it is about 4.17, at k = 5). The scale A, hence p and d, cancels."""
    ok = True
    for k in range(1, 6):
        ratio_squared = (_coefficient(k) / (3 / 2)) ** 2 * (39 / 10) ** 5 / (31 / 10) ** (3 + 2 * k)
        ok = ok and ratio_squared <= 25
    return ok and ((_coefficient(5) / (3 / 2)) ** 2 * (39 / 10) ** 5 / (31 / 10) ** 13 >= 17)


@theorem
def a_small_relative_remainder_keeps_kappa_below_six():
    """omega0 = model + rest, every |rest^(k)| <= eta mm (k = 1..5), eta <= 1/10, M_model <= 5 mm.
    Then M <= 5 mm + eta mm and m >= (1 - eta) mm, so M <= 6 m."""
    big, small, mm, eta = (unknown(x) for x in ("M", "m", "m_model", "eta"))
    with given(mm > 0, eta >= 0, eta <= 1 / 10, big <= 5 * mm + eta * mm, small >= mm - eta * mm):
        return show(big <= 6 * small)


@theorem
def q_is_at_most_a_thousandth_above_kappa():
    """q = M / (m - N) with M <= kappa m, m >= 11, 0 <= N <= 1/100: q <= (1001/1000) kappa,
    because kappa m <= (1001/1000) kappa (m - N) exactly when 1001 N <= m."""
    q, kap, small, n, big = (unknown(x) for x in ("q", "kappa", "m", "N", "M"))
    with given(
        kap >= 1,
        small >= 11,
        n >= 0,
        n <= 1 / 100,
        big <= kap * small,
        q >= 0,
        q * (small - n) == big,
    ):
        return show(q * (small - n) <= 1001 / 1000 * kap * (small - n)) and show(small - n > 0)


@theorem
def q_times_m_minus_n_bound_gives_q_bound():
    """From q (m - N) <= c (m - N) and m - N > 0: q <= c."""
    q, c, g = unknown("q"), unknown("c"), unknown("m minus N")
    with given(g > 0, q * g <= c * g):
        return show(q <= c)


# ---------------------------------------------------------------- area preservation and flux


@theorem
def the_jacobian_identity():
    """DG = [[1 + a, w + b], [c, 1 + d]] with a = e1_l, b = e1_j, c = e2_l, d = e2_j, w = omega0'.
    det = (1 + a)(1 + d) - (w + b) c, so r_j c = (w + b) c = (1 - det) + a + d + a d."""
    a, b, c, d, w, det = (unknown(x) for x in ("a", "b", "c", "d", "w", "det"))
    with given(det == (1 + a) * (1 + d) - (w + b) * c):
        return show((w + b) * c == (1 - det) + a + d + a * d)


@theorem
def a_near_constant_density_gives_a_jacobian_near_one():
    """G*(rho dl^dj) = rho dl^dj gives det DG = rho / rho(G). With 1 <= rho <= 1 + delta (rho_min = 1):
    |det - 1| <= delta, on both sides."""
    rho, rho_g, det, delta = (unknown(x) for x in ("rho", "rhoG", "det", "delta"))
    with given(
        delta >= 0,
        rho >= 1,
        rho <= 1 + delta,
        rho_g >= 1,
        rho_g <= 1 + delta,
        det * rho_g == rho,
        example=[delta == 1 / 10, rho == 1, rho_g == 1, det == 1],
    ):
        return show(det - 1 <= delta) and show(1 - det <= delta)


@theorem
def the_lambda_derivative_of_e2_is_order_n_over_m():
    """r_j e2_l = (1 - det) + e1_l + e2_j + e1_l e2_j, |r_j| >= m - N. Each of |e1_l|, |e2_j| <= N.
    So t = |e2_l| has (m - N) t <= delta + 2 N + N^2 =: P. (Absolute values: R = |r_j|.)"""
    t, r, g, delta, n, nn = (unknown(x) for x in ("t", "R", "m minus N", "delta", "N", "NN"))
    with given(t >= 0, r >= g, g > 0, r * t <= delta + 2 * n + nn):
        return show(g * t <= delta + 2 * n + nn)


@theorem
def the_signed_area_bounds_the_mean_displacement():
    """f(l') = int_{j0}^{g(l')} rho dj; Fp, Fm = int of its positive, negative parts; Pp, Qm = same for g - j0.
    rho in [1, 1 + delta]: Pp <= Fp <= (1 + delta) Pp, Qm <= Fm <= (1 + delta) Qm. Flux Fl = Fp - Fm.
    Then |Pp - Qm| <= |Fl| + delta E, with Pp, Qm <= E = sup|g - j0|."""
    fp, fm, pp, qm, delta, fl, e = (
        unknown(x) for x in ("Fp", "Fm", "Pp", "Qm", "delta", "Fl", "E")
    )
    with given(
        delta >= 0,
        pp >= 0,
        qm >= 0,
        pp <= e,
        qm <= e,
        pp <= fp,
        fp <= pp + delta * pp,
        qm <= fm,
        fm <= qm + delta * qm,
        fl == fp - fm,
    ):
        return show(pp - qm <= fl + delta * e) and show(qm - pp <= -fl + delta * e)


@theorem
def the_mean_distance_to_a_point_of_the_circle_is_a_quarter():
    """int_0^1 min(x, 1 - x) dx = 2 * (area of a triangle with legs 1/2) = 2 * (1/2)(1/2)(1/2) = 1/4.
    So |f(x) - mean f| <= int |f(x) - f(y)| dy <= L/4 for a 1-periodic f with |f'| <= L."""
    return show(2 * (1 / 2) * (1 / 2) * (1 / 2) == 1 / 4)


@theorem
def the_sup_of_e2_is_flux_plus_derivative():
    """mean e2 = int (g - j0) dl' - int e2 e1_l, so |mean| <= |Fl| + delta E + N E; and E <= |mean| + L/4.
    With delta + N <= 1/2: E <= 2 |Fl| + L/2."""
    e, fl, delta, n, ll = (unknown(x) for x in ("E", "Fl", "delta", "N", "L"))
    with given(
        e >= 0, delta >= 0, n >= 0, delta + n <= 1 / 2, e <= fl + delta * e + n * e + ll / 4
    ):
        return show(e <= 2 * fl + ll / 2)


# ---------------------------------------------------------------- the C^1 bound, with no M in it


@theorem
def the_products_are_small():
    """q <= (1001/1000) kappa, kappa >= 1, N (60 kappa + 60) <= 1, 25 kappa delta <= 1:
    q N <= 1001/60000, q delta <= 1001/25000, N <= 1/120, delta <= 1/25."""
    q, kap, n, delta = (unknown(x) for x in ("q", "kappa", "N", "delta"))
    with given(
        kap >= 1,
        q >= 0,
        n >= 0,
        delta >= 0,
        q <= 1001 / 1000 * kap,
        n * (60 * kap + 60) <= 1,
        25 * kap * delta <= 1,
    ):
        return (
            show(q * n <= 1001 / 60000)
            and show(q * delta <= 1001 / 25000)
            and show(n <= 1 / 120)
            and show(delta <= 1 / 25)
        )


@theorem
def the_c1_total_is_below_a_quarter():
    """X = q N, Y = q delta, phi_f = M |Fl| / rho_min (0 for exact maps). Pointwise, by hand (section 4):
      M E <= 2 phi_f + (Y + 2.01 X)/2           (E <= 2|Fl| + P/(2(m - N)), P <= delta + 2.01 N),
      |phi|   <= M E + 2 N,
      |phi_r| <= M E/10.99 + X + N + 2.01 N/10.99,
      |phi_l| <= Y + 2.01 X + 2.01 N + N (delta + 2.01 N)/10.99 + N |phi_r|.
    With X <= 1001/60000, Y <= 1001/25000, N <= 1/120, delta <= 1/25, phi_f <= 1/40: the sum is <= 1/4."""
    x, y, n, delta, pf, me, c0, pr, pl = (
        unknown(z) for z in ("X", "Y", "N", "delta", "phi_f", "ME", "c0", "pr", "pl")
    )
    with given(
        x >= 0,
        y >= 0,
        n >= 0,
        delta >= 0,
        pf >= 0,
        x <= 1001 / 60000,
        y <= 1001 / 25000,
        n <= 1 / 120,
        delta <= 1 / 25,
        pf <= 1 / 40,
        me <= 2 * pf + (y + 201 / 100 * x) / 2,
        c0 <= me + 2 * n,
        pr >= 0,
        pr <= me * 100 / 1099 + x + n + 201 / 100 * n * 100 / 1099,
        pl
        <= y
        + 201 / 100 * x
        + 201 / 100 * n
        + (1 / 120) * (1 / 25 + 201 / 100 / 120) * 100 / 1099
        + pr / 120,
    ):
        return show(c0 + pr + pl <= 1 / 4)


@theorem
def the_relative_drift_is_automatic_for_exact_maps():
    """Flux 0: M sup|e2| <= (Y + 2.01 X)/2 <= 0.037 < 1/12. The relative hypothesis of the task holds,
    as a consequence of the absolute bounds, with no exponential smallness."""
    x, y, me = unknown("X"), unknown("Y"), unknown("ME")
    with given(x >= 0, y >= 0, x <= 1001 / 60000, y <= 1001 / 25000, me <= (y + 201 / 100 * x) / 2):
        return show(me <= 37 / 1000) and show(me < 1 / 12)


@theorem
def the_flux_is_necessary_up_to_a_factor():
    """If (c) holds on a whole circle: m E - 2 N <= |phi| <= 1/4, so m E <= 1/4 + 2 N. And
    |Fl| <= (1 + delta)(1 + N) E. So m |Fl| <= (1 + delta)(1 + N)(1/4 + 2N) <= 0.28, and M |Fl| <= 0.28 kappa.
    (mE stands for m E, mF for m |Fl|; the products with constants are the hand step.)"""
    me, mf, n, delta = unknown("mE"), unknown("mF"), unknown("N"), unknown("delta")
    with given(
        n >= 0,
        delta >= 0,
        n <= 1 / 120,
        delta <= 1 / 25,
        me >= 0,
        me <= 1 / 4 + 2 * n,
        mf <= (1 + delta) * (1 + n) * me,
    ):
        return show(mf <= 28 / 100)


# ---------------------------------------------------------------- the examples that fix the hypotheses


@theorem
def constant_drift_is_area_preserving_with_flux_s():
    """(l, j) -> (l + omega0(j), j + s): Jacobian [[1, w], [0, 1]], det 1. Flux through j = j0 for rho = 1:
    int_0^1 s dl' = s. It is not exact unless s = 0."""
    w, s = unknown("w"), unknown("s")
    return show(1 * 1 - w * 0 == 1) and show(s * 1 == s)


@theorem
def constant_drift_breaks_claim_c_when_m_s_exceeds_a_quarter():
    """phi = omega0(j + s) - omega0(j), |phi| >= m s (mean value theorem). m s > 1/4 gives |phi| > 1/4."""
    phi, ms = unknown("phi"), unknown("ms")
    with given(phi >= ms, ms > 1 / 4):
        return show(phi > 1 / 4)


@theorem
def without_area_preservation_sup_e2_does_not_bound_the_derivative():
    """omega0 = 1000 j, e1 = 0, e2 = s sin(2 pi k l), s = 1/100000, k = 158: M s = 1/100 <= 1/12, but
    |d_l phi| = M 2 pi k s |cos| reaches 1000 * 2 pi k s >= 9.9 (pi >= 3.14). det DG = 1 - 1000 * 2 pi k s cos,
    so the map is not area preserving: the example only shows that (P) cannot be dropped."""
    ms, slope = unknown("Ms"), unknown("slope")
    with given(ms == 1000 * (1 / 100000), slope >= 2 * (314 / 100) * 158 / 100000):
        return show(ms <= 1 / 12) and show(1000 * slope >= 99 / 10) and show(1000 * slope > 1 / 4)


@theorem
def the_twelve_is_not_necessary():
    """omega0 = 100 j, e2 = 1/600 constant, e1 = 0: phi = 1/6 <= 1/4 and D phi = 0, so (c) holds,
    yet sup|e2| = 1/600 > 1/(12 M) = 1/1200."""
    return (
        show(100 * (1 / 600) == 1 / 6) and show(1 / 6 <= 1 / 4) and show(1 / 600 > 1 / (12 * 100))
    )


@theorem
def the_d_floor_excludes_the_exponential_range():
    """L = log(1/p) <= u = 1/p. If s u <= a y (y = p^-3, i.e. s p^2 <= a) then s L <= a y, so
    exp(-a y) <= p^s: the range d >= p^s misses d = exp(-a/p^3)."""
    s, ll, u, ay, sl, su = (unknown(x) for x in ("s", "L", "u", "ay", "sL", "su"))
    with given(s >= 0, ll <= u, sl <= su, su <= ay):
        return show(sl <= ay)


# ---------------------------------------------------------------- what is not shown


@theorem
def the_real_map_preserves_a_near_constant_density():
    return sorry(
        "J-area: the return map in (lambda, j) preserves rho dlambda^dj with (max rho - min rho)/min rho <= "
        "1/(25 kappa) on the band, uniformly in d down to exp(-a/p^3). The density leaf gives "
        "rho = 2 pi p^2 d (1 + eta), |eta| <= C p^J' (read in part); C uniform in d is open (README gap 2)."
    )


@theorem
def the_real_map_has_zero_flux_on_the_band():
    return sorry(
        "J-flux: the signed area between each circle j = j0 of the band and its image is 0. From "
        "r2-g3-exact-return-on-graph-loops (proved-conditional; read in part), for loops in |r| <= 3/2 only."
    )


@theorem
def the_twist_remainder_is_small_in_c5():
    return sorry(
        "J-twist: omega0 = A (d j)^(-3/2) + rest with |rest^(k)| <= m_model / 10 for k = 1..5, uniformly in "
        "d. Formula (5) of note 185 gives the C^0 size of the O(p^4) remainder only. Gives kappa <= 6."
    )


@theorem
def the_real_error_is_small_in_c1_on_the_whole_range():
    return sorry(
        "Open: ||e||_C1 <= 1/(60 kappa + 60) (absolute, no factor M) for the real return map on all of "
        "exp(-a/p^3) <= d <= d0. With kappa <= 6 this is N <= 1/420."
    )


@theorem
def the_c4_norm_of_phi_is_free_of_the_twist():
    return sorry(
        "Open: under (P) with rho in C^4, zero flux and kappa bounded, ||phi||_C4 <= C4(kappa) "
        "(||e||_C5 + ||rho/rho_min - 1||_C4) when ||e||_C5 is small. Sketch in section 6; the crude r2 "
        "bound C4 M^32 ||e||_C4 stays the only proved route to claim (d)."
    )


# Prints:
#
#     kappa_model <= 5; exact maps: M sup|e2| <= 0.037 once N <= 1/(60 kappa + 60), delta <= 1/(25 kappa)
#
@main
def report():
    print(
        "kappa_model <= 5; exact maps: M sup|e2| <= 0.037 once N <= 1/(60 kappa + 60), delta <= 1/(25 kappa)"
    )
