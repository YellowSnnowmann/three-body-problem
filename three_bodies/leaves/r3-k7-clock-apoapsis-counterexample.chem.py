"""Counterexample to 'e <= C p^2 at every time of a short safe prefix' (r3-k7-clock-apoapsis-counterexample).

Joins by reading or by hand, which no program here checks (see the markdown beside it):
(G) PERTURBED KEPLER ORBIT by Gronwall, with a bootstrap, over [0, 4]: hand proof in the markdown.
(Y) THE OUTER BODY STAYS FAR on [0, 4]: hand proof in the markdown (a bootstrap on |Y| >= R/2).
(J) THE JACOBI FORM of the equations and the definitions p, E, B, Psi, L of note 95 section 1 (read).
(S) classical facts: pi > 3.14, e < 2.7183, sin x >= x - x^3/6, cos x >= 1 - x^2/2 for x >= 0.
Every number is exact. The float run is in the markdown and is evidence, not proof.
"""

from chemlean import *

# ---------------------------------------------------------------- the inner Kepler orbit: margin over [-2, 2]


@theorem
def the_kepler_orbit_is_still_outside_the_floor_two_time_units_from_apoapsis():
    """a = 1, e = 1/2, r = 1 - cos(E)/2, t = E - sin(E)/2 - pi (apoapsis at E = pi, t = 0).

    Let E1 = 3 pi/2 - x with x = 3/50, c = cos x, sn = sin x. Then M(E1) - pi = pi/2 - x + c/2
    exceeds 2 (so the time 2 is reached before E1, because M is increasing in E), and
    r(E1) = 1 + sn/2 > 1.0299. Since r decreases on (pi, 3 pi/2), r(2) > 1.0299.
    """
    pi, c, sn = unknown("pi"), unknown("c"), unknown("sn")
    x = exact("3/50")
    with given(
        pi > exact("314/100"),
        c >= 1 - x**2 / 2,
        sn >= x - x**3 / 6,
        example=[pi == exact("3.1415"), c == exact("0.9982"), sn == exact("0.06")],
    ):
        reached = show(pi / 2 - x + c / 2 > 2)
        margin = show(1 + sn / 2 > exact("10299/10000"))
        return reached and margin


# ---------------------------------------------------------------- Gronwall constants


@theorem
def e_to_the_eight_is_below_3000():
    """e < 2.7183 (classical), and 2.7183^8 < 3000, so e^8 < 3000."""
    return show(exact("27183/10000") ** 8 < 3000)


@theorem
def the_gronwall_bound_stays_inside_one_fiftieth():
    """y' <= 2y + tau, y(0) = 0 on [0, 4] give y <= tau (e^8 - 1)/2 <= tau e^8/2; tau <= 1/75000, e^8 < 3000: y < 1/50."""
    tau, e8 = unknown("tau"), unknown("e8")
    with given(tau >= 0, tau <= exact("1/75000"), e8 > 0, e8 < 3000, example=[tau == exact("1/100000"), e8 == 2981]):
        return show(tau * e8 / 2 <= exact("1/50"), using=[tau * (3000 - e8), (exact("1/75000") - tau) * 3000])


@theorem
def the_jacobian_bound_two_over_r_cubed_is_at_most_two_on_the_tube():
    """r_B >= 1.0299 and |delta| <= 1/50 give r >= 1.0099 > 1, so 2/r^3 < 2."""
    rB, d, r = unknown("rB"), unknown("d"), unknown("r")
    with given(rB >= exact("10299/10000"), d >= 0, d <= exact("1/50"), r >= rB - d, example=[rB == exact("1.03"), d == 0, r == exact("1.03")]):
        return show(r > 1)


@theorem
def the_perturbed_orbit_stays_between_one_and_two():
    """1.0299 - 1/50 > 1 and 3/2 + 1/50 < 2."""
    rB, rBmax, d, r = unknown("rB"), unknown("rBmax"), unknown("d"), unknown("r")
    with given(rB >= exact("10299/10000"), rBmax <= exact("3/2"), d >= 0, d <= exact("1/50"), r >= rB - d, r <= rBmax + d, example=[rB == exact("1.03"), rBmax == exact("3/2"), d == 0, r == exact("1.03")]):
        return show(r > 1) and show(r < 2)


# ---------------------------------------------------------------- the tide on the inner pair


@theorem
def the_tide_is_at_most_32_gamma_over_R_cubed():
    """|T| <= 2 gamma r/D^3 with r <= 2 and D >= R/2 (every point of the pair segment is at least R - 2 >= R/2 from body three)."""
    g, r, D, R, T = (unknown(n) for n in ("g", "r", "D", "R", "T"))
    with given(g > 0, r > 0, r <= 2, R >= 4, D >= R / 2, T >= 0, T * D**3 <= 2 * g * r, example=[g == 1, r == 2, R == 4, D == 2, T == exact("1/2")]):
        return show(T * R**3 <= 32 * g, using=[T * (D**3 - R**3 / 8), D**3 - R**3 / 8, (R - 4)])


