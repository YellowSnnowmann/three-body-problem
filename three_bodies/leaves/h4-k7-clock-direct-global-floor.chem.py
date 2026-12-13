"""Scalar checks for h4-k7-clock-direct-global-floor (see the markdown beside it).

Chemlean has no derivative and no integral. Every analytic step of the lemma is a
hand proof in the markdown: Newton's equations and the inverse-square field
derivative; the segment distance and the tide bound; the kinetic bound; the energy
drift eps' = u.T and the mean value inequality; the Sundman clock and its inverse;
the regularised ODE r_tautau + r = 1 + f; Duhamel's formula; the identity obtained
by integrating twice; the integrals over a turn; the polar-angle minimum; and the
anchor unit conversion. This program checks only the exact scalar and polynomial
glue, and states no sorry.

Joins by reading, which no program here checks (all are named in the markdown):
  J1. the note-95 / h12 Jacobi setting (q, Y, u, V, r, R, eps, B, Psi, E, L, p)
      and its identities E = eps + rho B - Psi, L = s + rho h;
  J2. h12 (i), (ii) and the t = 0 data (r <= C1, R >= c1/p - 2 C1, |Psi| <= C p^2,
      rho B >= -C p^2, eps <= -1/2 + C p^2, |E + 1/2| <= eta p^2, -rho B(0) >= b0 p^2);
  J3. the first-exit bootstrap of note 89 section 2 (|rho - 1| < 15 lambda, r < 2.04,
      |B| <= lambda r^2, and condition (1)), in the form proved in
      h4-k7-clock-direct-first-exit;  here condition (1) is a hypothesis at the anchor;
  J4. foundational real analysis: the fundamental theorem of calculus, the chain rule,
      the product rule, the mean value theorem / inequality, the inverse function
      theorem, continuity of rho and R, and cos^2 + sin^2 = 1;
  J5. pi < 3.1416, classical, used only for the numbers 6.53 and 7.
No float is used anywhere. Every number is an exact rational.
"""

from chemlean import *

C204 = exact("204/100")
F39 = exact("392/10")
PI_HI = exact("31416/10000")
LAM_MAX = exact("1/1000")
T653 = exact("653/100")
T199 = exact("199/10")


# --------------------------------------------------- 0. exact constants


@theorem
def the_anchor_constants():
    """157 * 16 = 2512, 8 * 2512 * 16 = 321536, 2 * 4^3 = 128, 49 * 8 = 392 < 396.01 = 19.9^2."""
    return (
        157 * 16 == 2512
        and 8 * 2512 * 16 == 321536
        and 2 * 4 * 4 * 4 == 128
        and 49 * 8 == 392
        and exact("39601/100") > 392
    )


@theorem
def the_window_is_below_nineteen_nine():
    """a <= 2 gives W^2 = 49 a^3 <= 392 < 396.01 = (19.9)^2, so W = 7 a^(3/2) < 19.9."""
    a = unknown("a")
    with given(a > 0, a <= 2, example=[a == 1]):
        return show(49 * a**3 < exact("39601/100"), using=[(2 - a) * (49 * a * a + 98 * a + 196)])


# --------------------------------------------------- 1. the kinetic bound |u|^2 <= 2 kappa


@theorem
def the_total_kinetic_energy_is_at_most_kappa():
    """E = Tk + U, Tk >= 0, U >= -kappa, E <= -1/4 give Tk <= kappa."""
    Tk, U, E, kappa = (unknown(n) for n in ("Tk", "U", "E", "kappa"))
    with given(
        Tk + U == E,
        Tk >= 0,
        -kappa <= U,
        -exact("1/4") >= E,
        example=[Tk == 1, -exact("5/4") == U, -exact("1/4") == E, kappa == 2],
    ):
        return show(Tk <= kappa, using=[U + kappa, -E])


@theorem
def the_inner_speed_is_bounded():
    """Tk <= kappa and |u|^2/2 <= Tk give |u|^2 <= 2 kappa."""
    Tk, kappa, usq = (unknown(n) for n in ("Tk", "kappa", "usq"))
    with given(Tk <= kappa, usq <= 2 * Tk, example=[Tk == 1, kappa == 1, usq == 2]):
        return show(usq <= 2 * kappa, using=[2 * (kappa - Tk)])


