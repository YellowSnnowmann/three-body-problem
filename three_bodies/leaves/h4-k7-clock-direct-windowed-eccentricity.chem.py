"""h4-k7-clock-direct-windowed-eccentricity: scalar checks for the windowed eccentricity form.

The proof is in the markdown beside this file.  This program checks the scalar and algebraic glue
only:

  * the time-reversal conservation identities in coordinates (the angular momentum flips sign and
    the eccentricity vector is kept when both q and u flip, i.e. when the velocity is reversed);
  * the two-sided hypothesis-(1) form in the size of w (the -7|w| shape gives both the forward and
    the backward sign);
  * the periapsis-to-eccentricity arithmetic (a >= 1 - theta, a >= 2/3, e <= (3/2)(4 C p^2 + theta),
    theta <= C0 p^3), and the final quadratic form e <= (3/2)(4 C + C0) p^2;
  * the window coverage: the exact no-window region (T - W(t), W(t)), the fact that T >= 2 sup W
    gives every time a window, and the two thresholds 39.8 and 20.

The one analytic input is the ANCHOR THEOREM, the forward hit test at an anchor whose forward window
lies in the safe prefix: at the anchor, a (1 - e) >= 1 - theta.  It enters the assembly below as a
`given`; it is a join by reading (note 89 sections 2 to 4, r2-g6a-hit-test-contrapositive, and
the direct first-exit bootstrap of h4-k7-clock-direct-first-exit), it is NOT proved here, and it is
named
in the markdown.  There is no `sorry` in this file and `--sorries` is empty; chemlean has no
derivative and no integral, so the program cannot carry the time reversal or the anchor theorem.

No float is used anywhere.  Every number is exact.
"""

from chemlean import *

C_204 = exact("204/100")
W_HI = exact("199/10")  # 19.9
TWO_W_HI = exact("398/10")  # 39.8
A_126 = exact("126/100")


# ---------------------------------------------------------------- time reversal in coordinates
# Under reversal (q, u, Y, V) -> (q, -u, Y, -V).  The pair angular momentum s = q x u flips sign
# and the eccentricity vector b = u x s - q / r is kept, so |s| and e = |b| are kept.  The forces
# of Newton's law depend on positions only, so the reversed curve is again a solution: that step is
# the hand proof in the markdown, section 2, and is not a program step.


@theorem
def cross_product_of_double_negation():
    """(-u) x (-s) = u x s in coordinates, so b = u x s - q/r is kept when u and s both flip."""
    ux, uy, uz, sx, sy, sz = (unknown(n) for n in ("ux", "uy", "uz", "sx", "sy", "sz"))
    with given(example=[ux == 1, uy == 0, uz == 0, sx == 0, sy == 1, sz == 0]):
        return (
            show((-uy) * (-sz) - (-uz) * (-sy) == uy * sz - uz * sy)
            and show((-uz) * (-sx) - (-ux) * (-sz) == uz * sx - ux * sz)
            and show((-ux) * (-sy) - (-uy) * (-sx) == ux * sy - uy * sx)
        )


@theorem
def the_angular_momentum_is_kept_in_length_under_reversal():
    """s = q x u; with u -> -u the components all flip sign, so |s|^2 is kept."""
    qx, qy, qz, ux, uy, uz = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz"))
    sx, sy, sz = qy * uz - qz * uy, qz * ux - qx * uz, qx * uy - qy * ux
    with given(example=[qx == 1, qy == 0, qz == 0, ux == 0, uy == 1, uz == 0]):
        return show(
            (qy * (-uz) - qz * (-uy)) ** 2
            + (qz * (-ux) - qx * (-uz)) ** 2
            + (qx * (-uy) - qy * (-ux)) ** 2
            == sx * sx + sy * sy + sz * sz
        )


@theorem
def the_speed_squared_is_kept_under_reversal():
    """|(-u)|^2 = |u|^2, so eps = |u|^2/2 - 1/r and a = -1/(2 eps) are kept."""
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    with given(example=[ux == 1, uy == 0, uz == 0]):
        return show(ux * ux + uy * uy + uz * uz == (-ux) * (-ux) + (-uy) * (-uy) + (-uz) * (-uz))


@theorem
def the_radial_velocity_flips_sign_under_reversal():
    """w = Y.V/R; with V -> -V, w -> -w.  Written as (Y.(-V)) = -(Y.V)."""
    Y1, Y2, V1, V2 = (unknown(n) for n in ("Y1", "Y2", "V1", "V2"))
    with given(example=[Y1 == 1, Y2 == 0, V1 == 0, V2 == 1]):
        return show(Y1 * (-V1) + Y2 * (-V2) == -(Y1 * V1 + Y2 * V2))


# ---------------------------------------------------------------- hypothesis (1) in the -7|w| form
# The anchor theorem's window runs in one direction.  For the past window we run the reversed
# solution, which has w0 replaced by -w0.  The min(0, w0) form of (1) does NOT cover the reversed
# side; the -7|w| form does, because 7 min(0, +-w0) >= -7 aw for every aw >= |w0|.


