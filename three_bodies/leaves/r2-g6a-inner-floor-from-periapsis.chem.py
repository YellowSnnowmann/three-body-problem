"""Scalar steps of r2-g6a-inner-floor-from-periapsis (see the markdown beside it).

Joins by reading, which no program here checks (each is a named sorry below or a `given`):
(J1) the hit test in physical form at an anchor t0 whose forward window of 7 axis units lies in the
safe prefix: a(1-e) >= 1 - 2512 gamma a^4/R^3 (r2-g6a-hit-test-contrapositive section 5, read; its
own status is "reduced" to S1..S4, whose leaves are proved or proved-conditional);
(J2) hypothesis (1) of note 89 with D = R/(2a), in the -7|w| form, at every time of the prefix
(r2-g6a-hypothesis-check, read, proved-conditional);
(J3) h12 (i), (ii): r <= C1, R >= c1/p - 2 C1, a <= 2, Psi bounds, E <= -1/4; no use of (b') (read);
(J4) the units dictionary: the floor 1 is d = 1/a in axis units, the window is 7 a^(3/2) note-95
time units (r2-g6a-units-dictionary, read);
(J5) d eps/dt = u.T and the tide bound |T| <= 2 gamma r / D^3 when the pair segment is farther than
D from body three (r2-g6a-tide-bound, read; chain rule by hand, markdown section 3);
(J6) the kinetic bound |u|^2 <= 2 kappa on the prefix (r2-g6a-hypothesis-check Step E, read);
(J7) time reversal, used only for the eccentricity form at late times (r2-g6a-window-geometry
Step 3, read). The theorems below check only the real-number steps.
"""

from chemlean import *

# ---------------------------------------------------------------- periapsis to axis (section 1)


@theorem
def the_axis_is_at_least_the_periapsis():
    """a > 0, e >= 0 and a(1-e) >= 1-th give a >= 1-th. No drift analysis: only e >= 0."""
    a, e, th = unknown("a"), unknown("e"), unknown("th")
    with given(a > 0, e >= 0, a * (1 - e) >= 1 - th):
        return show(a >= 1 - th, using=[a * e])


@theorem
def with_zero_tide_the_kepler_orbit_has_a_at_least_one():
    """With th = 0 the same step reads: a(1-e) >= 1, e >= 0, a > 0 give a >= 1 (the Kepler check)."""
    a, e = unknown("a"), unknown("e")
    with given(a > 0, e >= 0, a * (1 - e) >= 1):
        return show(a >= 1, using=[a * e])


@theorem
def the_energy_floor_from_the_axis():
    """w = -eps > 0, 2 a w = 1 (eps = -1/(2a)), a >= 1-th, 0 <= th <= 1/2 give w <= 1/2 + th."""
    a, w, th = unknown("a"), unknown("w"), unknown("th")
    with given(a > 0, w > 0, 2 * a * w == 1, th >= 0, th <= exact("1/2"), a >= 1 - th):
        return show(w <= exact("1/2") + th, using=[w * (a - 1 + th)])


