"""Lemma r2-g10-textbook-interval-newton-crossing: interval Newton at a transversal crossing.

Joins by reading, not checked by this program:
- The mean value theorem (MVT) and the intermediate value theorem (IVT) are textbook facts. Each is
  held as a named sorry. They are not proved from the axioms of the reals here.
- Each algebra step below is for ONE sample point: the unknown s stands for g'(xi) with xi given by
  the MVT. That g(c) = s (c - t*) with s in G'(X) is the MVT join.
- Interval division by a positive interval, c - g(c)/[lo, hi] = [c - g/lo, c - g/hi] for g > 0 (and
  swapped for g < 0), is the textbook rule. It is written out in the md, not proved here.
- Case split on the sign of d = c - t* is done as two proofs (d > 0, d < 0). The case d < 0 is the
  mirror of d > 0 by t -> -t. It is stated in the md and not run here.
- No source was read. Moore, Kearfott, Cloud, Neumaier are recalled, not read.
"""

from chemlean import *

c, ts, lo, hi, w, d, g, s, m, dl = [
    unknown(n) for n in ("c", "ts", "lo", "hi", "w", "d", "g", "s", "m", "dl")
]


@theorem
def mean_value_theorem():
    """g in C^1 on an interval: g(x) - g(y) = g'(xi) (x - y) for some xi between. Textbook."""
    return sorry("mean_value_theorem")


@theorem
def intermediate_value_theorem():
    """g continuous with g(a) < 0 < g(b) has a zero in (a, b). Textbook."""
    return sorry("intermediate_value_theorem")


# --- Part 1: t* lies in N(X). Sample: g(c) = s d, d = c - t*, lo <= s <= hi, lo > 0 --------------
@theorem
def newton_interval_contains_the_zero_right_of_it():
    """d > 0: the low end c - g/lo is at most t*, and the high end c - g/hi is at least t*."""
    with given(lo > 0, s >= lo, s <= hi, d > 0):
        gc = s * d
        t = c - d
        low_end = c - gc / lo
        high_end = c - gc / hi
        return show(low_end <= t) and show(high_end >= t)


@theorem
def newton_interval_contains_the_zero_left_of_it():
    """d < 0 (c left of t*): g(c) = s d < 0, ends are c - g/hi (low) and c - g/lo (high)."""
    with given(lo > 0, s >= lo, s <= hi, d < 0):
        gc = s * d
        t = c - d
        low_end = c - gc / hi
        high_end = c - gc / lo
        return show(low_end <= t) and show(high_end >= t)


# --- Part 2: halving. N(X) cap X lies on one side of the midpoint -------------------------------
@theorem
def intersection_lies_left_of_the_midpoint_when_g_positive():
    """g(c) > 0: every point c - g/s, s > 0, is below c. So N(X) cap X is inside [x1, c]."""
    with given(g > 0, s > 0):
        return show(c - g / s < c)


@theorem
def intersection_lies_right_of_the_midpoint_when_g_negative():
    """g(c) < 0: every point c - g/s, s > 0, is above c. So N(X) cap X is inside [c, x2]."""
    with given(g < 0, s > 0):
        return show(c - g / s > c)


# --- Part 3: the width of N(X) itself -------------------------------------------------------------
@theorem
def width_of_quotient_identity():
    """For g > 0: g/lo - g/hi = g (hi - lo) / (lo hi)."""
    with given(lo > 0, hi > 0):
        return show(g / lo - g / hi == g * (hi - lo) / (lo * hi))


@theorem
def width_of_n_is_at_most_width_of_g_prime_times_w_over_two_lo():
    """0 < g <= hi d and d <= w/2 give g (hi-lo)/(lo hi) <= w (hi-lo) / (2 lo)."""
    with given(lo > 0, hi >= lo, g > 0, g <= hi * d, d >= 0, 2 * d <= w):
        lhs = g * (hi - lo) / (lo * hi)
        rhs = w * (hi - lo) / (2 * lo)
        return show(lhs <= rhs)


@theorem
def quadratic_step_from_lipschitz_enclosure():
    """If hi - lo <= L w (L > 0) and lo >= m > 0 then w (hi-lo)/(2 lo) <= L w^2 / (2 m)."""
    L = unknown("L")
    with given(m > 0, lo >= m, w >= 0, L > 0, hi - lo <= L * w, hi >= lo):
        return show(w * (hi - lo) / (2 * lo) <= L * w**2 / (2 * m))


# --- Part 4: the sharper factor, from min(w/2, d (hi/lo - 1)) -----------------------------------
@theorem
def refined_factor_is_below_one_half():
    """With r = hi/lo >= 1, r (r-1) / (2 (r^2 - r + 1)) < 1/2, since r^2 - r < r^2 - r + 1."""
    r = unknown("r")
    with given(r >= 1):
        return show(r * (r - 1) / (2 * (r**2 - r + 1)) < 1 / 2)


# --- Part 5: crossing time from an enclosure of the function ------------------------------------
@theorem
def small_residual_means_close_to_the_zero():
    """g(t) = s (t - t*) with s >= m > 0 and |g(t)| <= w give |t - t*| <= w / m. Two sides."""
    with given(m > 0, s >= m, dl >= 0, s * dl <= w):
        return show(dl <= w / m)


# --- Part 6: the claims in the task text that are false ----------------------------------------
# 6a. N(X) need not lie inside X. g(t) = t + 9 t^3 (g' = 1 + 27 t^2, g'(0) = 1), X = [-1, 2].
def g_cubic(t):
    return t + 9 * t**3


@theorem
def newton_image_can_leave_x():
    """g = t + 9 t^3, X = [-1, 2], t* = 0, c = 1/2, G'(X) = [1, 109]: N(X) = [-9/8, 31/64]."""
    cc = exact("1/2")
    gc = g_cubic(cc)
    low = cc - gc / 1
    high = cc - gc / 109
    return (
        gc == exact("13/8")
        and low == exact("-9/8")
        and high == exact("1/2") - exact("13/872")
        and low < -1
    )


# 6b. The factor 1 - m/M for N(X) alone is false when M > 3 m (the width of N(X) exceeds w).
@theorem
def width_of_n_alone_can_exceed_width_of_x():
    """X = [0, 2], t* = 0, c = 1, g(1) = 10, G'(X) = [1, 109]: width N(X) = 1080/109 > 2 (1 - 1/109)."""
    gc = g_cubic(1)
    wid = gc / 1 - gc / 109
    return gc == 10 and wid == exact("1080/109") and wid > 2 * (1 - exact("1/109"))


# 6c. First crossing is not implied by transversality at t*. g = (t-1)(t-2)(t-3) on [0, 4].
def g_three(t):
    return (t - 1) * (t - 2) * (t - 3)


@theorem
def local_transversality_does_not_give_first_crossing():
    """g(0) = -6 < 0 < g(4) = 6, g'(3) = 2 > 0, yet g(1) = 0 and 1 < 3. g'(3/2) = -1/4 < 0."""
    h = exact("3/2")
    gp_h = (h - 2) * (h - 3) + (h - 1) * (h - 3) + (h - 1) * (h - 2)
    gp_3 = (3 - 2) * (3 - 3) + (3 - 1) * (3 - 3) + (3 - 1) * (3 - 2)
    return (
        g_three(0) == -6
        and g_three(4) == 6
        and gp_3 == 2
        and g_three(1) == 0
        and gp_h == exact("-1/4")
    )