@theorem
def the_size_of_w_form_gives_both_directions():
    """If R0 - 7 aw - 2.04 c > D + G with aw >= w and aw >= -w, then (1) holds for w0 = w and -w."""
    R0, w, c, D, G, aw = (unknown(n) for n in ("R0", "w", "c", "D", "G", "aw"))
    gap = C_204 * c
    with given(
        aw >= w,
        aw >= -w,
        R0 - 7 * aw - gap > D + G,
        example=[R0 == 100, w == 1, c == 1, D == 10, G == 1, aw == 1],
    ):
        return show(R0 + 7 * min(0, w) - gap > D + G) and show(R0 + 7 * min(0, -w) - gap > D + G)


@theorem
def the_min_form_does_not_cover_the_reversed_side():
    """Exact witness: gamma = 1, c = 1/2, D = 20, R0 = 22, w0 = 1.  (1) reads 20.98 > 20.1225
    (true), while the reversed (1) reads 13.98, not > 20.1225.  So min(0, w0) is not enough."""
    c = exact("1/2")
    D = exact("20")
    R0 = exact("22")
    w0 = exact("1")
    G = 49 * (1 + 1) / (2 * D**2)  # 98/(2*400) = 0.1225
    forward = R0 + 7 * min(0, w0) - C_204 * c > D + G
    reversed = R0 + 7 * min(0, -w0) - C_204 * c > D + G
    return forward and not reversed


# ---------------------------------------------------------------- from the periapsis to e
# These are the arithmetic steps of the markdown, section 4.  The anchor theorem supplies
# a(1-e) >= 1 - theta at the anchor; everything below is exact real arithmetic.


@theorem
def the_axis_is_at_least_the_periapsis():
    """a > 0, e >= 0 and a(1-e) >= 1 - theta give a >= 1 - theta.  Only e >= 0 is used."""
    a, e, th = unknown("a"), unknown("e"), unknown("th")
    with given(a > 0, e >= 0, a * (1 - e) >= 1 - th, example=[a == 1, e == 0, th == 0]):
        return show(a >= 1 - th, using=[a * e])


@theorem
def the_axis_is_at_least_two_thirds():
    """a >= 1 - theta and theta <= 1/3 give a >= 2/3."""
    a, th = unknown("a"), unknown("th")
    with given(a >= 1 - th, th <= exact("1/3"), example=[a == 1, th == 0]):
        return show(a >= exact("2/3"))


@theorem
def the_eccentricity_bound_from_the_periapsis():
    """a e <= a - 1 + th, a >= 1 - th, th <= 1/3, a - 1 <= 4 x, e >= 0 give e <= (3/2)(4 x + th)."""
    a, e, th, x = (unknown(n) for n in ("a", "e", "th", "x"))
    with given(
        e >= 0,
        th >= 0,
        th <= exact("1/3"),
        x >= 0,
        a >= 1 - th,
        a - 1 <= 4 * x,
        a * e <= a - 1 + th,
        example=[a == 1, e == 0, th == 0, x == 0],
    ):
        return show(e <= exact("3/2") * (4 * x + th), using=[(a - exact("2/3")) * e])


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a4, a4 <= 16 and 2 p R >= c1 > 0 give th c1^3 <= 321536 g p^3, that is
    th <= C0 p^3 with C0 = 321536 g / c1^3."""
    th, R, g, a4, p, c1 = (unknown(n) for n in ("th", "R", "g", "a4", "p", "c1"))
    with given(
        g > 0,
        a4 > 0,
        a4 <= 16,
        R > 0,
        p > 0,
        c1 > 0,
        2 * p * R >= c1,
        th >= 0,
        th * R**3 == 2512 * g * a4,
        example=[th == 2512, R == 1, g == 1, a4 == 1, p == exact("1/2"), c1 == 1],
    ):
        return show(
            th * c1**3 <= 321536 * g * p**3,
            using=[th * ((2 * p * R) ** 3 - c1**3), 20096 * g * p**3 * (16 - a4)],
        )


@theorem
def the_distance_to_the_third_body_is_half_the_scale():
    """m = c1/p >= 4 C1 and R >= m - 2 C1 give R >= m/2, that is 2 p R >= c1 (m = c1/p)."""
    m, C1, R = unknown("m"), unknown("C1"), unknown("R")
    with given(C1 > 0, m >= 4 * C1, m - 2 * C1 <= R, example=[m == 4, C1 == 1, R == 3]):
        return show(m / 2 <= R)


@theorem
def e_at_most_three_halves_of_four_x_plus_theta_with_the_theta_cubic():
    """e <= (3/2)(4 x + th) and th <= C0 p^3 <= C0 p^2 (p <= 1), x = C p^2 give
    e <= (3/2)(4 C + C0) p^2."""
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


# ---------------------------------------------------------------- the window coverage
# W(t) = 7 a(t)^(3/2).  The no-window region is { t : T - W(t) < t < W(t) }; with W fixed it is the
# open interval (T - W, W), empty iff T >= 2 W.  With sup W < 19.9 this gives T >= 39.8; with
# a <= 1.26 (that is C p^2 <= 13/200) sup W < 10, giving T >= 20.


@theorem
def the_window_is_below_19_9():
    """W >= 0, W^2 = 49 a^3, 0 < a <= 2 give W < 199/10.  (49 * 8 = 392 < 396.01 = (199/10)^2.)"""
    W, a = unknown("W"), unknown("a")
    with given(W >= 0, a > 0, a <= 2, 49 * a * a * a == W * W, example=[W == 7, a == 1]):
        return show(
            W < W_HI,
            using=[(2 - a) * a * a, (2 - a) * a, (2 - a), (W - W_HI) * (W + W_HI)],
        )


@theorem
def the_window_is_below_10_when_the_axis_is_at_most_1_26():
    """W >= 0, W^2 = 49 a^3, 0 < a <= 126/100 give W < 10.  (49 * (126/100)^3 = 98.0184 < 100.)"""
    W, a = unknown("W"), unknown("a")
    with given(W >= 0, a > 0, a <= A_126, 49 * a * a * a == W * W, example=[W == 7, a == 1]):
        return show(
            W < 10,
            using=[
                (A_126 - a) * a * a,
                (A_126 - a) * a,
                (A_126 - a),
                (W - 10) * (W + 10),
            ],
        )


@theorem
def the_two_window_thresholds_are_39_8_and_20():
    """W2 < 199/10 gives 2 W2 < 39.8; W1 < 10 gives 2 W1 < 20."""
    W2, W1 = unknown("W2"), unknown("W1")
    with given(W2 > 0, W2 < W_HI, W1 > 0, W1 < 10, example=[W2 == 7, W1 == 7]):
        return show(2 * W2 < TWO_W_HI) and show(2 * W1 < 20)


@theorem
def a_time_without_a_window_lies_strictly_between_T_minus_W_and_W():
    """The window of t is [t, t+W] or [t-W, t].  Neither lies in [0,T] iff T - W < t < W."""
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
    """T >= 2 W and t > T - W (no forward window) give t > W, so [t-W, t] fits: a window on the
    past side.  Together with the early case, every t in [0,T] has a window when T >= 2 W."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, T >= 2 * W, t > T - W, example=[W == 7, T == 14, t == 8]):
        return show(t > W)