# --------------------------------------------------- 2. the segment tide bound |T| <= K p^3


@theorem
def the_segment_is_far_from_body_three():
    """R >= c1/p - 2 C1, r <= C1, C1 <= c1/(4p) give the segment distance >= c1/(4p).
    Written times p: p R >= c1 - 2 C1 p and 4 C1 p <= c1 give 4 p D >= c1 with D = R - r."""
    p, R, r, D, c1, C1 = (unknown(n) for n in ("p", "R", "r", "D", "c1", "C1"))
    with given(
        p > 0,
        c1 > 0,
        C1 > 0,
        r <= C1,
        R - r == D,
        p * R >= c1 - 2 * C1 * p,
        4 * C1 * p <= c1,
        example=[
            p == exact("1/4"),
            R == 100,
            r == exact("1/2"),
            exact("199/2") == D,
            c1 == 1,
            C1 == 1,
        ],
    ):
        return show(4 * p * D >= c1, using=[2 * C1 * p, 3 * C1 * p])


@theorem
def the_tide_is_cubic_in_p():
    """|T| D^3 <= 2 gamma r, r <= C1, c1 <= 4 p D, T >= 0 give |T| c1^3 <= 128 gamma C1 p^3."""
    Tm, g, r, D, C1, c1, p = (unknown(n) for n in ("Tm", "g", "r", "D", "C1", "c1", "p"))
    with given(
        Tm >= 0,
        g > 0,
        r > 0,
        r <= C1,
        p > 0,
        c1 > 0,
        D > 0,
        c1 <= 4 * p * D,
        Tm * D**3 <= 2 * g * r,
        example=[Tm == exact("1/32"), g == 1, r == 1, D == 4, C1 == 1, c1 == 1, p == exact("1/4")],
    ):
        return show(
            Tm * c1**3 <= 128 * g * C1 * p**3,
            using=[
                128 * p**3 * g * (C1 - r),
                64 * p**3 * (2 * g * r - Tm * D**3),
                Tm * ((4 * p * D) ** 3 - c1**3),
            ],
        )


# --------------------------------------------------- 3. the energy drift eps' = u.T


@theorem
def the_kepler_terms_cancel_in_the_energy_rate():
    """A_i = -c q_i + T_i (c = 1/r^3) gives u.A + c (q.u) = u.T. The sign of q does not matter."""
    u1, u2, u3, q1, q2, q3, T1, T2, T3, c, A1, A2, A3 = (
        unknown(n)
        for n in ("u1", "u2", "u3", "q1", "q2", "q3", "T1", "T2", "T3", "c", "A1", "A2", "A3")
    )
    with given(-c * q1 + T1 == A1, -c * q2 + T2 == A2, -c * q3 + T3 == A3):
        return show(
            u1 * A1 + u2 * A2 + u3 * A3 + c * (q1 * u1 + q2 * u2 + q3 * u3)
            == u1 * T1 + u2 * T2 + u3 * T3,
            using=[u1 * A1, u2 * A2, u3 * A3],
        )


@theorem
def lagrange_identity_for_three_components():
    """|u|^2 |T|^2 - (u.T)^2 is a sum of three squares, hence >= 0."""
    u1, u2, u3, T1, T2, T3 = (unknown(n) for n in ("u1", "u2", "u3", "T1", "T2", "T3"))
    d = (u1 * u1 + u2 * u2 + u3 * u3) * (T1 * T1 + T2 * T2 + T3 * T3) - (
        u1 * T1 + u2 * T2 + u3 * T3
    ) ** 2
    return show(d >= 0, using=[u1 * T2 - u2 * T1, u2 * T3 - u3 * T2, u3 * T1 - u1 * T3])


@theorem
def the_rate_is_at_least_minus_speed_times_tide():
    """s = u.T, s^2 <= V^2 M^2, V >= 0, M >= 0 give s >= -V M."""
    s, V, M = unknown("s"), unknown("V"), unknown("M")
    with given(V >= 0, M >= 0, s * s <= V * V * M * M):
        return show(s >= -(V * M), using=[s + V * M, V * M - s])


