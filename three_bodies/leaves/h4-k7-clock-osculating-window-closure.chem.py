"""h4-k7-clock-osculating-window-closure: scalar checks for the window-conditioned
eccentricity statement of the osculating two-clock proof.

The proof is the markdown beside this file. chemlean has no derivative, no integral and no ODE,
so the analytic steps -- the time reversal of a classical solution, the transport of hypothesis
(1) of note 89 through reversal, and the anchor rescaling -- are hand proofs in the markdown.
This program checks the real-number arithmetic, the exact counterexample, the cover of the time
line by one-sided windows, and the two coverage thresholds. Every number is exact; no float is
used anywhere.

Joins made only by reading: none. The single named sorry is the new forward periapsis hit
theorem of the osculating two-clock route (osculating_forward_hit_test_at_an_anchor), assembled in
h4-k7-clock-osculating-floor-assembly (3*) from its two clock lemmas, none of which is imported
here as a premise. Its reversed form is *derived* here by hand (markdown section 3), not assumed.
"""

from chemlean import *

C204 = exact("204/100")          # 2.04, the bootstrap radius bound
LAM = exact("1/1000")            # lambda <= 1/1000
T398 = exact("398/10")           # 39.8
PI16 = exact("31416/10000")      # pi < 3.1416


# ============================================================ 0. exact constants
# The oscillator numbers, the periapsis defect, and the two Greek constants.

assert 157 * 16 == 2512, "theta = 157 a lambda, lambda = 16 gamma a^3 / R^3"
assert 8 * 2512 * 16 == 321536, "C0 = 321536 gamma / c1^3"
assert 46 <= 157, "the element-tube radius defect 46 lambda is inside the 157 lambda form"
# the counterexample to the min(0,w) form (r2-g6a-window-geometry), exact
assert exact("2098/100") > exact("201225/10000"), "22 - 1.02 = 20.98 > 20.1225 (forward, true)"
assert not (exact("1398/100") > exact("201225/10000")), "22 - 7 - 1.02 = 13.98 is not > 20.1225"
assert 49 * 2 / (2 * 400) == exact("1225/10000"), "49 (1+gamma)/(2 D^2) = 0.1225 at D = 20, gamma = 1"


# ============================================================ 1. which times have a window
# W(t) = 7 a(t)^(3/2); the window of t is [t, t+W] or [t-W, t].


@theorem
def a_forward_window_fits_when_t_is_early():
    """0 <= t and t + W <= T: [t, t+W] lies in [0,T]."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, t >= 0, t + W <= T, example=[W == 7, T == 20, t == 3]):
        return show(t <= T)


@theorem
def a_past_window_fits_when_t_is_late():
    """t - W >= 0 and t <= T: [t-W, t] lies in [0,T]."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, t - W >= 0, t <= T, example=[W == 7, T == 20, t == 10]):
        return show(t - W <= T) and show(t - W >= 0)


@theorem
def no_window_on_either_side_means_T_minus_W_is_below_t_below_W():
    """Neither [t,t+W] nor [t-W,t] lies in [0,T] (with 0 <= t <= T) iff t + W > T and t - W < 0."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, t >= 0, t <= T, t + W > T, t - W < 0, example=[W == 7, T == 10, t == 5]):
        return show(t > T - W) and show(t < W)


@theorem
def every_time_has_a_window_once_T_is_twice_the_window():
    """T >= 2W, 0 <= t <= T and t > T - W give t >= W, so the past window [t-W,t] fits."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, T >= 2 * W, t >= 0, t <= T, t > T - W, example=[W == 7, T == 14, t == 8]):
        return show(t - W >= 0)