@theorem
def a_prefix_shorter_than_one_window_gives_no_time_a_window():
    """T < W and 0 <= t <= T: t > T - W and t < W, so t has no window on either side."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, T < W, t >= 0, t <= T, example=[W == 7, T == 2, t == 1]):
        return show(t > T - W) and show(t < W)


# ---------------------------------------------------------------- the assembly, given the anchor
# The anchor theorem is the one external input (join).  Its conclusion at a forward-safe window is
# the `given` below; every other line is shown here.


@theorem
def the_eccentricity_form_from_the_anchor_theorem():
    """Given the anchor conclusion a(1-e) >= 1 - th at a forward-safe window, h12 (ii) as
    a <= 1 + 4 C p^2 (so a - 1 <= 4 x with x = C p^2), the cubic periapsis defect th <= C0 p^3
    (proved in `the_periapsis_defect_is_cubic_in_p` with C0 = 321536 g / c1^3), p <= 1,
    C p^2 <= 1/4 and C0 p^3 <= 1/3, the conclusions are a >= 1 - th >= 2/3, and
    e <= (3/2)(4 C p^2 + th) <= (3/2)(4 C + C0) p^2."""
    a, e, th, x, p, C, C0 = (unknown(n) for n in ("a", "e", "th", "x", "p", "C", "C0"))
    with given(
        # the anchor theorem's conclusion at the anchor (the one join)
        a > 0,
        e >= 0,
        a * (1 - e) >= 1 - th,
        # h12 (ii): a <= 1 + 4 C p^2, and the smallness conditions of the task
        x == C * p**2,
        x >= 0,
        x <= exact("1/4"),
        a - 1 <= 4 * x,
        p > 0,
        p <= 1,
        C >= 0,
        C0 >= 0,
        # the cubic periapsis defect, th <= C0 p^3 (its own theorem below), and C0 p^3 <= 1/3
        th >= 0,
        th <= C0 * p**3,
        C0 * p**3 <= exact("1/3"),
        example=[a == 1, e == 0, th == 0, x == 0, p == exact("1/2"), C == 0, C0 == 0],
    ):
        return (
            show(a >= 1 - th, using=[a * e])
            and show(a >= exact("2/3"), using=[a * e, C0 * p**3 - th, exact("1/3") - C0 * p**3])
            and show(e <= exact("3/2") * (4 * x + th), using=[(a - exact("2/3")) * e])
            and show(e <= exact("3/2") * (4 * C + C0) * p**2, using=[C0 * p**2 * (1 - p)])
        )


# Prints:
#
#     h4-k7-clock-direct-windowed-eccentricity: scalar windowed-eccentricity checks pass
#
@main
def main():
    print("h4-k7-clock-direct-windowed-eccentricity: scalar windowed-eccentricity checks pass")