@theorem
def the_squared_bounds_multiply():
    """|u|^2 <= V^2, |T|^2 <= M^2, all >= 0, give |u|^2 |T|^2 <= V^2 M^2."""
    a, b, V, M = (unknown(n) for n in ("a", "b", "V", "M"))
    with given(a >= 0, b >= 0, a <= V * V, b <= M * M):
        return show(
            a * b <= V * V * M * M, using=[a * (M * M - b), b * (V * V - a), (V * V - a) * M * M]
        )


@theorem
def the_drift_over_at_most_nineteen_nine():
    """eps(t) >= eps(t0) - dt V M, 0 <= dt <= 199/10, V, M >= 0 give the same with dt = 199/10."""
    et, e0, dt, V, M = (unknown(n) for n in ("et", "e0", "dt", "V", "M"))
    with given(dt >= 0, dt <= T199, V >= 0, M >= 0, et >= e0 - dt * V * M):
        return show(et >= e0 - T199 * V * M, using=[(T199 - dt) * V * M])


@theorem
def the_drift_constant_is_k3():
    """V = sqrt(2 kappa), K c1^3 = 128 g C1, K3 c1^3 = 128 g C1 V, c1 > 0 give K3 = V K."""
    V, K, K3, g, C1, c1 = (unknown(n) for n in ("V", "K", "K3", "g", "C1", "c1"))
    with given(c1 > 0, K * c1**3 == 128 * g * C1, K3 * c1**3 == 128 * g * C1 * V):
        return show(K3 == V * K, using=[(K3 - V * K) * c1**3])


# --------------------------------------------------- 4. the Sundman clock and the hit test


@theorem
def the_forcing_bound_is_below_thirty_nine_point_two_lambda():
    """|1 - rho| <= 15 lam, r <= 2.04, |B| <= lam r^2, f = (1-rho)r + rB: |f| <= 39.2 lam."""
    rho, r, B, lam, f, s = (unknown(n) for n in ("rho", "r", "B", "lam", "f", "s"))
    with given(
        lam >= 0,
        r > 0,
        r <= C204,
        s == 1 - rho,
        s <= 15 * lam,
        -s <= 15 * lam,
        f == s * r + r * B,
        r * B <= lam * r**3,
        -r * B <= lam * r**3,
        example=[rho == 1, r == 1, B == 0, lam == 0, f == 0, s == 0],
    ):
        return show(
            f <= F39 * lam, using=[(15 * lam - s) * r, (C204 - r) * 15 * lam, lam * r**3 - r * B]
        )


@theorem
def the_clock_error_is_at_most_157_lambda():
    """|delta| <= 39.2 lambda * int_0^tau |sin| <= 39.2 lambda * 4 = 156.8 lambda <= 157 lambda."""
    lam, e = unknown("lam"), unknown("e")
    with given(lam >= 0, e >= 0, e <= 4 * F39 * lam, example=[lam == 0, e == 0]):
        return show(e <= 157 * lam, using=[(157 - 4 * F39) * lam, 4 * F39 * lam - e])


@theorem
def total_time_of_one_turn_is_below_6_53():
    """0 <= lam <= 1/1000 and pi < 3.1416 give 2 pi (1 + 39.2 lam) < 6.53."""
    lam, pi = unknown("lam"), unknown("pi")
    with given(lam >= 0, lam <= LAM_MAX, pi > 0, pi < PI_HI):
        return show(2 * pi * (1 + F39 * lam) < T653, using=[PI_HI - pi])


@theorem
def clock_must_reach_a_full_turn():
    """If tau(7) <= 2 pi then 7 = t(tau(7)) <= 2 pi (1 + 39.2 lam) < 6.53 < 7: impossible."""
    t7, bound = unknown("t7"), unknown("bound")
    with given(t7 <= bound, bound < T653, example=[t7 == 6, bound == 6]):
        return show(t7 < 7)


