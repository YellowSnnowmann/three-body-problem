"""Scalar checks for the shared join h6-shared-join-33-h-j-band.

The join is the outer-eccentricity band of note 183 section 1, in the domain form given
by r3-k4-cnew-rows section 1.  On the band the outer eccentricity

    e := |A_ecc|,      A_ecc = X f + Y1 g,      e^2 = X^2 + Y1^2,

obeys the fixed window

    0 < d < 1/2,      d <= e <= 1 - d.

Note 183 section 1 states only 0 < |A| < 1 on its compact band; the uniform window is the
eccentricity domain B(d, V) of r3-k4-cnew-rows section 1.  The consumer
h4-k4-cnew-physical-per-circuit-impossible uses the window at section 4 to bound the
Kepler factor (1 - e^2)^(-3/2) and the weight W = 1 + X x + Y1 y = 1 + e cos(theta - theta_0).

This program checks the exact ordered-field consequences of the window, for free d and e:
the window lies in (0, 1) (so it is a sub-band of note 183's 0 < |A| < 1), it has positive
length 1 - 2d, e^2 is bounded below by d^2 > 0 and above by (1 - d)^2, the Kepler base
1 - e^2 is at least d(2 - d) > 0, the weight W = 1 + e t is at least d and at most 2 - d for
every t in [-1, 1], and the two endpoint bases satisfy 0 < d(2 - d) < 1 - d^2.  There is no
sqrt and no analysis: every step is ordered-field arithmetic.  The band itself is the
J-source this leaf introduces; it is not proved.  There is no sorry and no float.
"""

from chemlean import *


@theorem
def the_window_has_positive_length_and_lies_below_one():
    """For 0 < d < 1/2 the two ends of [d, 1-d] satisfy d < 1 - d, and the interval length
    1 - 2d is positive.  The window is nonempty and of fixed positive length."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/4")]):
        return show(d < 1 - d) and show(1 - 2 * d > 0)


@theorem
def the_window_is_a_sub_band_of_note_183():
    """For 0 < d < 1/2 and d <= e <= 1 - d, the eccentricity e obeys 0 < e < 1.  This is
    note 183 section 1's hypothesis 0 < |A| < 1 for A = A_ecc; the uniform window is a
    sub-band of note 183's compact band, not a change of it."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0, d < 1 / 2, e >= d, e <= 1 - d, example=[d == exact("1/4"), e == exact("1/2")]
    ):
        return show(e > 0) and show(e < 1)


@theorem
def the_squared_eccentricity_is_positive_and_bounded():
    """d <= e <= 1 - d with 0 < d gives d^2 <= e^2 <= (1 - d)^2 and e^2 > 0.  In particular
    |A_ecc|^2 = X^2 + Y1^2 is bounded away from zero by d^2, so any division by |A_ecc|^2 is
    bounded by 1/d^2."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0, d < 1 / 2, e >= d, e <= 1 - d, example=[d == exact("1/4"), e == exact("1/2")]
    ):
        return show(d**2 <= e**2) and show(e**2 <= (1 - d) ** 2) and show(e**2 > 0)


@theorem
def the_kepler_base_is_at_least_d_times_two_minus_d():
    """From e <= 1 - d, 1 - e^2 >= 1 - (1 - d)^2 = d(2 - d), and d(2 - d) > 0 because
    0 < d < 1/2 < 2.  Hence the Kepler base 1 - e^2 is positive and bounded away from zero
    uniformly on the window; the ellipse factor (1 - e^2)^(-3/2) is defined there."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0, d < 1 / 2, e >= d, e <= 1 - d, example=[d == exact("1/4"), e == exact("3/4")]
    ):
        return show(1 - e**2 >= 2 * d - d**2) and show(2 * d - d**2 > 0) and show(1 - e**2 > 0)


@theorem
def the_weight_is_between_d_and_two_minus_d():
    """Write W = 1 + e t with t = cos(theta - theta_0), so -1 <= t <= 1.  Then
    1 - e <= W <= 1 + e, and d <= 1 - e <= W <= 1 + e <= 2 - d.  In particular W >= d > 0,
    so the outer radius R = Q/W of note 183 section 2 is regular on the window."""
    d = unknown("d")
    e = unknown("e")
    t = unknown("t")
    W = 1 + e * t
    with given(
        d > 0,
        d < 1 / 2,
        e >= d,
        e <= 1 - d,
        t >= -1,
        t <= 1,
        example=[d == exact("1/4"), e == exact("3/4"), t == exact("1/2")],
    ):
        return (
            show(1 - e <= W)
            and show(1 + e >= W)
            and show(d <= W)
            and show(2 - d >= W)
            and show(W > 0)
        )


@theorem
def the_two_endpoint_bases_are_ordered():
    """The Kepler base at the two ends of the window is 1 - d^2 at e = d and
    1 - (1 - d)^2 = d(2 - d) at e = 1 - d.  For 0 < d < 1/2,

        0 < d(2 - d) < 1 - d^2,

    because (1 - d^2) - d(2 - d) = 1 - 2d > 0.  This is the exact arithmetic behind the
    positive spread of the Kepler period factor on the window; the monotonicity of
    u -> u^(-3/2) that turns it into the spread is the consumer's own elementary step."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/4")]):
        return show(d * (2 - d) > 0) and show(d * (2 - d) < 1 - d**2) and show(1 - d**2 > 0)


@theorem
def the_band_at_an_exact_sample():
    """The exact sample d = 1/4, e = 3/4 at the upper end: d = 1/4 < 1/2, d <= e = 3/4,
    e <= 1 - d = 3/4, e^2 = 9/16, d^2 = 1/16, 1 - e^2 = 7/16, d(2 - d) = 7/16 (equality),
    1 - d^2 = 15/16 > 7/16, and W at t = -1 is 1 - 3/4 = 1/4 = d."""
    d = exact("1/4")
    e = exact("3/4")
    t = exact(-1)
    W = 1 + e * t
    return (
        show(d > 0)
        and show(d < 1 / 2)
        and show(d <= e)
        and show(e <= 1 - d)
        and show(e**2 == exact("9/16"))
        and show(1 - e**2 == exact("7/16"))
        and show(d * (2 - d) == exact("7/16"))
        and show(1 - d**2 == exact("15/16"))
        and show(d == W)
    )
