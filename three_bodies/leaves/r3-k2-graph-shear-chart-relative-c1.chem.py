"""Scalar steps of leaf r3-k2-graph-shear-chart-relative-c1 (relative C^1 hypothesis for the shear chart).

Joins by reading, not checked here (listed in the .md file): the mean value theorem, the
inverse function theorem, the chain rule formulas for F and for the inverse chart, and the
definition of the C^1 norm as sup |f| + sup |f_lambda| + sup |f_j|. Checked here: only the
arithmetic of the bounds, with N = ||e1||_C1 + ||e2||_C1 split into the pieces
s0 = sup|e2|, a = sup|e1_l|, b = sup|e1_j|, c = sup|e2_l|, d = sup|e2_j|, s1 = sup|e1|.
"""

from chemlean import *


@theorem
def the_slope_of_r_in_j_is_at_least_ten():
    """|omega0'| >= 11 and |e1_j| <= b <= N <= 1/100 give |r_j| >= 10 (even 10.99)."""
    m0, b, n, rj = (unknown(x) for x in ("m0", "b", "N", "rj"))
    with given(m0 >= 11, b >= 0, b <= n, n <= 1 / 100, rj >= m0 - b):
        return show(rj >= 10) and show(rj >= 1099 / 100)


@theorem
def the_chart_ends_reach_beyond_two():
    """Slope >= 10, half width 2/5, offset |r(7/2)| <= 51/100: r at an end is at least 4 - 0.51 > 2."""
    s, rr = (unknown(x) for x in ("s", "r"))
    with given(s <= 51 / 100, rr >= 10 * (2 / 5) - s):
        return show(rr >= 2)


@theorem
def the_preimage_of_abs_r_at_most_two_is_within_0_251():
    """10 h - s <= r <= 2, s <= 51/100 give h <= 251/1000, and then h + 1/100 < 2/5."""
    s, h, rr = (unknown(x) for x in ("s", "h", "r"))
    with given(h >= 0, s <= 51 / 100, rr >= 10 * h - s, rr <= 2):
        return show(h <= 251 / 1000) and show(h + 1 / 100 < 2 / 5)


@theorem
def the_c0_bound_of_F_is_m_n():
    """|F| <= M s0 + 2 s1, with s0 + s1 <= N and M >= 11, gives |F| <= M N."""
    m, s0, s1, n, f = (unknown(x) for x in ("M", "s0", "s1", "N", "F"))
    with given(m >= 11, s0 >= 0, s1 >= 0, s0 + s1 <= n, f <= m * s0 + 2 * s1):
        return show(f <= m * n)


@theorem
def the_j_partial_of_F_is_at_most_1_001_m_n():
    """M (s0 + d) + a (M + b) + b (2 + d) <= 1.001 M N, for s0+a+b+d <= N <= 1/100, M >= 11.

    The products are named: ms = M s0, md = M d, ma = M a, mb = M b, mn = M N, with
    mn >= ms + ma + mb + md (multiply s0 + a + b + d <= N by M >= 0), ma >= 11 a, mb >= 11 b;
    and a b <= a/100, b d <= b/100 (b, d <= N <= 1/100)."""
    a, b = unknown("a"), unknown("b")
    ms, md, ma, mb, mn, ab, bd = (unknown(x) for x in ("ms", "md", "ma", "mb", "mn", "ab", "bd"))
    with given(
        a >= 0, b >= 0, ms >= 0, md >= 0, mn >= ms + ma + mb + md,
        ma >= 11 * a, mb >= 11 * b, ab >= 0, ab <= a / 100, bd >= 0, bd <= b / 100,
    ):
        return show(ms + md + (ma + ab) + (2 * b + bd) <= 1001 / 1000 * mn)


@theorem
def the_lambda_partial_of_F_is_at_most_1_001_m_n():
    """M c + a (1 + a) + a + b c <= 1.001 M N, for a + b + c <= N <= 1/100, M >= 11.

    Named products as in the j partial: ma = M a, mb = M b, mc = M c, mn = M N."""
    a, c = unknown("a"), unknown("c")
    ma, mb, mc, mn, aa, bc = (unknown(x) for x in ("ma", "mb", "mc", "mn", "aa", "bc"))
    with given(
        a >= 0, c >= 0, mb >= 0, mn >= ma + mb + mc, ma >= 11 * a, mc >= 11 * c,
        aa >= 0, aa <= a / 100, bc >= 0, bc <= c / 100,
    ):
        return show(mc + (a + aa) + a + bc <= 1001 / 1000 * mn)


@theorem
def the_c1_total_of_phi_is_at_most_a_quarter():
    """|phi| + |phi_r| + |phi_l| <= M N (1 + 1.001/10.99 + 1.001 (1 + 0.01/10.99)) <= 2.1 M N <= 1/4 when M N <= 1/12."""
    mn = unknown("MN")
    with given(mn >= 0, mn <= 1 / 12):
        return show(mn * (1 + 1001 / 1000 / (1099 / 100) + 1001 / 1000 * (1 + 1 / 100 / (1099 / 100))) <= 1 / 4)


@theorem
def a_sup_only_hypothesis_does_not_bound_the_derivative():
    """The example omega0 = M j, e2 = s sin(2 pi k l), M = 1000, s = 1e-5, k = 158:
    M s = 0.01 <= 1/12, 2 pi k s = 0.009927 so ||e2||_C1 <= 0.01, but D phi = M (2 pi k s) is about 9.9 > 1/4."""
    ms, slope = unknown("Ms"), unknown("slope")
    with given(ms == 1 / 100, slope >= 99 / 10000):
        return show(1000 * slope >= 99 / 10) and show(ms <= 1 / 12)


@theorem
def the_weighted_sum_is_stronger_than_the_plain_one():
    """M (s0 + N) <= 1/12 gives M N <= 1/12 (s0 >= 0), so the stated coupling implies the one used."""
    m, s0, n = (unknown(x) for x in ("M", "s0", "N"))
    with given(m >= 11, s0 >= 0, n >= 0, m * (s0 + n) <= 1 / 12):
        return show(m * n <= 1 / 12)