@theorem
def the_distance_to_the_third_body_is_half_the_scale():
    """m = c1/p >= 4 C1 and R >= m - 2 C1 give R >= m/2, that is R >= c1/(2p)."""
    m, C1, R = unknown("m"), unknown("C1"), unknown("R")
    with given(C1 > 0, m >= 4 * C1, R >= m - 2 * C1):
        return show(R >= m / 2)


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a4, a4 <= 16, R^3 U >= 1 (U = (2p/c1)^3) give th <= 2512*16 g U."""
    th, g, a4, R3, U = (unknown(n) for n in ("th", "g", "a4", "R3", "U"))
    with given(g > 0, a4 > 0, a4 <= 16, U > 0, R3 > 0, R3 * U >= 1, th >= 0, th * R3 == 2512 * g * a4):
        return show(th <= 2512 * 16 * g * U, using=[th * R3 * U, R3 * U, g * a4 * U])


@theorem
def cubic_defect_is_below_quadratic():
    """0 < p <= 1 gives p^3 <= p^2, so th <= C p^3 gives th <= C p^2."""
    p, C = unknown("p"), unknown("C")
    with given(p > 0, p <= 1, C >= 0):
        return show(C * p * p * p <= C * p * p, using=[C * p * p * (1 - p)])


@theorem
def the_axis_floor_gives_the_inner_scalar_floor():
    """I = sqrt(a) >= 1-th (th in [0,1]), since I^2 = a >= 1-th >= (1-th)^2."""
    I, a, th = unknown("I"), unknown("a"), unknown("th")
    with given(I >= 0, I * I == a, th >= 0, th <= 1, a >= 1 - th):
        return show(I >= 1 - th, using=[(1 - th) * (1 - th), (I - (1 - th)) * (I + 1 - th)])


@theorem
def the_outer_binding_is_bounded_above():
    """E <= -1/2 + eta P (P = p^2), eps >= -1/2 - x, Psi <= C P give rho B = E - eps + Psi <= (eta+C) P + x."""
    E, eps, Psi, x, eta, C, P, rB = (unknown(n) for n in ("E", "eps", "Psi", "x", "eta", "C", "P", "rB"))
    with given(E <= -exact("1/2") + eta * P, eps >= -exact("1/2") - x, Psi <= C * P, rB == E - eps + Psi):
        return show(rB <= (eta + C) * P + x)


@theorem
def the_eccentricity_bound_from_the_periapsis():
    """a e <= a-1+th, a >= 1-th, th <= 1/3, a-1 <= 4x (x >= 0), e >= 0 give e <= (3/2)(4x+th)."""
    a, e, th, x = (unknown(n) for n in ("a", "e", "th", "x"))
    with given(e >= 0, th >= 0, th <= exact("1/3"), x >= 0, a >= 1 - th, a - 1 <= 4 * x, a * e <= a - 1 + th):
        return show(e <= exact("3/2") * (4 * x + th), using=[(a - exact("2/3")) * e])


# ---------------------------------------------------------------- the drift step (section 3)


@theorem
def the_inner_energy_floor_at_the_start():
    """eps0 = E - rho B + Psi with E >= -1/2 - eta P, -rho B >= b0 P >= 0, Psi >= -C P gives eps0 >= -1/2 - (eta+C) P."""
    eps0, E, nrB, Psi, eta, C, b0, P = (unknown(n) for n in ("eps0", "E", "nrB", "Psi", "eta", "C", "b0", "P"))
    with given(
        P >= 0,
        b0 >= 0,
        E >= -exact("1/2") - eta * P,
        nrB >= b0 * P,
        Psi >= -C * P,
        eps0 == E + nrB + Psi,
    ):
        return show(eps0 >= -exact("1/2") - (eta + C) * P, using=[b0 * P])


@theorem
def the_pair_segment_is_a_quarter_scale_from_body_three():
    """m = c1/p >= 4 C1, R >= m - 2 C1, r <= C1, c <= 1, dist >= R - c r give dist >= m/4."""
    m, C1, R, r, c, dist = (unknown(n) for n in ("m", "C1", "R", "r", "c", "dist"))
    with given(
        C1 > 0,
        m >= 4 * C1,
        R >= m - 2 * C1,
        r > 0,
        r <= C1,
        c > 0,
        c <= 1,
        dist >= R - c * r,
        example=[C1 == 1, m == 4, R == 2, r == 1, c == 1, dist == 1],
    ):
        return show(dist >= m / 4, using=[c * r, (1 - c) * r, c * (C1 - r)])


@theorem
def a_smaller_inverse_distance_has_a_smaller_cube():
    """0 <= Z <= 4 z (Z = 1/D, z = p/c1, from D >= c1/(4p)) gives Z^3 <= 64 z^3."""
    Z, z = unknown("Z"), unknown("z")
    with given(Z >= 0, Z <= 4 * z):
        return show(
            Z * Z * Z <= 64 * z * z * z,
            using=[(4 * z - Z) * Z * Z, (4 * z - Z) * Z * z, (4 * z - Z) * z * z, Z * Z, Z * z, z * z],
        )


@theorem
def the_tide_is_cubic_in_p():
    """|T| <= 2 g r Z3, 0 < r <= C1, 0 <= Z3 <= 64 z3 give |T| <= 128 g C1 z3."""
    Tn, g, r, C1, Z3, z3 = (unknown(n) for n in ("Tn", "g", "r", "C1", "Z3", "z3"))
    with given(g > 0, r > 0, r <= C1, Z3 >= 0, Z3 <= 64 * z3, Tn <= 2 * g * r * Z3):
        return show(Tn <= 128 * g * C1 * z3, using=[g * (C1 - r) * Z3, g * C1 * (64 * z3 - Z3)])


@theorem
def the_inner_speed_is_bounded():
    """|u|^2 <= 2 kappa = Vu^2 with |u|, Vu >= 0 gives |u| <= Vu."""
    U, Vu, k = unknown("U"), unknown("Vu"), unknown("k")
    with given(U >= 0, Vu >= 0, U * U <= 2 * k, Vu * Vu == 2 * k):
        return show(U <= Vu, using=[(U - Vu) * (U + Vu)])


@theorem
def the_drift_over_at_most_twenty_time_units():
    """eps(t) >= eps(t0) - dt U Tn (mean value), 0 <= dt <= 199/10, 0 <= U <= Vu, 0 <= Tn <= Q give eps(t) >= eps(t0) - (199/10) Vu Q."""
    et, e0, dt, U, Vu, Tn, Q = (unknown(n) for n in ("et", "e0", "dt", "U", "Vu", "Tn", "Q"))
    with given(dt >= 0, dt <= exact("199/10"), U >= 0, U <= Vu, Tn >= 0, Tn <= Q, et >= e0 - dt * U * Tn):
        return show(
            et >= e0 - exact("199/10") * Vu * Q,
            using=[dt * U * (Q - Tn), dt * (Vu - U) * Q, (exact("199/10") - dt) * Vu * Q, U * Tn, Vu * Q],
        )


@theorem
def the_floor_survives_a_drift_of_order_p_cubed():
    """eps(t) >= eps(t0) - K p^3, eps(t0) >= -1/2 - A p^2, K >= 0, 0 < p <= 1 give eps(t) >= -1/2 - (A+K) p^2."""
    et, e0, K, A, p = (unknown(n) for n in ("et", "e0", "K", "A", "p"))
    with given(K >= 0, p > 0, p <= 1, e0 >= -exact("1/2") - A * p * p, et >= e0 - K * p * p * p):
        return show(et >= -exact("1/2") - (A + K) * p * p, using=[K * p * p * (1 - p)])


# ---------------------------------------------------------------- the anchor (section 3)


@theorem
def the_window_is_below_19_9():
    """W >= 0, W^2 = 49 a^3, 0 < a <= 2 give W < 199/10 (49 * 8 = 392 < 396.01)."""
    W, a = unknown("W"), unknown("a")
    with given(W >= 0, a > 0, a <= 2, W * W == 49 * a * a * a, example=[W == 7, a == 1]):
        return show(
            W < exact("199/10"),
            using=[(2 - a) * a * a, (2 - a) * a, (2 - a), (W - exact("199/10")) * (W + exact("199/10"))],
        )


@theorem
def anchor_at_t_when_its_forward_window_fits():
    """t + 199/10 <= T and W < 199/10 give t + W <= T: t is its own anchor, with drift 0."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(t >= 0, t + exact("199/10") <= T, W < exact("199/10")):
        return show(t + W <= T)


