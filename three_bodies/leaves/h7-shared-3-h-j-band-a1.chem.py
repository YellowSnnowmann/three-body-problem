"""Scalar checks for the shared join H-J-BAND, independent attempt 1.

The join is the eccentricity window of the band in note 183 section 1, in the domain
form B(d, V) of r3-k4-cnew-rows section 1.  The outer eccentricity vector is

    A_ecc = X f + Y1 g,      e := |A_ecc| = sqrt(X^2 + Y1^2),

with f, g the orthonormal outer frame of note 183 section 2.  On the band

    0 < d < 1/2,      d <= e <= 1 - d.

This is the eccentricity clause of the domain B(d, V); the leaf proves the exact
ordered-field consequences the consumer
h4-k4-cnew-physical-per-circuit-impossible reads at its header (lines 27 to 29) and in
section 4: that the window lies inside note 183's 0 < |A| < 1, that |A_ecc|^2 is bounded
above and below, that the Kepler base 1 - e^2 has the uniform positive floor d(2 - d),
that the weight W = 1 + X x + Y1 y = 1 + e cos(theta - theta_0) stays between d and 2 - d,
and that the two endpoint bases are strictly ordered.

Every step is exact ordered-field arithmetic in the free reals d, e and t = cos(theta -
theta_0); no square root is taken, because e^2 is the primitive object.  The window itself
is the J-source of the leaf: it is the definition of the band domain, not a dynamical
claim, and this program does not prove the band exists.  There is no sorry and no float.

The last theorem checks the algebra of the extreme-value step that derives a uniform
window from note 183's compact band plus the pointwise bound 0 < |A| < 1: once the attained
bounds m = min |A| > 0 and M = max |A| < 1 are supplied, d = min(m, 1 - M) is a fixed
constant with 0 < d < 1/2 and d <= |A| <= 1 - d.  The existence of the attained bounds (the
extreme value theorem) is a standard analysis base and is not checkable here; the algebra
is.
"""

from chemlean import *


@theorem
def the_window_has_positive_length():
    """For 0 < d < 1/2 the two ends satisfy d < 1 - d and the length 1 - 2d is positive.
    The window [d, 1 - d] is nonempty with fixed positive length, so the interval the
    consumer calls `[d, 1-d]` is well posed."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/4")]):
        return show(d < 1 - d) and show(1 - 2 * d > 0)


@theorem
def the_window_lies_inside_the_note_183_band():
    """For 0 < d < 1/2 and d <= e <= 1 - d, the eccentricity obeys 0 < e < 1.  With
    e = |A_ecc| this is note 183 section 1's hypothesis 0 < |A| < 1, so the uniform window
    is a sub-band of note 183's compact band and not a change of it."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0,
        d < 1 / 2,
        e >= d,
        e <= 1 - d,
        example=[d == exact("1/4"), e == exact("1/2")],
    ):
        return show(e > 0) and show(e < 1)


@theorem
def the_squared_eccentricity_is_bounded_away_from_zero():
    """d <= e <= 1 - d with 0 < d < 1/2 gives d^2 <= e^2 <= (1 - d)^2 and e^2 > 0.  With
    e^2 = X^2 + Y1^2 = |A_ecc|^2, the reciprocal 1/e^2 is bounded by 1/d^2; this is the
    bound that licenses the division by |A|^2 in row 3 of r3-k4-cnew-rows."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0,
        d < 1 / 2,
        e >= d,
        e <= 1 - d,
        example=[d == exact("1/4"), e == exact("1/2")],
    ):
        return (
            show(e**2 >= d**2)
            and show(e**2 <= (1 - d) ** 2)
            and show(e**2 > 0)
            and show(1 / e**2 <= 1 / d**2)
        )


@theorem
def the_kepler_base_has_the_uniform_floor_d_two_minus_d():
    """From e <= 1 - d, 1 - e^2 >= 1 - (1 - d)^2 = 2d - d^2 = d(2 - d), and d(2 - d) > 0
    for 0 < d < 1/2.  Hence the Kepler base 1 - e^2 is positive and bounded below uniformly
    on the window, and the ellipse factor (1 - e^2)^(-3/2) is defined there."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0,
        d < 1 / 2,
        e >= d,
        e <= 1 - d,
        example=[d == exact("1/4"), e == exact("3/4")],
    ):
        return (
            show(1 - e**2 >= 2 * d - d**2)
            and show(2 * d - d**2 == d * (2 - d))
            and show(2 * d - d**2 > 0)
            and show(1 - e**2 > 0)
        )


@theorem
def the_weight_stays_between_d_and_two_minus_d():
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
def the_endpoint_kepler_bases_are_strictly_ordered():
    """The Kepler base at the two ends is 1 - d^2 at e = d and 1 - (1 - d)^2 = d(2 - d) at
    e = 1 - d.  For 0 < d < 1/2,

        0 < d(2 - d) < 1 - d^2,

    because (1 - d^2) - d(2 - d) = 1 - 2d > 0.  This is the exact base order behind the
    positive spread of the Kepler period factor across the window.  The monotonicity of
    u -> u^(-3/2) that turns this order into the spread is the consumer's own elementary
    step and is not re-proved here."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/4")]):
        return (
            show(d * (2 - d) > 0)
            and show(d * (2 - d) < 1 - d**2)
            and show(1 - d**2 > 0)
            and show((1 - d**2) - d * (2 - d) == 1 - 2 * d)
        )


@theorem
def attained_bounds_give_a_fixed_window_lower_case():
    """First case of the extreme-value algebra.  Suppose x takes all its values in [m, M]
    with 0 < m <= M < 1, and m <= 1 - M.  Then d := m/2 satisfies 0 < d < 1/2 and
    d <= x <= 1 - d for every value x.  (m <= 1 - M and m <= M give m <= 1/2, so
    d = m/2 <= 1/4.)  The extreme value theorem that supplies m and M on note 183's
    compact band is a standard analysis base; only this algebra is checked here."""
    x = unknown("x")
    m = unknown("m")
    M = unknown("M")
    d = m / 2
    with given(
        m > 0,
        M < 1,
        m <= M,
        m <= 1 - M,
        x >= m,
        x <= M,
        example=[m == exact("1/4"), exact("1/2") == M, x == exact("1/3")],
    ):
        return show(d > 0) and show(d < 1 / 2) and show(d <= x) and show(x <= 1 - d)


@theorem
def attained_bounds_give_a_fixed_window_upper_case():
    """Second case of the extreme-value algebra, covering m >= 1 - M.  With
    0 < m <= M < 1 and d := (1 - M)/2, again 0 < d < 1/2 and d <= x <= 1 - d for every
    value x.  (m >= 1 - M and m <= M give M >= 1/2; then 1 - M <= 1/2 and d <= 1/4.)  The
    two cases m <= 1 - M and m >= 1 - M cover every m, M.  The extreme value theorem is a
    standard analysis base; only this algebra is checked here."""
    x = unknown("x")
    m = unknown("m")
    M = unknown("M")
    d = (1 - M) / 2
    with given(
        m > 0,
        M < 1,
        m <= M,
        m >= 1 - M,
        x >= m,
        x <= M,
        example=[m == exact("3/4"), exact("4/5") == M, x == exact("4/5")],
    ):
        return show(d > 0) and show(d < 1 / 2) and show(d <= x) and show(x <= 1 - d)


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
