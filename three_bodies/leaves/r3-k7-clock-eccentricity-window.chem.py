"""Eccentricity form with the window condition (r3-k7-clock-eccentricity-window).

Joins by reading, which no program here checks (see the markdown beside it):
(F) FORWARD HIT TEST at an anchor: if the forward window [t0, t0 + 7 a^(3/2)] lies in the safe prefix,
(1) of note 89 holds at t0 with D = R/(2a), the inner energy is negative and the pair gap is >= 1 on
the window, then a(1-e) >= 1 - 2512 gamma a^4/R^3 at t0. Source: r2-g6a-hit-test-contrapositive
(read; its own status is proved with named hand steps). A named sorry here, not proved here.
(T) TIME REVERSAL of solutions: (q, Y)(t0 - tau) solves the same equations. Hand proof in the
markdown (section 3); a named sorry here because the program has no ODE.
(H) hypothesis (1) at every time of the prefix, in the -7|w| form, with D = R/(2a):
r2-g6a-hypothesis-check (read, proved-conditional). Its scalar core is re-proved below.
(P) h12 (ii): a <= 1 + 4 C p^2 at every time of the prefix; R >= c1/p - 2 C1 (read).
Every number is exact. Nothing here is a float run.
"""

from chemlean import *

r2 = use("r2-g6a-inner-floor-from-periapsis")
wg = use("r2-g6a-window-geometry")

# ---------------------------------------------------------------- which times have a window


@theorem
def a_time_without_a_window_lies_strictly_between_T_minus_W_and_W():
    """The window of t is [t, t+W] or [t-W, t]. Neither lies in [0,T] iff T - W < t < W (t in [0,T])."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, t >= 0, t <= T, t > T - W, t < W, example=[W == 7, T == 10, t == 5]):
        return show(t + W > T) and show(t - W < 0)


@theorem
def a_forward_window_fits_when_t_is_early():
    """0 <= t <= T - W: [t, t+W] lies in [0,T]."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, t >= 0, t <= T - W, example=[W == 7, T == 20, t == 3]):
        return show(t + W <= T) and show(t >= 0)


@theorem
def a_past_window_fits_when_t_is_late():
    """W <= t <= T: [t-W, t] lies in [0,T]."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, t >= W, t <= T, example=[W == 7, T == 20, t == 10]):
        return show(t - W >= 0) and show(t <= T)


@theorem
def every_time_has_a_window_once_T_is_twice_the_window():
    """T >= 2W and t > T - W (no forward window) give t >= W (a past window)."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, T >= 2 * W, t > T - W, example=[W == 7, T == 14, t == 8]):
        return show(t > W)


