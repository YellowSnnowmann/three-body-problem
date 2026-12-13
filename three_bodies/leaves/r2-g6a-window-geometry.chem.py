"""Scalar steps of r2-g6a-window-geometry (see the markdown beside it).

Joins by reading, which no program here checks:
  (1) h12 part (ii): a95 <= 1 + 4 x with x = C p^2, so a95 <= 2 once x <= 1/4 (h12, read).
  (2) The window of note 89 is 7 axis units, that is 7 a95(t0)^(3/2) note-95 time units, with a95
      taken at the anchor t0 (note 89 section 1 and r2-g6a-units-dictionary section 4, both read).
  (3) Hypothesis (1) of note 89 (read): R0 + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2 D^2),
      lambda = 2 gamma/D^3 <= .001, in axis units at the anchor.
  (4) Item 1 of r2-g6a-bootstrap (read, proved there): |rho89 - 1| < 15 lambda on the window.
  (5) The calculus steps (time reversal maps solutions to solutions; the last feasible anchor
      exists by continuity) are hand proofs in the markdown. They are the named sorries below.
No float is used. Every number is an exact rational.
"""

from chemlean import *

# ---------------------------------------------------------------- the length of a window


@theorem
def seven_axis_units_are_below_19_9():
    """With a^3 <= 8 (a <= 2) and W^2 = 49 a^3, W = 7 a^(3/2), we get W < 19.9 (392 < 396.01)."""
    a3, W = unknown("a3"), unknown("W")
    with given(a3 > 0, a3 <= 8, W >= 0, W**2 == 49 * a3):
        return show(W < exact("199/10"), using=[W - exact("199/10")])


@theorem
def seven_times_two_to_the_three_halves_is_close_to_19_8():
    """7 * 2^(3/2) = sqrt(392) lies between 19.79 and 19.9.

    Stated for every W >= 0 with 392 <= W^2 <= 393, which contains sqrt(392); the prover needs a
    rational case, and sqrt(392) is not rational.
    """
    W = unknown("W")
    with given(W >= 0, W**2 >= 392, W**2 <= 393, example=[W == exact("198/10")]):
        return show(W < exact("199/10")) and show(W > exact("1979/100"))


@theorem
def a_at_most_1_26_when_four_c_p_squared_is_small():
    """h12 (ii): a <= 1 + 4 x. If x <= 13/200 then a <= 1.26."""
    a, x = unknown("a"), unknown("x")
    with given(x >= 0, x <= exact("13/200"), a <= 1 + 4 * x):
        return show(a <= exact("63/50"))


@theorem
def the_window_is_below_ten_when_a_is_at_most_1_26():
    """a <= 1.26 gives a^3 <= 2.000376, so W^2 = 49 a^3 <= 98.02 < 100 and W < 10."""
    a, W = unknown("a"), unknown("W")
    with given(a > 0, a <= exact("63/50"), W >= 0, W**2 == 49 * a**3, example=[a == 1, W == 7]):
        return show(W < 10, using=[W - 10, exact("63/50") - a])


# ---------------------------------------------------------------- route A: two-sided windows


@theorem
def a_point_early_in_the_prefix_has_a_future_window():
    """t <= T - W and t >= 0 give [t, t+W] inside [0, T]."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(W > 0, t <= T - W, t >= 0):
        return show(t + W <= T) and show(t >= 0)


@theorem
def the_threshold_is_twice_the_window():
    """T >= 2W and t > T - W (no future window) give t > W, so [t - W, t] lies in [0, T]."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(T >= 2 * W, W > 0, t > T - W):
        return show(t > W)


@theorem
def forty_is_at_least_twice_the_crude_window():
    """2 * 19.9 = 39.8 <= 40."""
    return 2 * exact("199/10") <= 40


@theorem
def twenty_is_at_least_twice_the_window_for_a_near_one():
    """With a <= 1.26, W < 10, so 2W < 20: route A already works with tau1 = 20."""
    W = unknown("W")
    with given(W >= 0, W < 10):
        return show(2 * W < 20)