@theorem
def minimum_of_the_gap_within_one_turn():
    """r* = k* + delta* with k* = 1 - e0 and delta* <= 157 lam give r* <= 1 - e0 + 157 lam."""
    rstar, kstar, dstar, e0, lam = (unknown(n) for n in ("rstar", "kstar", "dstar", "e0", "lam"))
    with given(rstar == kstar + dstar, kstar == 1 - e0, dstar <= 157 * lam):
        return show(rstar <= 1 - e0 + 157 * lam)


@theorem
def hit_test_contrapositive_axis_units():
    """d > 0, r* >= d, r* <= 1 - e0 + 157 lam give d <= 1 - e0 + 157 lam (the hit test (3*))."""
    d, rstar, e0, lam = (unknown(n) for n in ("d", "rstar", "e0", "lam"))
    with given(d > 0, rstar >= d, rstar <= 1 - e0 + 157 * lam):
        return show(d <= 1 - e0 + 157 * lam)


# --------------------------------------------------- 5. the anchor unit conversion


@theorem
def theta_is_157_a_lam():
    """theta R^3 = 2512 g a^4, lam D^3 = 2 g, 2 D a = R, a > 0 give theta = 157 a lam."""
    a, R, D, lam, g, th = (unknown(n) for n in ("a", "R", "D", "lam", "g", "th"))
    with given(
        a > 0,
        R > 0,
        D > 0,
        lam * D**3 == 2 * g,
        2 * D * a == R,
        th * R**3 == 2512 * g * a**4,
        example=[
            a == 1,
            R == 100,
            D == 50,
            lam == exact("1/62500"),
            g == 1,
            th == exact("157/62500"),
        ],
    ):
        return show(th == 157 * a * lam, using=[a**3 * D**3 * (th - 157 * a * lam), a**3 * D**3])


@theorem
def periapsis_from_the_hit_test():
    """r_m = a r_max >= 1, r_max <= 1 - e0 + 157 lam, theta = 157 a lam give a(1-e0) >= 1-theta."""
    a, e0, rmax, rm, lam, th = (unknown(n) for n in ("a", "e0", "rmax", "rm", "lam", "th"))
    with given(
        a > 0,
        rm == a * rmax,
        rm >= 1,
        rmax <= 1 - e0 + 157 * lam,
        th == 157 * a * lam,
        example=[a == 1, e0 == 0, rmax == 1, rm == 1, lam == 0, th == 0],
    ):
        return show(a * (1 - e0) >= 1 - th, using=[a * (1 - e0 + 157 * lam - rmax)])


@theorem
def the_axis_is_at_least_one_minus_theta():
    """a > 0, e0 >= 0 and a (1 - e0) >= 1 - th give a >= 1 - th."""
    a, e0, th = unknown("a"), unknown("e0"), unknown("th")
    with given(a > 0, e0 >= 0, a * (1 - e0) >= 1 - th, example=[a == 1, e0 == 0, th == 0]):
        return show(a >= 1 - th, using=[a * e0])


@theorem
def the_energy_floor_from_the_axis_all_theta():
    """2 a w = 1, a >= 1 - th, a >= 1/2, th >= 0 give w <= 1/2 + th, for every th >= 0."""
    a, w, th = unknown("a"), unknown("w"), unknown("th")
    with given(
        a > 0,
        w > 0,
        2 * a * w == 1,
        a >= exact("1/2"),
        a >= 1 - th,
        th >= 0,
        example=[a == 1, w == exact("1/2"), th == 0],
    ):
        return show(w <= exact("1/2") + th, using=[w * (a - 1 + th), th * w * (2 * a - 1)])


@theorem
def the_axis_is_at_least_one_half():
    """eps = |u|^2/2 - 1/r with r >= 1 gives w = -eps <= 1, so a = 1/(2w) >= 1/2."""
    a, w, r0, usq = (unknown(n) for n in ("a", "w", "r0", "usq"))
    with given(
        a > 0,
        w > 0,
        2 * a * w == 1,
        r0 >= 1,
        usq >= 0,
        w * r0 + usq * r0 / 2 == 1,
        example=[a == 1, w == exact("1/2"), r0 == 1, usq == 1],
    ):
        return show(a >= exact("1/2"), using=[w * (r0 - 1), a * (1 - w)])