@theorem
def a_prefix_shorter_than_one_window_gives_no_time_a_window():
    """T < W and 0 <= t <= T: t > T - W and t < W, so t has no window (T < 7 at a = 1)."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, T < W, t >= 0, t <= T, example=[W == 7, T == 2, t == 1]):
        return show(t > T - W) and show(t < W)


@theorem
def the_apoapsis_start_of_the_kepler_example_has_a_prefix_shorter_than_seven():
    """a = 1, e = 1/2: from apoapsis (E = pi) to r = 1 again (E = 3 pi/2) takes pi/2 + 1/2 < 7.

    r = 1 - (1/2) cos E and t = E - (1/2) sin E. pi < 3.1416 is classical (quoted).
    """
    pi = unknown("pi")
    with given(pi > 3, pi < exact("3.1416"), example=[pi == exact("3.14")]):
        duration = (3 * pi / 2 - exact("-1/2") * 1) - (pi - 0)  # (3pi/2 + 1/2) - pi
        return show(duration < 7)


@theorem
def the_two_window_thresholds_are_39_8_and_20():
    """W < 19.9 for a <= 2, so 2W < 39.8; and W < 10 for a <= 1.26, so 2W < 20."""
    W2, W1 = unknown("W2"), unknown("W1")
    with given(W2 < exact("199/10"), W1 < 10, W2 > 0, W1 > 0):
        return show(2 * W2 < exact("398/10")) and show(2 * W1 < 20)


# ---------------------------------------------------------------- the reversed window


@theorem
def the_reversed_window_is_the_past_window():
    """tau in [0, W] and s = t - tau: s in [t - W, t]; and if t - W >= 0, t <= T then s in [0, T]."""
    t, T, W, tau = unknown("t"), unknown("T"), unknown("W"), unknown("tau")
    with given(W > 0, t <= T, t - W >= 0, tau >= 0, tau <= W, example=[W == 7, t == 10, T == 12, tau == 3]):
        return show(t - tau >= t - W) and show(t - tau <= t) and show(t - tau >= 0) and show(t - tau <= T)


@theorem
def the_reversed_orbit_has_the_same_scalars_and_a_flipped_radial_velocity():
    """(q, u, Y, V) -> (q, -u, Y, -V): s flips, b is kept, |u|^2 is kept, w = Y.V/R flips (r2 window geometry)."""
    return wg.time_reversal_keeps_the_inner_scalars()


# ---------------------------------------------------------------- hypothesis (1) in the -7|w| form


@theorem
def hypothesis_one_in_the_size_of_w_form_at_half_the_distance():
    """With D = R'/2, aw = |w'| <= (3/2) V0: R' - 7 aw - 2.04 c - D - 98 (1+g) y^2 > 0 (y = 1/R').

    The same inequality as r2-g6a-hypothesis-check Step (b) 3, with -7 aw in place of 7 min(0, w).
    """
    Rp, aw, V0, g, c, y = (unknown(n) for n in ("Rp", "aw", "V0", "g", "c", "y"))
    with given(
        V0 >= 0,
        g > 0,
        c > 0,
        c <= 1,
        Rp >= 21 * V0 + 5 + 196 * (1 + g),
        Rp >= 1,
        aw >= 0,
        aw <= exact("3/2") * V0,
        y > 0,
        y * Rp == 1,
        example=[V0 == 0, g == 1, c == 1, Rp == 500, aw == 0, y == exact("1/500")],
    ):
        return show(y <= 1, using=[y * (Rp - 1)]) and show(y**2 <= 1, using=[y * (1 - y)]) and show(
            Rp - 7 * aw - exact("2.04") * c - Rp / 2 - 98 * (1 + g) * y**2 > 0,
            using=[(1 + g) * (1 - y**2)],
        )


@theorem
def the_size_of_w_form_gives_both_directions():
    """If R0 - 7 aw - 2.04 c > D + G with aw >= w and aw >= -w, (1) holds for w0 = w and for w0 = -w."""
    R0, w, c, D, G, aw = (unknown(n) for n in ("R0", "w", "c", "D", "G", "aw"))
    gap = exact("204/100") * c
    with given(aw >= w, aw >= -w, R0 - 7 * aw - gap > D + G, example=[R0 == 100, w == 1, c == 1, D == 10, G == 1, aw == 1]):
        return show(R0 + 7 * min(0, w) - gap > D + G) and show(R0 + 7 * min(0, -w) - gap > D + G)


@theorem
def the_old_form_alone_misses_the_reversed_side():
    """Exact counterexample (r2 window geometry): 20.98 > 20.1225 but 13.98 is not > 20.1225."""
    return wg.hypothesis_one_alone_does_not_cover_the_reversed_side()


# ---------------------------------------------------------------- from the periapsis to e


@theorem
def the_eccentricity_bound_from_the_periapsis():
    """a e <= a - 1 + th, a >= 1 - th, th <= 1/3, a - 1 <= 4x, e >= 0 give e <= (3/2)(4x + th)."""
    return r2.the_eccentricity_bound_from_the_periapsis()


@theorem
def the_periapsis_defect_is_cubic():
    """th R^3 = 2512 g a4, a4 <= 16, R >= c1/(2p) give th <= C0 p^3 (r2)."""
    return r2.the_periapsis_defect_is_cubic_in_p() and r2.the_distance_to_the_third_body_is_half_the_scale()


@theorem
def the_axis_is_at_least_the_periapsis():
    """a > 0, e >= 0, a(1-e) >= 1 - th give a >= 1 - th."""
    return r2.the_axis_is_at_least_the_periapsis()


@theorem
def the_axis_is_at_least_two_thirds():
    """a >= 1 - th and th <= 1/3 give a >= 2/3."""
    a, th = unknown("a"), unknown("th")
    with given(a >= 1 - th, th <= exact("1/3"), example=[a == 1, th == 0]):
        return show(a >= exact("2/3"))


@theorem
def e_at_most_three_halves_of_four_x_plus_theta_with_the_theta_cubic():
    """e <= (3/2)(4x + th) and th <= C0 p^3 <= C0 p^2 (p <= 1) give e <= (3/2)(4C + C0) p^2, x = C p^2."""
    e, C, C0, p, th = (unknown(n) for n in ("e", "C", "C0", "p", "th"))
    with given(
        p > 0,
        p <= 1,
        C >= 0,
        C0 >= 0,
        th >= 0,
        th <= C0 * p**3,
        e <= exact("3/2") * (4 * C * p**2 + th),
        example=[e == 0, C == 0, C0 == 0, p == 1, th == 0],
    ):
        return show(e <= exact("3/2") * (4 * C + C0) * p**2, using=[C0 * p**2 * (1 - p)])


# ---------------------------------------------------------------- the two named hand steps


@theorem
def reversed_curves_solve_the_same_equations():
    """Hand proof in the markdown, section 3: x~(tau) = x(t0 - tau) has x~'' = F(x~)."""
    return sorry(
        "time reversal (markdown section 3): x~'(tau) = -x'(t0 - tau), x~''(tau) = x''(t0 - tau) = "
        "F(x~(tau)); the equations of note 95 are q'' = F1(q, Y), Y'' = F2(q, Y), forces on positions only"
    )


@theorem
def sibling_forward_hit_test_at_an_anchor():
    """Not shown here (F): the forward hit test at an anchor whose forward window lies in the prefix."""
    return sorry(
        "F: a(1-e) >= 1 - 2512 gamma a^4/R^3 at an anchor t0, from the data of t0 alone: (1) at D = R/(2a), "
        "negative inner energy, pair gap >= 1 on [t0, t0 + 7 a^(3/2)] (r2-g6a-hit-test-contrapositive, "
        "Corollary 3' with the unit d = 1/a; hypotheses H0, H1+, H2 are all local to the window)"
    )


# ---------------------------------------------------------------- the assembly


@theorem
def the_reversed_state_meets_the_forward_hypotheses():
    """At t with a past window in [0,T]: the reversed solution has the same a, e, R, gaps, eps; its
    forward window is the past window of t; (1) holds for it because the -7|w| form holds."""
    return (
        reversed_curves_solve_the_same_equations()
        and the_reversed_window_is_the_past_window()
        and the_reversed_orbit_has_the_same_scalars_and_a_flipped_radial_velocity()
        and hypothesis_one_in_the_size_of_w_form_at_half_the_distance()
        and the_size_of_w_form_gives_both_directions()
    )


@theorem
def the_eccentricity_form_with_the_window_condition():
    """At every t of [0,T] with [t, t+W(t)] or [t-W(t), t] in [0,T]: e(t) <= (3/2)(4 C p^2 + th),
    th <= C0 p^3, hence e <= (3/2)(4C + C0) p^2."""
    return (
        sibling_forward_hit_test_at_an_anchor()
        and the_reversed_state_meets_the_forward_hypotheses()
        and a_forward_window_fits_when_t_is_early()
        and a_past_window_fits_when_t_is_late()
        and the_axis_is_at_least_the_periapsis()
        and the_axis_is_at_least_two_thirds()
        and the_periapsis_defect_is_cubic()
        and the_eccentricity_bound_from_the_periapsis()
        and e_at_most_three_halves_of_four_x_plus_theta_with_the_theta_cubic()
    )


@theorem
def the_form_holds_at_every_time_once_T_is_twice_the_window():
    """With T >= 2 sup W (39.8; 20 once a <= 1.26) every t has a window, so the form holds at every t."""
    return (
        the_eccentricity_form_with_the_window_condition()
        and every_time_has_a_window_once_T_is_twice_the_window()
        and the_two_window_thresholds_are_39_8_and_20()
    )


@theorem
def the_form_cannot_be_had_at_a_time_without_a_window_from_these_hypotheses():
    """A prefix shorter than one window has no time with a window, and the Kepler apoapsis start (e = 1/2)
    fits in such a prefix (hand sketch for the full three-body statement; the numbers are exact)."""
    return (
        a_prefix_shorter_than_one_window_gives_no_time_a_window()
        and the_apoapsis_start_of_the_kepler_example_has_a_prefix_shorter_than_seven()
    )
