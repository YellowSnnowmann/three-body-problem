"""Scalar checks for the shared join h-j-band, third independent attempt (h7-shared-3).

The join is the outer-eccentricity band stated in note 183 section 1 and given its precise
domain form in r3-k4-cnew-rows section 1.  The outer eccentricity is

    e := |A_ecc|,      A_ecc = X f + Y1 g,      e^2 = X^2 + Y1^2,

and the band B(d) is the sub-band of note 183's compact band on which

    0 < d < 1/2,      d <= e <= 1 - d.

The consumer h4-k4-cnew-physical-per-circuit-impossible (section 4) uses, for this window:

  * W = 1 + e cos(theta - theta_0) = 1 + X x + Y1 y is positive, so R = Q/W is regular;
  * the Kepler base 1 - e^2 is positive and bounded below by d(2 - d), so the factor
    (1 - e^2)^(-3/2) is defined and bounded on the window;
  * the two endpoint bases are strictly ordered, d(2 - d) < 1 - d^2, which after the
    monotonicity of u -> u^(-3/2) (join h-j-spread) gives the positive spread c(d).

This program proves those exact ordered-field consequences for free reals d, e, t.  It does
not prove the window itself: the window is the eccentricity parameter range of the domain
B(d, V), a definition of the band, not a dynamical attainment theorem.  No sqrt is used, and
e^2 is the primitive object.  There is no sorry, no float, and no analysis base.
"""

from chemlean import *


@theorem
def the_window_is_a_nonempty_fixed_interval_inside_the_unit_interval():
    """For 0 < d < 1/2 the interval [d, 1-d] is nonempty, has positive length 1 - 2d, and
    lies in (0, 1).  For every e in the window, 0 < e < 1.  So the window is a genuine
    sub-band of note 183 section 1's pointwise hypothesis 0 < |A| < 1, and it does not
    collapse to a point."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0, d < 1 / 2, e >= d, e <= 1 - d, example=[d == exact("1/4"), e == exact("1/2")]
    ):
        return show(d < 1 - d) and show(1 - 2 * d > 0) and show(e > 0) and show(e < 1)


@theorem
def the_squared_eccentricity_is_bounded_away_from_zero():
    """Squaring the window is monotone on the non-negative side: d <= e <= 1 - d and
    0 < d < 1/2 give d^2 <= e^2 <= (1 - d)^2, and also e^2 < 1.  In particular
    |A_ecc|^2 = X^2 + Y1^2 >= d^2 > 0, so every division by |A_ecc|^2 (row 3 of
    r3-k4-cnew-rows) is bounded by 1/d^2 uniformly on the window."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0, d < 1 / 2, e >= d, e <= 1 - d, example=[d == exact("1/4"), e == exact("1/2")]
    ):
        return (
            show(d**2 <= e**2) and show(e**2 <= (1 - d) ** 2) and show(e**2 > 0) and show(e**2 < 1)
        )


@theorem
def the_kepler_base_is_bounded_below_by_d_times_two_minus_d():
    """The Kepler base 1 - e^2 obeys 1 - e^2 >= 1 - (1 - d)^2, and the two polynomial
    expressions agree exactly: 1 - (1 - d)^2 = 2d - d^2 = d(2 - d).  Since 0 < d < 1/2 < 2,
    d(2 - d) > 0, so the base is positive and bounded below uniformly on the window.  Hence
    (1 - e^2)^(-3/2) is defined on the whole window."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0, d < 1 / 2, e >= d, e <= 1 - d, example=[d == exact("1/4"), e == exact("3/4")]
    ):
        return (
            show(1 - e**2 >= 1 - (1 - d) ** 2)
            and show(1 - (1 - d) ** 2 == 2 * d - d**2)
            and show(2 * d - d**2 > 0)
            and show(1 - e**2 > 0)
        )


@theorem
def the_weight_is_between_d_and_two_minus_d():
    """Write W = 1 + e t with -1 <= t <= 1 (t = cos(theta - theta_0)).  Then
    e t >= -e and e t <= e, so 1 - e <= W <= 1 + e.  From e <= 1 - d, 1 - e >= d; from
    e >= 0, 1 + e <= 2.  Hence d <= W <= 2 - d, and in particular W > 0, so the outer
    radius R = Q/W of note 183 section 2 is regular and the integrand 1/W^2 is bounded by
    1/d^2 on the window."""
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
def the_two_endpoint_kepler_bases_are_strictly_ordered():
    """The Kepler base at e = d is 1 - d^2; at e = 1 - d it is 1 - (1 - d)^2 = d(2 - d).
    Their difference is (1 - d^2) - d(2 - d) = 1 - 2d, which is positive exactly because
    d < 1/2.  So

        0 < d(2 - d) < 1 - d^2.

    This is the exact base order whose image under the strictly increasing u -> u^(-3/2)
    (join h-j-spread) is the positive spread c(d) = (d(2 - d))^(-3/2) - (1 - d^2)^(-3/2)
    used by the consumer.  The strictness needs d < 1/2 and nothing else."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/4")]):
        return (
            show(d * (2 - d) > 0)
            and show(d * (2 - d) < 1 - d**2)
            and show(1 - d**2 > 0)
            and show((1 - d**2) - d * (2 - d) == 1 - 2 * d)
        )


@theorem
def the_boundary_d_half_has_zero_base_spread():
    """At the excluded endpoint d = 1/2 the two endpoint bases coincide: d = 1/2 gives
    d(2 - d) = 3/4 = 1 - d^2, so the base order collapses and the spread c(d) is zero.
    This is why the domain B(d, V) takes d strictly below 1/2.  It is a boundary sample,
    not a dropped case: no band point has d = 1/2."""
    d = exact("1/2")
    return (
        show(d * (2 - d) == exact("3/4"))
        and show(1 - d**2 == exact("3/4"))
        and show(d * (2 - d) == 1 - d**2)
    )


@theorem
def the_window_at_the_upper_end_exact_sample():
    """Exact sample d = 1/4, e = 3/4, t = -1 at the upper end of the window.  Then
    d^2 = 1/16, e^2 = 9/16, 1 - e^2 = 7/16 = d(2 - d) (equality at the lower base),
    1 - d^2 = 15/16, and W = 1 - e = 1/4 = d (equality at the lower weight).  Every
    inequality of the theorems above holds with equality exactly where predicted, so the
    bounds are sharp on the closed window."""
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


@theorem
def the_window_at_an_interior_exact_sample():
    """Exact sample d = 1/3, e = 1/2, t = -1 strictly inside the window.  Then
    1 - e^2 = 3/4, d(2 - d) = 5/9, 1 - d^2 = 8/9, and 5/9 < 3/4 < 8/9, while
    W = 1/2 lies strictly between d = 1/3 and 2 - d = 5/3.  So the window bounds hold
    strictly at an interior point and are not an artefact of the endpoint sample."""
    d = exact("1/3")
    e = exact("1/2")
    t = exact(-1)
    W = 1 + e * t
    return (
        show(d > 0)
        and show(d < 1 / 2)
        and show(d <= e)
        and show(e <= 1 - d)
        and show(1 - e**2 == exact("3/4"))
        and show(d * (2 - d) == exact("5/9"))
        and show(1 - d**2 == exact("8/9"))
        and show(d * (2 - d) < 1 - e**2)
        and show(1 - e**2 < 1 - d**2)
        and show(d < W)
        and show(2 - d > W)
    )