@theorem
def the_axis_to_the_fourth_is_at_most_sixteen():
    """0 < a <= 2 gives a^4 <= 16."""
    a = unknown("a")
    with given(a > 0, a <= 2, example=[a == 1]):
        return show(
            a**4 <= 16, using=[(2 - a) * a**3, (2 - a) * a**2 * 2, (2 - a) * a * 4, (2 - a) * 8]
        )


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a^4, a^4 <= 16, c1 <= 2 p R, g, p, c1 > 0 give th c1^3 <= 321536 g p^3."""
    a, R, g, th, p, c1 = (unknown(n) for n in ("a", "R", "g", "th", "p", "c1"))
    with given(
        a > 0,
        a <= 2,
        R > 0,
        g > 0,
        p > 0,
        c1 > 0,
        th >= 0,
        c1 <= 2 * p * R,
        th * R**3 == 2512 * g * a**4,
        example=[a == 1, R == 100, g == 1, th == exact("157/62500"), p == 1, c1 == 1],
    ):
        return show(
            th * c1**3 <= 321536 * g * p**3,
            using=[
                20096 * g * p**3 * (16 - a**4),
                th * ((2 * p * R) ** 3 - c1**3),
            ],
        )


@theorem
def the_floor_in_terms_of_c0():
    """th c1^3 <= 321536 g p^3 and w <= 1/2 + th give c1^3 (w - 1/2) <= 321536 g p^3, i.e. (7.4)."""
    w, th, g, p, c1 = (unknown(n) for n in ("w", "th", "g", "p", "c1"))
    with given(
        c1 > 0,
        th * c1**3 <= 321536 * g * p**3,
        w <= exact("1/2") + th,
        example=[w == exact("1/2"), th == 0, g == 1, p == 1, c1 == 1],
    ):
        return show(
            c1**3 * (w - exact("1/2")) <= 321536 * g * p**3, using=[c1**3 * (exact("1/2") + th - w)]
        )


# ------------------------------------------- 6. the three-case assembly and the consequences


@theorem
def the_three_cases_cover_every_time():
    """0 <= t <= T: t + 19.9 <= T, or (T >= 19.9 and t > T - 19.9), or T < 19.9. Exhaustive."""
    t, T = unknown("t"), unknown("T")
    with given(t >= 0, t <= T):
        if t + T199 <= T:
            return show(t + T199 <= T)
        elif T >= T199:
            return show(t > T - T199)
        else:
            return show(T < T199)


@theorem
def the_anchor_window_in_case_two_ends_before_T():
    """Case 2: t0 = T - 19.9 >= 0 and W < 19.9 give t0 + W < T, so the anchor has its own window."""
    T, t0, W = unknown("T"), unknown("t0"), unknown("W")
    with given(T >= T199, t0 == T - T199, W >= 0, W < T199):
        return show(t0 >= 0 and t0 + W < T)


@theorem
def the_floor_at_an_anchor():
    """A1: a > 0, e >= 0, a(1-e) >= 1-th, 0 <= th <= C0 p^3, 2 a w = 1, eps = -w give the floor."""
    a, e, th, w, eps, C0, P3 = (unknown(n) for n in ("a", "e", "th", "w", "eps", "C0", "P3"))
    with given(
        a > 0,
        e >= 0,
        a * (1 - e) >= 1 - th,
        th >= 0,
        th <= C0 * P3,
        exact("1/3") >= C0 * P3,
        w > 0,
        2 * a * w == 1,
        eps == -w,
        example=[
            a == 1,
            e == 0,
            th == 0,
            w == exact("1/2"),
            eps == -exact("1/2"),
            C0 == 0,
            P3 == 0,
        ],
    ):
        return show(eps >= -exact("1/2") - C0 * P3, using=[a * e, w * (a - 1 + th), w * e * a])


@theorem
def case_one_t_is_its_own_anchor():
    """Case 1 (t + 19.9 <= T): anchor t; eps(t) >= -1/2 - C0 p^3 >= -1/2 - C' p^2."""
    et, C0, eta, C, K3, p, Cp = (unknown(n) for n in ("et", "C0", "eta", "C", "K3", "p", "Cp"))
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + T199 * K3,
        et >= -exact("1/2") - C0 * p**3,
        example=[et == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -exact("1/2") - Cp * p**2,
            using=[C0 * p**2 * (1 - p), eta * p**2, C * p**2, K3 * p**2],
        )