@theorem
def a_large_enough_R_gives_the_tide_below_one_over_75000():
    """R^3 >= 2400000 gamma gives 32 gamma/R^3 <= 1/75000."""
    g, R, tau = unknown("g"), unknown("R"), unknown("tau")
    with given(g > 0, R > 0, R**3 >= 2400000 * g, tau * R**3 <= 32 * g, tau >= 0, example=[g == 1, R == 200, tau == 0]):
        return show(tau <= exact("1/75000"), using=[tau * (R**3 - 2400000 * g), (tau * R**3 - 32 * g)])


# ---------------------------------------------------------------- the outer body stays far (bootstrap)


@theorem
def the_bootstrap_on_the_outer_distance_closes():
    """With |Y| >= R/2 on [0,t*]: D0 >= R/4, |Y''| <= 16K/R^2, |Y(t)-Y0| <= 4w + 128K/R^2, w <= sqrt(K/R).

    For R >= 100 (1 + K): 4 sqrt(K/R) <= 0.4 and 128 K/R^2 <= 0.013, both below R/8, so |Y(t)| >= 3R/4 > R/2.
    Here s stands for sqrt(K/R) and satisfies s^2 R = K.
    """
    K, R, s, q, mv = unknown("K"), unknown("R"), unknown("s"), unknown("q"), unknown("mv")
    with given(
        K > 0,
        R >= 100 * (1 + K),
        s > 0,
        s**2 * R == K,
        q > 0,
        q * R**2 == K,
        mv <= 4 * s + 128 * q,
        example=[K == 2, R == 800, s == exact("1/20"), q == exact("1/320000"), mv == 0],
    ):
        s_small = show(s <= exact("1/10"), using=[s * R, K * R])
        q_small = show(q <= exact("1/100"), using=[q * R, R - 100])
        return s_small and q_small and show(mv < R / 4, using=[R - 100])


# ---------------------------------------------------------------- the outer orbit: algebra of the hypotheses


@theorem
def the_outer_start_value_kappa_gives_the_chosen_binding():
    """2 b kappa^2 - 2 lam kappa + lam = 0 and kappa > 0 give lam (2 kappa - 1)/(2 kappa^2) = b."""
    b, lam, k = unknown("b"), unknown("lam"), unknown("k")
    with given(k > 0, 2 * b * k**2 - 2 * lam * k + lam == 0, example=[b == 3, lam == 8, k == 2]):
        return show(lam * (2 * k - 1) == 2 * b * k**2)


@theorem
def the_quadratic_has_a_root_above_one_when_b_is_below_half_lambda():
    """0 < b < lam/2: the larger root k+ = (lam + sqrt(lam^2 - 2 b lam))/(2 b) is real and > 1.

    Shown as: f(k) = 2 b k^2 - 2 lam k + lam has f(1) = 2b - lam < 0 and f(k) > 0 for k large, so a root > 1 exists
    (intermediate value). The program checks the sign at 1 and at 2 lam/b.
    """
    b, lam = unknown("b"), unknown("lam")
    with given(b > 0, lam > 0, 2 * b < lam, example=[b == exact("3/4"), lam == 4]):
        at_one = show(2 * b * 1 - 2 * lam * 1 + lam < 0)
        k = 2 * lam / b
        at_big = show(2 * b * k**2 - 2 * lam * k + lam > 0)
        return at_one and at_big


@theorem
def the_binding_times_R_is_b_times_kappa():
    """-rho B = lam (2 kappa - 1)/(2 kappa R) = nb and lam (2 kappa - 1) = 2 b kappa^2 give nb R = b kappa."""
    R, k, lam, b, nb = (unknown(n) for n in ("R", "k", "lam", "b", "nb"))
    with given(R > 0, k > 0, lam * (2 * k - 1) == 2 * b * k**2, nb * R * 2 * k == lam * (2 * k - 1), example=[R == 1, k == 2, lam == 8, b == 3, nb == 6]):
        return show(nb * R == b * k, using=[k])


@theorem
def minus_rho_B_is_b_times_one_over_theta_squared_of_p_squared():
    """nb = -rho B, nb R 2 kappa = lam (2 kappa - 1) = 2 b kappa^2: nb R = b kappa. So nb/P2 = b kappa/(R P2) = b/theta^2."""
    P2, R, k, X, s, rho, K, b, nb = (unknown(n) for n in ("P2", "R", "k", "X", "s", "rho", "K", "b", "nb"))
    with given(
        P2 > 0, R > 0, k > 0, X > 0, s > 0, rho > 0, K > 0, b > 0,
        P2 * (s + X) ** 2 == rho**2 * K,
        R * rho**2 * K == k * X**2,
        nb * R == b * k,
        example=[P2 == 1, R == 1, k == 4, X == 1, s == 1, rho == 1, K == 4, b == 1, nb == 4],
    ):
        # nb (s+X)^2 X^2 ... : nb * X^2 = b k X^2 / R = b rho^2 K = b P2 (s+X)^2
        return show(nb * X**2 == b * P2 * (s + X) ** 2, using=[nb * R * rho**2 * K, b * k * rho**2 * K, R * rho**2 * K - k * X**2])