@theorem
def anchor_at_t_minus_19_9_late_in_a_long_prefix():
    """T >= 199/10, T - 199/10 < t <= T, t0 = T - 199/10, W < 199/10 give t0 >= 0, t0 + W <= T, 0 <= t - t0 <= 199/10."""
    t, T, W, t0 = (unknown(n) for n in ("t", "T", "W", "t0"))
    with given(T >= exact("199/10"), t > T - exact("199/10"), t <= T, t0 == T - exact("199/10"), W < exact("199/10")):
        return show(t0 >= 0 and t0 + W <= T and t - t0 >= 0 and t - t0 <= exact("199/10"))


@theorem
def anchor_at_zero_in_a_short_prefix():
    """T < 199/10 and 0 <= t <= T: the anchor is t0 = 0 (the initial data), with 0 <= t - 0 <= 199/10."""
    t, T = unknown("t"), unknown("T")
    with given(t >= 0, t <= T, T < exact("199/10")):
        return show(t <= exact("199/10"))


# ---------------------------------------------------------------- named steps not shown here


@theorem
def hand_the_inner_energy_moves_at_the_rate_u_dot_tide():
    """Not shown in the program: d eps/dt = u.T on the prefix (chain rule, r >= 1), so by the mean
    value inequality eps(t) >= eps(t0) - |t - t0| sup|u| sup|T|; with |T| <= 2 gamma r/D^3 (tide-bound
    leaf) for D the distance from the pair segment to body three. Hand proof in markdown section 3.
    """
    return sorry(
        "J5: d eps/dt = u.T (chain rule) and the mean value inequality on [t0, t]; tide bound |T| <= "
        "2 gamma r / D^3 from r2-g6a-tide-bound; |u|^2 <= 2 kappa from r2-g6a-hypothesis-check Step E"
    )