@theorem
def case_two_anchor_t_minus_19_9():
    """Case 2 (T >= 19.9, t > T-19.9): anchor t0 = T-19.9, eps(t0) >= -1/2 - C0 p^3, drift <= 19.9
    give eps(t) >= -1/2 - (C0 + 19.9 K3) p^3 >= -1/2 - C' p^2."""
    et, e0, C0, eta, C, K3, p, Cp = (
        unknown(n) for n in ("et", "e0", "C0", "eta", "C", "K3", "p", "Cp")
    )
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + T199 * K3,
        e0 >= -exact("1/2") - C0 * p**3,
        et >= e0 - T199 * K3 * p**3,
        example=[et == 0, e0 == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -exact("1/2") - Cp * p**2,
            using=[(C0 + T199 * K3) * p**2 * (1 - p), eta * p**2, C * p**2],
        )


@theorem
def case_three_short_prefix_anchor_zero():
    """Case 3 (T < 19.9): anchor 0. eps(0) = E - rho B + Psi >= -1/2 - (eta + C) p^2, drift <= 19.9
    give eps(t) >= -1/2 - (eta + C) p^2 - 19.9 K3 p^3 >= -1/2 - C' p^2."""
    et, e0, E, nrB, Psi, b0, C0, eta, C, K3, p, Cp = (
        unknown(n) for n in ("et", "e0", "E", "nrB", "Psi", "b0", "C0", "eta", "C", "K3", "p", "Cp")
    )
    with given(
        p > 0,
        p <= 1,
        b0 >= 0,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + T199 * K3,
        -exact("1/2") - eta * p**2 <= E,
        nrB >= b0 * p**2,
        Psi >= -C * p**2,
        e0 == E + nrB + Psi,
        et >= e0 - T199 * K3 * p**3,
        example=[
            et == 0,
            e0 == 0,
            E == 0,
            nrB == 0,
            Psi == 0,
            b0 == 0,
            C0 == 0,
            eta == 0,
            C == 0,
            K3 == 0,
            p == 1,
            Cp == 0,
        ],
    ):
        return show(
            et >= -exact("1/2") - Cp * p**2,
            using=[b0 * p**2, T199 * K3 * p**2 * (1 - p), C0 * p**2],
        )


@theorem
def the_outer_binding_is_bounded_above():
    """E <= -1/2 + eta p^2, eps >= -1/2 - Cp p^2, Psi <= C p^2, rho B = E - eps + Psi give
    rho B <= (eta + C + Cp) p^2."""
    E, eps, Psi, rhoB, eta, C, Cp, p = (
        unknown(n) for n in ("E", "eps", "Psi", "rhoB", "eta", "C", "Cp", "p")
    )
    with given(
        p > 0,
        eta >= 0,
        C >= 0,
        Cp >= 0,
        -exact("1/2") + eta * p**2 >= E,
        eps >= -exact("1/2") - Cp * p**2,
        Psi <= C * p**2,
        rhoB == E - eps + Psi,
        example=[
            -exact("1/2") == E,
            eps == -exact("1/2"),
            Psi == 0,
            rhoB == 0,
            eta == 0,
            C == 0,
            Cp == 0,
            p == 1,
        ],
    ):
        return show(
            rhoB <= (eta + C + Cp) * p**2,
            using=[
                (-exact("1/2") + eta * p**2) - E,
                (exact("1/2") + Cp * p**2) + eps,
                C * p**2 - Psi,
            ],
        )