@theorem
def the_binding_exceeds_b0_and_the_energy_offset_is_within_eta():
    """b0 < b < eta, theta^2 >= 2b/(eta+b) gives b0 <= b <= b/theta^2 <= (eta+b)/2; add psi <= (eta-b)/2: total <= eta.

    Here th2 = theta^2 in (0, 1], u = -rho B/p^2 = b/th2 (so u >= b), psi = |Psi|/p^2.
    """
    b0, b, eta, th2, u, psi = (unknown(n) for n in ("b0", "b", "eta", "th2", "u", "psi"))
    with given(
        0 < b0, b0 < b, b < eta, th2 > 0, th2 <= 1, th2 * (eta + b) >= 2 * b, u * th2 == b, psi >= 0, 2 * psi <= eta - b,
        example=[b0 == 1, b == 2, eta == 4, th2 == 1, u == 2, psi == 1],
    ):
        enough = show(u >= b0) and show(u + psi <= eta, using=[u * (th2 * (eta + b) - 2 * b), (eta + b) * (u * th2 - b), u * th2 * (eta + b)])
        return enough


@theorem
def the_Psi_bound_is_second_order_in_one_over_R():
    """|1/|Y+z| - 1/R| <= |z|/(R (R - |z|)); with the weights summing as alpha beta + beta alpha = 2 nu and r <= 2: |Psi| <= 4 lam nu/(R (R-2)) <= 8 lam nu/R^2 for R >= 4."""
    R, lam, nu, Ps = unknown("R"), unknown("lam"), unknown("nu"), unknown("Ps")
    with given(R >= 4, lam > 0, nu > 0, Ps >= 0, Ps * R * (R - 2) <= 4 * lam * nu, example=[R == 4, lam == 1, nu == 1, Ps == 0]):
        return show(Ps * R**2 <= 8 * lam * nu, using=[Ps * R * (R - 2) * 1, Ps * R * (R - 4), Ps * R * R - 2 * Ps * R * (R - 2) * 0])


# ---------------------------------------------------------------- the window clause is consistent with this example


@theorem
def a_prefix_of_length_four_is_shorter_than_one_window_at_a_equal_one():
    """W = 7 a^(3/2) = 7 at a = 1; T = 4 < 7, so no time of [0,4] has a window on either side (r3-k7-clock-eccentricity-window)."""
    T, W = unknown("T"), unknown("W")
    with given(W == 7, T == 4):
        return show(T < W)


@theorem
def the_eccentricity_one_half_exceeds_fifty_p_squared_for_p_below_a_tenth():
    """e = 1/2 and 50 p^2 < 1/2 iff p^2 < 1/100: for 0 < p < 1/10, e > 50 p^2."""
    p = unknown("p")
    with given(p > 0, p < exact("1/10"), example=[p == exact("1/20")]):
        return show(exact("1/2") > 50 * p**2, using=[exact("1/10") - p, exact("1/10") + p])


@theorem
def the_floor_is_not_the_eccentricity_one_half_start_for_any_constant():
    """For any constant C_e > 0, e = 1/2 > C_e p^2 once p^2 < 1/(2 C_e)."""
    Ce, p = unknown("Ce"), unknown("p")
    with given(Ce > 0, p > 0, 2 * Ce * p**2 < 1, example=[Ce == 50, p == exact("1/20")]):
        return show(exact("1/2") > Ce * p**2)


# ---------------------------------------------------------------- the named hand steps


@theorem
def hand_the_perturbed_kepler_orbit_stays_within_one_fiftieth_on_zero_to_four():
    """Hand, markdown section 4: delta = q - q_B, y = |delta| + |delta'|, y' <= 2y + tau (bootstrap), y(0) = 0."""
    return sorry(
        "delta'' = F(q) - F(q_B) + T with |DF| <= 2/r^3 <= 2 on the tube r >= 1, so y' <= 2y + |T|; "
        "Gronwall gives y <= |T|max (e^8 - 1)/2; the bootstrap (|delta| <= 1/50, r in [1,2]) closes by continuity"
    )


@theorem
def hand_the_outer_body_stays_beyond_half_of_R_on_zero_to_four():
    """Hand, markdown section 5: |Y''| <= K/D0^2 with D0 = min(d13, d23); bootstrap |Y| >= R/2."""
    return sorry(
        "x3'' and c'' are sums of m_i (x3 - x_i)/d^3 over the pair; the inner forces cancel in c''; so |Y''| <= K/D0^2; "
        "double integration with w = sqrt(K/(kappa R)) and the closing inequality of the program"
    )


@theorem
def hand_the_jacobi_form_and_the_definitions_of_note_95():
    """Read: q'' = -q/r^3 + T, T = gamma [g(x3-x2) - g(x3-x1)], and E = eps + rho B - Psi (note 95 section 1)."""
    return sorry(
        "note 95 section 1 (read, not rederived): the definitions of p, E, B, Psi, L; the equation of q is "
        "derived in the markdown (section 4) from Newton's law"
    )
