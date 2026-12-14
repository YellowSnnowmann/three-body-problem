"""Scalar checks for the shared join h6-shared-join-34-h-j-spread (see the .md beside it).

The join closes once the elementary real-analysis step that the consumer
h4-k4-cnew-physical-per-circuit-impossible uses at section 4 (equation (4.1) and the range bound
below it).  Write

    f(e) = (1 - e^2)^(-3/2),        e in [d, 1 - d],        0 < d < 1/2,

for the eccentricity factor of the advance.  The join says: f is smooth and strictly increasing
on the band; its endpoint values differ by

    c(d) = f(1-d) - f(d) = (1 - (1-d)^2)^(-3/2) - (1 - d^2)^(-3/2) > 0,

of order d^(-3/2) as d -> 0; and with the consumer's explicit advance

    A = (2 pi/(p^3 sqrt K)) f(e) (1 + eps),        |eps| bounded uniformly on the band,

the range of A over the band is (2 pi/(p^3 sqrt K)) c(d) (1 + O(eps)) = Theta(p^-3).

The task statement writes the two endpoint terms of c(d) in the opposite order, which is negative
for 0 < d < 1/2; the positive difference is the one the claim ("endpoint values differ by c(d) > 0")
and the consumer use.  Section 0 of the .md records the correction.  Nothing below is weakened: the
magnitude |c(d)| and every consequence are the same.

This program checks only finite exact algebra, with no float and no analysis:

  * the squared endpoints are ordered: (1 - d^2) - (2d - d^2) = 1 - 2d > 0;
  * the endpoint difference is positive: with 0 < v < u, 1/v^3 - 1/u^3 > 0;
  * the two-sided range bound: a relative error delta in the two endpoint values moves the
    spread C (fmax - fmin) by at most C delta (fmax + fmin);
  * when 2 delta fmax <= (fmax - fmin)/2 the spread is at least half, and at most three halves,
    of the leading spread;
  * the consumer's hand-off: p^3 (2 PI) <= c0 with PI > 3 gives c0/p^3 >= PI.

The monotonicity f' > 0 and c(d) = Theta(d^(-3/2)) are the hand proof in the .md; chemlean
cannot differentiate or compare real powers.  There is no sorry and no float.
"""

from chemlean import *

# ---------------------------------------------- the endpoint difference is positive


@theorem
def the_squared_endpoints_are_ordered():
    """With 0 < d < 1/2, the squared endpoint factors are ordered: (1 - d^2) - (2d - d^2) = 1 - 2d
    > 0.  Here u^2 = 1 - d^2 and v^2 = 2d - d^2 are the squares of the two endpoint factors
    f(d) = u^-3 and f(1-d) = v^-3, since 1 - (1-d)^2 = 2d - d^2."""
    d = unknown("d")
    with given(d > 0, d < exact("1/2")):
        return show((1 - d**2) - (2 * d - d**2) > 0)


@theorem
def the_endpoint_difference_is_positive():
    """For 0 < v < u, the endpoint difference 1/v^3 - 1/u^3 is positive.  This is c(d) with
    u = sqrt(1-d^2) and v = sqrt(1-(1-d)^2): the previous theorem gives u > v > 0, and v^3 < u^3
    with both positive gives 1/v^3 > 1/u^3.  The task displays the difference in the opposite
    order, which is negative; the magnitude is this positive quantity."""
    u, v = unknown("u"), unknown("v")
    with given(u > v, v > 0, u > 0):
        return show(1 / v**3 - 1 / u**3 > 0)


# ---------------------------------------------------------------- the spread of the factor


@theorem
def the_relative_error_moves_the_spread_by_the_endpoint_sum():
    """Let fmin = f(d) > 0, fmax = f(1-d) > fmin, and let the two endpoint values of the advance be
    Ahi = C fmax (1 + e1), Alo = C fmin (1 + e2) with |e1|, |e2| <= delta.  Then the difference
    Ahi - Alo differs from the leading spread C (fmax - fmin) by at most C delta (fmax + fmin).
    This is the exact two-sided bound of the .md, with C = 2 pi/(p^3 sqrt K)."""
    C, fmax, fmin = unknown("C"), unknown("fmax"), unknown("fmin")
    delta, e1, e2 = unknown("delta"), unknown("e1"), unknown("e2")
    with given(
        C > 0,
        fmin > 0,
        fmax > fmin,
        delta >= 0,
        -delta <= e1,
        e1 <= delta,
        -delta <= e2,
        e2 <= delta,
    ):
        hi = C * fmax * (1 + e1) - C * fmin * (1 + e2)
        mid = C * (fmax - fmin)
        err = C * delta * (fmax + fmin)
        return show(hi <= mid + err) and show(hi >= mid - err)


@theorem
def a_small_relative_error_leaves_half_the_leading_spread():
    """With the same notation and 2 delta fmax <= (fmax - fmin)/2, the worst-case difference
    C fmax (1 - delta) - C fmin (1 + delta) is at least C (fmax - fmin)/2.  This is the quantified
    (1 - o(1)) step of the .md with delta = E p^2 (or any delta = o(1))."""
    C, fmax, fmin = unknown("C"), unknown("fmax"), unknown("fmin")
    delta = unknown("delta")
    with given(
        C > 0,
        fmin > 0,
        fmax > fmin,
        delta >= 0,
        2 * delta * fmax <= (fmax - fmin) / 2,
    ):
        hi = C * fmax * (1 - delta)
        lo = C * fmin * (1 + delta)
        return show(hi - lo >= C * (fmax - fmin) / 2)


@theorem
def a_small_relative_error_leaves_the_spread_below_three_halves():
    """The matching upper half: under the same hypothesis, the worst-case difference
    C fmax (1 + delta) - C fmin (1 - delta) is at most (3/2) C (fmax - fmin).  So the spread is
    Theta(p^-3) with constants 1/2 and 3/2 times the leading term."""
    C, fmax, fmin = unknown("C"), unknown("fmax"), unknown("fmin")
    delta = unknown("delta")
    with given(
        C > 0,
        fmin > 0,
        fmax > fmin,
        delta >= 0,
        2 * delta * fmax <= (fmax - fmin) / 2,
    ):
        hi = C * fmax * (1 + delta)
        lo = C * fmin * (1 - delta)
        return show(hi - lo <= 3 * C * (fmax - fmin) / 2)


@theorem
def a_spread_at_least_two_pi_on_the_p_cube_scale_exceeds_pi():
    """The consumer's hand-off.  If a spread is at least c0/p^3 with c0 > 0 and p^3 (2 PI) <= c0
    for PI > 3, then the spread is at least 2 PI > PI.  This is the arithmetic the consumer's
    program checks; it is repeated here so the shared join supplies it once."""
    c0, p = unknown("c0"), unknown("p")
    PI = unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return show(c0 / p**3 > PI)