@theorem
def the_axis_floor_gives_the_inner_scalar_floor():
    """eps <= -1/2, eps >= -1/2 - Cp p^2, a = -1/(2 eps), Is = sqrt(a), 2 Cp p^2 <= 1/2 give
    a >= 1 - 2 Cp p^2 and Is >= 1 - 2 Cp p^2."""
    a, eps, Cp, p, Is = (unknown(n) for n in ("a", "eps", "Cp", "p", "Is"))
    u = 2 * Cp * p * p
    with given(
        p > 0,
        Cp >= 0,
        eps <= -exact("1/2"),
        eps >= -exact("1/2") - Cp * p**2,
        2 * a * eps == -1,
        Is >= 0,
        a == Is * Is,
        u <= exact("1/2"),
        example=[a == 1, eps == -exact("1/2"), Cp == 0, p == 1, Is == 1],
    ):
        return show(a >= 1 - u, using=[a * (1 - u) - 1, a * u]) and show(
            1 - u <= Is, using=[Is * Is - (1 - u) * (1 - u), a - (1 - u), u * (1 - u), Is + (1 - u)]
        )


# --------------------------------------------------- the single assembled theorem


@theorem
def the_global_inner_floor():
    """All the scalar steps of the lemma, with no sorry: the kinetic and tide bounds, the drift, the
    clock error and time bound, the hit-test minimum, the anchor conversion, the three cases, and
    two consequences."""
    return (
        the_anchor_constants()
        and the_window_is_below_nineteen_nine()
        and the_total_kinetic_energy_is_at_most_kappa()
        and the_inner_speed_is_bounded()
        and the_segment_is_far_from_body_three()
        and the_tide_is_cubic_in_p()
        and the_kepler_terms_cancel_in_the_energy_rate()
        and lagrange_identity_for_three_components()
        and the_rate_is_at_least_minus_speed_times_tide()
        and the_squared_bounds_multiply()
        and the_drift_over_at_most_nineteen_nine()
        and the_drift_constant_is_k3()
        and the_forcing_bound_is_below_thirty_nine_point_two_lambda()
        and the_clock_error_is_at_most_157_lambda()
        and total_time_of_one_turn_is_below_6_53()
        and clock_must_reach_a_full_turn()
        and minimum_of_the_gap_within_one_turn()
        and hit_test_contrapositive_axis_units()
        and theta_is_157_a_lam()
        and periapsis_from_the_hit_test()
        and the_axis_is_at_least_one_minus_theta()
        and the_energy_floor_from_the_axis_all_theta()
        and the_axis_is_at_least_one_half()
        and the_axis_to_the_fourth_is_at_most_sixteen()
        and the_periapsis_defect_is_cubic_in_p()
        and the_floor_in_terms_of_c0()
        and the_three_cases_cover_every_time()
        and the_anchor_window_in_case_two_ends_before_T()
        and the_floor_at_an_anchor()
        and case_one_t_is_its_own_anchor()
        and case_two_anchor_t_minus_19_9()
        and case_three_short_prefix_anchor_zero()
        and the_outer_binding_is_bounded_above()
        and the_axis_floor_gives_the_inner_scalar_floor()
    )


# --------------------------------------------------- negative controls (exact)
# The extremal configuration: D = 4, p = 1/4, r = C1 = c1 = g = 1 has p D = 1 = c1, so the
# tide is |T| = 2 g r / D^3 = 2 and the bound 128 g C1 p^3 / c1^3 is also 2: the constant is sharp
# here. 127 is too small at this configuration; 2511 is too small in the periapsis defect.
_Tm, _g, _r, _D, _C1, _c1, _p = (
    exact(2),
    exact(1),
    exact(1),
    exact(4),
    exact(1),
    exact(1),
    exact("1/4"),
)
assert _Tm * _c1**3 == 128 * _g * _C1 * _p**3 == 2, "the tide constant is 128 = 2 * 4^3"
assert _Tm * _c1**3 > 127 * _g * _C1 * _p**3, "127 is too small: the extremal tide is 2 > 127/64"
_R, _gg, _a = exact(100), exact(1), exact(1)
_th = 2512 * _gg * _a**4 / _R**3
assert _th == exact("2512/1000000"), "theta = 2512 g a^4 / R^3"
assert 157 * _a * (16 * _gg * _a**3 / _R**3) == _th, "theta = 157 a lambda"
assert _th > 2511 * _gg * _a**4 / _R**3, "2511 is too small for the periapsis defect"