@theorem
def tau_one_equal_to_twenty_fails_for_route_a_with_the_crude_window():
    """T = 20, mid point t = 10, window W > 10: neither [10, 10+W] nor [10-W, 10] fits in [0, 20]."""
    W = unknown("W")
    with given(W > 10):
        return show(10 + W > 20) and show(10 - W < 0)


# ---------------------------------------------------------------- the reversal, componentwise


@theorem
def time_reversal_keeps_the_inner_scalars():
    """(q, u) -> (q, -u): s -> -s, b = u x s - q/r unchanged, |u|^2 unchanged; w = Y.V/R -> -w.

    Written in components; r and R are positive names with r^2 = q.q and R^2 = Y.Y.
    """
    q1, q2, q3 = unknown("q1"), unknown("q2"), unknown("q3")
    u1, u2, u3 = unknown("u1"), unknown("u2"), unknown("u3")
    Y1, Y2, Y3 = unknown("Y1"), unknown("Y2"), unknown("Y3")
    V1, V2, V3 = unknown("V1"), unknown("V2"), unknown("V3")
    r, R = unknown("r"), unknown("R")

    def cross(x, y):
        return (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0])

    q = (q1, q2, q3)
    u = (u1, u2, u3)
    mu = (-u1, -u2, -u3)
    s = cross(q, u)
    s_rev = cross(q, mu)
    us = cross(u, s)
    us_rev = cross(mu, s_rev)
    case = [q1 == 1, q2 == 0, q3 == 0, u1 == 0, u2 == 1, u3 == 0, Y1 == 3, Y2 == 0, Y3 == 4]
    case += [V1 == 0, V2 == 0, V3 == 1, r == 1, R == 5]
    with given(
        r > 0,
        R > 0,
        r**2 == q1**2 + q2**2 + q3**2,
        R**2 == Y1**2 + Y2**2 + Y3**2,
        example=case,
    ):
        spin_flips = all(show(s_rev[i] == -s[i]) for i in range(3))
        lenz_kept = all(show(us_rev[i] - q[i] / r == us[i] - q[i] / r) for i in range(3))
        energy_kept = show(
            (mu[0] ** 2 + mu[1] ** 2 + mu[2] ** 2) / 2 - 1 / r
            == (u1**2 + u2**2 + u3**2) / 2 - 1 / r
        )
        radial_flips = show(
            (Y1 * (-V1) + Y2 * (-V2) + Y3 * (-V3)) / R == -((Y1 * V1 + Y2 * V2 + Y3 * V3) / R)
        )
        return spin_flips and lenz_kept and energy_kept and radial_flips


@theorem
def reversed_curves_solve_the_same_equations():
    """Hand proof in the markdown (Step 3): if x(tau) solves x'' = F(x), so does x(t0 - tau)."""
    return sorry(
        "time reversibility: x~(tau) = x(t0 - tau) has x~'' = x''(t0 - tau) = F(x~); chain rule,"
        " a hand proof in the markdown"
    )


# ---------------------------------------------------------------- hypothesis (1) under reversal


@theorem
def hypothesis_one_with_the_size_of_w_covers_both_sides():
    """If R0 - 7|w| - 2.04 c > D + G, then (1) holds with min(0, w) and with min(0, -w).

    G stands for 49 (1 + gamma)/(2 D^2); aw is any bound with aw >= w and aw >= -w.
    """
    R0, w, c, D, G, aw = (unknown(n) for n in ("R0", "w", "c", "D", "G", "aw"))
    gap = exact("204/100") * c
    with given(aw >= w, aw >= -w, R0 - 7 * aw - gap > D + G):
        return show(R0 + 7 * min(0, w) - gap > D + G) and show(R0 + 7 * min(0, -w) - gap > D + G)


@theorem
def hypothesis_one_alone_does_not_cover_the_reversed_side():
    """A state where (1) holds but (1) with w0 -> -w0 fails.

    gamma = 1, c = 1/2, D = 20 (so lambda = 2/8000 <= .001), R0 = 22, w0 = 1.
    Forward: 22 - 1.02 = 20.98 > 20 + 98/800 = 20.1225. Reversed: 22 - 7 - 1.02 = 13.98, not > 20.1225.
    """
    gamma, c, D, R0, w0 = exact("1"), exact("1/2"), exact("20"), exact("22"), exact("1")
    rhs = D + 49 * (1 + gamma) / (2 * D**2)
    lam = 2 * gamma / D**3
    forward = R0 + 7 * min(exact("0"), w0) - exact("204/100") * c
    backward = R0 + 7 * min(exact("0"), -w0) - exact("204/100") * c
    return lam <= exact("1/1000") and forward > rhs and not (backward > rhs)