@theorem
def sibling_hit_test_at_a_forward_anchor():
    """Not shown here: J1 with J2 and J4 at an anchor t0 whose forward window [t0, t0 + 7 a^(3/2)] lies
    in the safe prefix: a(1-e) >= 1 - 2512 gamma a^4 / R^3 at t0 (all quantities at t0).
    """
    return sorry(
        "J1 hit-test (r2-g6a-hit-test-contrapositive, reduced to S1..S4) at d = 1/a in axis units, with "
        "J2 hypothesis (1), D = R/(2a) (r2-g6a-hypothesis-check, proved-conditional) and J4 the units "
        "dictionary (r2-g6a-units-dictionary, proved): forward window only, no time reversal"
    )


@theorem
def sibling_time_reversal_for_a_past_window():
    """Not shown here (J7), used only for the eccentricity form at a time whose window is in the past."""
    return sorry(
        "J7 time reversal (r2-g6a-window-geometry Step 3, hand): the reversed state at t has forward "
        "window = the past window of t, same a, e, R, gaps; hypothesis (1) in the -7|w| form is kept"
    )


@theorem
def the_inner_floor_holds_on_every_safe_prefix():
    """(b') at every t of every safe prefix, any T >= 0: anchor + periapsis floor + drift <= 19.9."""
    return (
        sibling_hit_test_at_a_forward_anchor()
        and hand_the_inner_energy_moves_at_the_rate_u_dot_tide()
        and the_axis_is_at_least_the_periapsis()
        and the_energy_floor_from_the_axis()
        and the_distance_to_the_third_body_is_half_the_scale()
        and the_periapsis_defect_is_cubic_in_p()
        and cubic_defect_is_below_quadratic()
        and the_inner_energy_floor_at_the_start()
        and the_pair_segment_is_a_quarter_scale_from_body_three()
        and a_smaller_inverse_distance_has_a_smaller_cube()
        and the_tide_is_cubic_in_p()
        and the_inner_speed_is_bounded()
        and the_drift_over_at_most_twenty_time_units()
        and the_floor_survives_a_drift_of_order_p_cubed()
        and the_window_is_below_19_9()
        and anchor_at_t_when_its_forward_window_fits()
        and anchor_at_t_minus_19_9_late_in_a_long_prefix()
        and anchor_at_zero_in_a_short_prefix()
        and the_outer_binding_is_bounded_above()
        and the_axis_floor_gives_the_inner_scalar_floor()
    )


@theorem
def the_eccentricity_form_at_a_time_with_a_window():
    """e <= (3/2)(4x + th) at every t that has a one-sided window inside the prefix."""
    return (
        sibling_hit_test_at_a_forward_anchor()
        and sibling_time_reversal_for_a_past_window()
        and the_eccentricity_bound_from_the_periapsis()
    )