@theorem
def a_prefix_shorter_than_one_window_gives_no_time_a_window():
    """T < W and 0 <= t <= T: t + W > T and t - W < 0, so t has no window."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, T < W, t >= 0, t <= T, example=[W == 7, T == 2, t == 1]):
        return show(t + W > T) and show(t - W < 0)


@theorem
def the_two_window_thresholds_are_39_8_and_20():
    """W < 19.9 for a <= 2, so 2W < 39.8; and W < 10 for a <= 1.26, so 2W < 20."""
    W2, W1 = unknown("W2"), unknown("W1")
    with given(W2 > 0, W1 > 0, W2 < exact("199/10"), W1 < 10, example=[W2 == 7, W1 == 7]):
        return show(2 * W2 < T398) and show(2 * W1 < 20)


@theorem
def the_window_is_below_19_9_when_the_axis_is_below_two():
    """a <= 2 gives W^2 = 49 a^3 <= 392 < 396.01 = 19.9^2, and W >= 0 gives W < 19.9."""
    W, a = unknown("W"), unknown("a")
    with given(W >= 0, a > 0, a <= 2, W * W == 49 * a**3, example=[W == 7, a == 1]):
        return show(W * W < (exact("199/10"))**2, using=[49 * (2**3 - a**3)]) and show(
            W < exact("199/10"), using=[(exact("199/10") - W) * (exact("199/10") + W)]
        )


# ============================================================ 2. the reversed window


@theorem
def the_reversed_window_is_the_past_window():
    """tau in [0,W] and s = t - tau: s in [t-W, t]; and t-W >= 0, t <= T give s in [0,T]."""
    t, T, W, tau = unknown("t"), unknown("T"), unknown("W"), unknown("tau")
    with given(W > 0, t <= T, t - W >= 0, tau >= 0, tau <= W, example=[W == 7, t == 10, T == 12, tau == 3]):
        return show(t - tau >= t - W) and show(t - tau <= t) and show(t - tau >= 0) and show(t - tau <= T)


@theorem
def the_reversed_state_keeps_the_axis_and_the_eccentricity():
    """(q,u,Y,V) -> (q,-u,Y,-V) keeps r, |u|^2, so eps = |u|^2/2 - 1/r, a = -1/(2 eps) and
    e^2 = 1 + 2 eps |s|^2 are kept (s flips but |s|^2 is kept); w = Y.V/R flips."""
    usq, r, s2, w = (unknown(n) for n in ("usq", "r", "s2", "w"))
    usqR, rR, s2R = unknown("usqR"), unknown("rR"), unknown("s2R")
    with given(
        r > 0, rR > 0, rR == r,
        usqR == usq, s2R == s2,
        example=[usq == 1, r == 1, s2 == 1, w == 1, usqR == 1, rR == 1, s2R == 1],
    ):
        eps = usq / 2 - 1 / r
        epsR = usqR / 2 - 1 / rR
        e2 = 1 + 2 * eps * s2
        e2R = 1 + 2 * epsR * s2R
        return show(epsR == eps) and show(e2R == e2)


# ============================================================ 3. hypothesis (1) in the -7|w| form


@theorem
def hypothesis_one_in_the_size_of_w_form_at_half_the_distance():
    """With D = R'/2, aw = |w'| <= (3/2) V0: R' - 7 aw - 2.04 c - D - 98 (1+g) y^2 > 0 (y = 1/R').

    The same inequality as r2-g6a-hypothesis-check Step (b) 3, with -7 aw in place of 7 min(0, w).
    """
    Rp, aw, V0, g, c, y = (unknown(n) for n in ("Rp", "aw", "V0", "g", "c", "y"))
    with given(
        V0 >= 0, g > 0, c > 0, c <= 1,
        Rp >= 21 * V0 + 5 + 196 * (1 + g), Rp >= 1,
        aw >= 0, aw <= exact("3/2") * V0,
        y > 0, y * Rp == 1,
        example=[V0 == 0, g == 1, c == 1, Rp == 500, aw == 0, y == exact("1/500")],
    ):
        return show(y <= 1, using=[y * (Rp - 1)]) and show(y**2 <= 1, using=[y * (1 - y)]) and show(
            Rp - 7 * aw - C204 * c - Rp / 2 - 98 * (1 + g) * y**2 > 0,
            using=[(1 + g) * (1 - y**2)],
        )


@theorem
def the_size_of_w_form_gives_both_directions():
    """If R0 - 7 aw - 2.04 c > D + G with aw >= w and aw >= -w, (1) holds for w0 = w and for w0 = -w."""
    R0, w, c, D, G, aw = (unknown(n) for n in ("R0", "w", "c", "D", "G", "aw"))
    gap = C204 * c
    with given(aw >= w, aw >= -w, R0 - 7 * aw - gap > D + G, example=[R0 == 100, w == 1, c == 1, D == 10, G == 1, aw == 1]):
        return show(R0 + 7 * min(0, w) - gap > D + G) and show(R0 + 7 * min(0, -w) - gap > D + G)


@theorem
def the_min_form_alone_misses_the_reversed_side():
    """Exact counterexample: gamma = 1, c = 1/2, D = 20, R0 = 22, w0 = 1.

    22 - 1.02 = 20.98 > 20.1225 holds, but the reversed form 22 - 7 - 1.02 = 13.98 is not > 20.1225.
    So the min(0,w0) form does not cover the reversed window; the -7|w0| form does.
    """
    return (
        exact("2098/100") > exact("201225/10000")
        and not (exact("1398/100") > exact("201225/10000"))
    )


# ============================================================ 4. from the periapsis to e
# theta = 2512 gamma a^4 / R^3; C p^2 is the h12 (ii) axis slack (a - 1 <= 4 C p^2).


@theorem
def the_axis_is_at_least_the_periapsis():
    """a > 0, e >= 0 and a(1-e) >= 1-th give a >= 1-th. Only e >= 0 is used."""
    a, e, th = unknown("a"), unknown("e"), unknown("th")
    with given(a > 0, e >= 0, a * (1 - e) >= 1 - th, example=[a == 1, e == 0, th == 0]):
        return show(a >= 1 - th, using=[a * e])


@theorem
def the_axis_is_at_least_two_thirds():
    """a >= 1 - th and 0 <= th <= 1/3 give a >= 2/3."""
    a, th = unknown("a"), unknown("th")
    with given(th >= 0, th <= exact("1/3"), a >= 1 - th, example=[a == 1, th == 0]):
        return show(a >= exact("2/3"))


@theorem
def the_periapsis_defect_is_cubic():
    """th R^3 = 2512 gamma a^4, a^4 <= 16, R^3 U >= 1 (U = (2p/c1)^3, i.e. R >= c1/(2p))
    give th <= 321536 gamma p^3 / c1^3, that is th <= C0 p^3 with C0 = 321536 gamma/c1^3."""
    th, g, a4, R3, U = (unknown(n) for n in ("th", "g", "a4", "R3", "U"))
    with given(g > 0, a4 > 0, a4 <= 16, U > 0, R3 > 0, R3 * U >= 1, th >= 0, th * R3 == 2512 * g * a4,
               example=[th == 2512, g == 1, a4 == 1, R3 == 1, U == 1]):
        return show(th <= 321536 * g * U, using=[th * R3 * U, R3 * U, g * a4 * U])


@theorem
def the_eccentricity_bound_from_the_periapsis():
    """a e <= a - 1 + th, a >= 1 - th, th <= 1/3, a - 1 <= 4x (x >= 0), e >= 0 give
    e <= (3/2)(4x + th)."""
    a, e, th, x = (unknown(n) for n in ("a", "e", "th", "x"))
    with given(e >= 0, th >= 0, th <= exact("1/3"), x >= 0, a >= 1 - th, a - 1 <= 4 * x, a * e <= a - 1 + th,
               example=[a == 1, e == 0, th == 0, x == 0]):
        return show(e <= exact("3/2") * (4 * x + th), using=[(a - exact("2/3")) * e])


@theorem
def e_at_most_three_halves_of_four_x_plus_theta():
    """e <= (3/2)(4 C p^2 + th) and th <= C0 p^3 <= C0 p^2 (0 < p <= 1) give
    e <= (3/2)(4 C + C0) p^2."""
    e, C, C0, p, th = (unknown(n) for n in ("e", "C", "C0", "p", "th"))
    with given(
        p > 0, p <= 1, C >= 0, C0 >= 0, th >= 0, th <= C0 * p**3,
        e <= exact("3/2") * (4 * C * p**2 + th),
        example=[e == 0, C == 0, C0 == 0, p == 1, th == 0],
    ):
        return show(e <= exact("3/2") * (4 * C + C0) * p**2, using=[C0 * p**2 * (1 - p)])


# ============================================================ 5. the new forward hit theorem


@theorem
def osculating_forward_hit_test_at_an_anchor():
    """Not shown here (join N): the forward periapsis hit of the two-clock route, in axis units.

    Under rho(0) = 1, hypothesis (1) of note 89 at D = R(0)/2 with lambda <= 1/1000, and a
    classical solution on [0,7], there is t_m with 0 <= t_m < 7 (t_m <= 6.53 when the spin is
    bounded below, t_m <= 6.81 < 7 when it is small) such that r(t_m) <= 1 - e0 + 157 lambda,
    where e0 = sqrt(1 - |s0|^2) >= 0. Its home is h4-k7-clock-osculating-floor-assembly
    (3*), assembled from its two named clock lemmas clock_one_lifted_eccentricity_angle (C1)
    and clock_two_forced_binet (C2); the independent element-tube route
    (h4-k7-clock-osculating-element-tube) gives the stronger 46 lambda.
    """
    return sorry(
        "N: the osculating two-clock periapsis hit (assembled in "
        "h4-k7-clock-osculating-floor-assembly (3*)): rho(0) = 1, note 89 (1) at D = R(0)/2, "
        "lambda <= 1/1000, a classical solution on [0,7] give t_m in [0,7) with "
        "r(t_m) <= 1 - e0 + 157 lambda, e0 = sqrt(1 - |s0|^2); C2 gives t_m <= 6.53, C1 gives "
        "6.81 < 7, and the independent element-tube route gives the stronger 46 lambda"
    )


@theorem
def periapsis_from_the_hit_test():
    """a rmax >= 1 (the floor at t_m) and rmax <= 1 - e0 + 157 lam give a(1 - e0) >= 1 - th,
    th = 157 a lam."""
    a, rmax, e0, lam, th = (unknown(n) for n in ("a", "rmax", "e0", "lam", "th"))
    with given(a > 0, lam >= 0, th == 157 * a * lam, rmax <= 1 - e0 + 157 * lam, a * rmax >= 1,
               example=[a == 1, rmax == 1, e0 == 0, lam == 0, th == 0]):
        return show(a * (1 - e0) >= 1 - th)


# ============================================================ 6. the assembly


@theorem
def the_reversed_state_meets_the_forward_hypotheses():
    """At t with a past window [t-W,t] in [0,T]: the reversed solution has the same a, e, R,
    gaps, eps; its forward window is the past window of t; (1) holds for it in the -7|w| form."""
    return (
        the_reversed_window_is_the_past_window()
        and the_reversed_state_keeps_the_axis_and_the_eccentricity()
        and hypothesis_one_in_the_size_of_w_form_at_half_the_distance()
        and the_size_of_w_form_gives_both_directions()
    )


@theorem
def the_eccentricity_form_with_the_window_condition():
    """At every t of a safe prefix [0,T] with [t, t+W(t)] or [t-W(t), t] in [0,T]:
    a(1-e) >= 1 - th, a >= 1 - th >= 2/3, th <= C0 p^3, and e <= (3/2)(4 C p^2 + th)
    <= (3/2)(4 C + C0) p^2."""
    return (
        osculating_forward_hit_test_at_an_anchor()
        and periapsis_from_the_hit_test()
        and the_reversed_state_meets_the_forward_hypotheses()
        and a_forward_window_fits_when_t_is_early()
        and a_past_window_fits_when_t_is_late()
        and the_axis_is_at_least_the_periapsis()
        and the_axis_is_at_least_two_thirds()
        and the_periapsis_defect_is_cubic()
        and the_eccentricity_bound_from_the_periapsis()
        and e_at_most_three_halves_of_four_x_plus_theta()
    )


@theorem
def the_form_holds_at_every_time_once_T_reaches_the_window_threshold():
    """With T >= 2 sup W (39.8; 20 once a <= 1.26) every t has a window, so e is bounded at every t."""
    return (
        the_eccentricity_form_with_the_window_condition()
        and every_time_has_a_window_once_T_is_twice_the_window()
        and the_two_window_thresholds_are_39_8_and_20()
        and the_window_is_below_19_9_when_the_axis_is_below_two()
    )


@theorem
def the_form_cannot_be_had_at_a_time_without_a_window():
    """A prefix shorter than one window has no time with a window (the apoapsis counterexample
    is consistent: it has no window, and this leaf draws no eccentricity conclusion there)."""
    return (
        a_prefix_shorter_than_one_window_gives_no_time_a_window()
        and no_window_on_either_side_means_T_minus_W_is_below_t_below_W()
        and the_min_form_alone_misses_the_reversed_side()
    )