# ---------------------------------------------------------------- route B: forward windows only


@theorem
def the_last_feasible_anchor_covers_every_time():
    """Hand proof in the markdown (Step 5): with g(s) = s + W(s) continuous and g(0) <= T, every
    t in [0, T] lies in [t0, g(t0)] for some t0 in [0, t] with g(t0) <= T."""
    return sorry(
        "last feasible anchor: S = {s in [0,t] : g(s) <= T} is closed and contains 0; at t0 = max S"
        " either t0 = t, or g(t0) = T by continuity; a hand proof in the markdown"
    )


@theorem
def the_anchor_window_ends_inside_the_prefix_and_reaches_t():
    """The scalar part of Step 5: g(t0) = T and t0 <= t <= T give t0 <= t <= t0 + W(t0) = T."""
    t, t0, T, W = unknown("t"), unknown("t0"), unknown("T"), unknown("W")
    with given(t0 >= 0, t0 <= t, t <= T, t0 + W == T):
        return show(t <= t0 + W) and show(t0 + W <= T)


@theorem
def the_first_anchor_fits_when_t_is_at_least_19_9():
    """g(0) = W(0) < 19.9 <= T, so 0 is a feasible anchor once T >= 19.9 (in particular T >= 20)."""
    W0, T = unknown("W0"), unknown("T")
    with given(W0 >= 0, W0 < exact("199/10"), T >= 20):
        return show(W0 <= T)


@theorem
def the_inner_energy_floor_passes_along_the_window():
    """eps(t) = eps(t0) rho89(t), with eps(t0) >= -1/2 - x, rho89 <= 1 + 15 lambda (bootstrap item 1).

    Then eps(t) >= -1/2 - x - 15 lambda, when 0 <= x <= 1/2.
    """
    e0, rho, x, lam, e = (unknown(n) for n in ("e0", "rho", "x", "lam", "e"))
    with given(
        e0 < 0,
        e0 >= -exact("1/2") - x,
        x >= 0,
        x <= exact("1/2"),
        lam >= 0,
        rho >= 0,
        rho <= 1 + 15 * lam,
        e == e0 * rho,
    ):
        return show(e >= -exact("1/2") - x - 15 * lam)


@theorem
def a_tide_of_order_p_cubed_is_of_order_p_squared():
    """lambda <= k p^3 with 0 < p <= 1 and k >= 0 gives 15 lambda <= 15 k p^2."""
    lam, k, p = unknown("lam"), unknown("k"), unknown("p")
    with given(p > 0, p <= 1, k >= 0, lam <= k * p**3):
        return show(15 * lam <= 15 * k * p**2)


@theorem
def every_time_of_a_prefix_of_twenty_has_a_forward_window():
    """Route B: tau1 = 20 suffices. The two named sorries are hand proofs in the markdown."""
    return (
        seven_axis_units_are_below_19_9()
        and the_first_anchor_fits_when_t_is_at_least_19_9()
        and the_last_feasible_anchor_covers_every_time()
        and the_anchor_window_ends_inside_the_prefix_and_reaches_t()
        and the_inner_energy_floor_passes_along_the_window()
        and a_tide_of_order_p_cubed_is_of_order_p_squared()
    )


@theorem
def every_time_of_a_prefix_of_forty_has_a_one_sided_window():
    """Route A, the statement of the task: T >= 40 gives a window on one side of each t."""
    return (
        seven_axis_units_are_below_19_9()
        and forty_is_at_least_twice_the_crude_window()
        and a_point_early_in_the_prefix_has_a_future_window()
        and the_threshold_is_twice_the_window()
        and time_reversal_keeps_the_inner_scalars()
        and reversed_curves_solve_the_same_equations()
        and hypothesis_one_with_the_size_of_w_covers_both_sides()
    )
