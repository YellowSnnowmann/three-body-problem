"""Scalar checks for the synthesised shared join H-J-BAND (h7-shared-3).

The exact statement: on the band the outer eccentricity

    e := |A_ecc|,      A_ecc = X f + Y1 g,      e^2 = X^2 + Y1^2,

lies in a fixed interval [d, 1 - d] with 0 < d < 1/2.  The band is B(d, V) of
r3-k4-cnew-rows section 1, which carries the eccentricity clause d <= |A| <= 1 - d.

The program checks the exact ordered-field arithmetic of two routes and of every scalar
consequence the consumer h4-k4-cnew-physical-per-circuit-impossible uses.

ROUTE 1 (J-source, domain).  B(d, V) is defined with d <= |A| <= 1 - d, so e = |A_ecc|
lies in the window by unpacking the domain.  Taking an introduced domain hypothesis as the
premise is the shape of a J-source (compare h6-shared-join-24), not a join to a proved claim.

ROUTE 2 (derived).  Note 183 section 1's quantitative band 0 < b0 <= -B/p^2 <= b1 < K/2,
the Kepler invariant e^2 = 1 + 2 B H^2/K^2 of note 95 section 2 line 112, and H = sqrt(K)/p
+ O(1) give e^2 = 1 - 2 c/K + eps with b0 <= c <= b1 and |eps| <= eta.  For eta below half
of each fixed margin, e^2 lies in a fixed [L, U] with 0 < L <= U < 1, and any d with
d^2 <= L, (1-d)^2 >= U gives the containment.  This route is conditional on named reads
(Kepler identity, angular-momentum asymptotic, normal-form remainder); it is checked here
only at the level of its exact ordered-field steps.

The window itself is never derived from the flow by this program.  No sqrt is taken: e^2 is
the primitive object.  There is no sorry and no float.
"""

from chemlean import *

# ---------------------------------------------- route 1: consequences of the window


@theorem
def the_window_is_fixed_nonempty_and_inside_the_unit_interval():
    """For 0 < d < 1/2 and d <= e <= 1 - d, the window is nonempty with positive length
    1 - 2d and lies inside (0, 1): d < 1 - d, 1 - 2d > 0, 0 < e < 1.  Hence e = |A_ecc|
    satisfies note 183 section 1's pointwise hypothesis 0 < |A| < 1 on the window, and the
    window is a fixed sub-band, not a moving one."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0,
        d < 1 / 2,
        e >= d,
        e <= 1 - d,
        example=[d == exact("1/4"), e == exact("1/2")],
    ):
        return show(d < 1 - d) and show(1 - 2 * d > 0) and show(e > 0) and show(e < 1)


@theorem
def the_squared_eccentricity_is_bounded_away_from_zero():
    """Squaring preserves the two non-negative bounds: d^2 <= e^2 <= (1 - d)^2 and e^2 > 0.
    With e^2 = X^2 + Y1^2 = |A_ecc|^2, also 1/e^2 <= 1/d^2, the uniform bound behind the
    division by |A|^2 in row 3 of r3-k4-cnew-rows."""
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
    for 0 < d < 1/2 < 2.  The Kepler base 1 - e^2 is positive and bounded below uniformly,
    so (1 - e^2)^(-3/2) is defined on the whole window."""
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
    """Write W = 1 + e t with -1 <= t <= 1 (t = cos(theta - theta_0)).  Then
    1 - e <= W <= 1 + e and, from e <= 1 - d, d <= 1 - e and 1 + e <= 2 - d, so
    d <= W <= 2 - d and W > 0.  The outer radius R = Q/W of note 183 section 2 is regular
    and the integrand 1/W^2 is bounded by 1/d^2 on the window."""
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
    """The base at e = d is 1 - d^2; at e = 1 - d it is 1 - (1 - d)^2 = d(2 - d).  Since
    (1 - d^2) - d(2 - d) = 1 - 2d > 0, the base order is

        0 < d(2 - d) < 1 - d^2.

    This is the exact arithmetic behind the positive spread of the Kepler factor across the
    window; the monotonicity of u -> u^(-3/2) is the separate join h-j-spread."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/4")]):
        return (
            show(d * (2 - d) > 0)
            and show(d * (2 - d) < 1 - d**2)
            and show(1 - d**2 > 0)
            and show((1 - d**2) - d * (2 - d) == 1 - 2 * d)
        )


@theorem
def the_excluded_endpoint_d_half_has_zero_base_spread():
    """At d = 1/2 the two endpoint bases coincide: d(2 - d) = 3/4 = 1 - d^2.  This is why
    the domain takes d < 1/2 strictly.  It is a boundary sample, not a dropped case: no
    band point has d = 1/2."""
    d = exact("1/2")
    return (
        show(d * (2 - d) == exact("3/4"))
        and show(1 - d**2 == exact("3/4"))
        and show(d * (2 - d) == 1 - d**2)
    )


# ---------------------------------------------- route 2: deriving a fixed window


@theorem
def the_band_margins_are_positive():
    """For a band with 0 < b0 <= b1 < K/2 and K > 0, the two ends of the corrected
    eccentricity window have positive room: 1 - 2 b1/K > 0 and 2 b0/K > 0.  These are the
    margins that let an O(p) Kepler correction be absorbed by a fixed eta."""
    K = unknown("K", above=0)
    b0 = unknown("b0", above=0)
    b1 = unknown("b1", above=0)
    with given(
        b0 <= b1,
        b1 < K / 2,
        example=[K == 1, b0 == exact("1/4"), b1 == exact("2/5")],
    ):
        return show(1 - 2 * b1 / K > 0) and show(2 * b0 / K > 0)


@theorem
def a_correction_budget_below_both_margins_is_admissible():
    """Let eta > 0 with eta <= (1 - 2 b1/K)/2 and eta <= b0/K.  Then the corrected window
    ends L = 1 - 2 b1/K - eta and U = 1 - 2 b0/K + eta satisfy 0 < L <= U < 1.  So the
    correction budget is compatible with a genuine fixed window inside (0, 1)."""
    K = unknown("K", above=0)
    b0 = unknown("b0", above=0)
    b1 = unknown("b1", above=0)
    eta = unknown("eta", above=0)
    L = 1 - 2 * b1 / K - eta
    U = 1 - 2 * b0 / K + eta
    with given(
        b0 <= b1,
        b1 < K / 2,
        eta <= (1 - 2 * b1 / K) / 2,
        eta <= b0 / K,
        example=[K == 1, b0 == exact("1/4"), b1 == exact("2/5"), eta == exact("1/10")],
    ):
        return show(L > 0) and show(U < 1) and show(L <= U)


@theorem
def the_kepler_invariant_puts_squared_eccentricity_in_the_window():
    """Write B = -c p^2 with b0 <= c <= b1 and let eps be the absorbed correction of the
    Kepler invariant e^2 = 1 + 2 B H^2/K^2 with H = sqrt(K)/p + O(1), so that
    e^2 = 1 - 2 c/K + eps with |eps| <= eta.  Then

        1 - 2 b1/K - eta <= e^2 <= 1 - 2 b0/K + eta.

    The bounds are attained at c = b1, eps = -eta and c = b0, eps = +eta."""
    K = unknown("K", above=0)
    b0 = unknown("b0", above=0)
    b1 = unknown("b1", above=0)
    c = unknown("c")
    eps = unknown("eps")
    eta = unknown("eta", above=0)
    e2 = 1 - 2 * c / K + eps
    with given(
        b0 <= c,
        c <= b1,
        eps >= -eta,
        eps <= eta,
        b0 <= b1,
        b1 < K / 2,
        eta <= (1 - 2 * b1 / K) / 2,
        eta <= b0 / K,
        example=[
            K == 1,
            b0 == exact("1/4"),
            b1 == exact("2/5"),
            c == exact("1/3"),
            eps == 0,
            eta == exact("1/10"),
        ],
    ):
        return show(e2 >= 1 - 2 * b1 / K - eta) and show(e2 <= 1 - 2 * b0 / K + eta)


@theorem
def the_squared_window_gives_the_containment():
    """Let 0 < d < 1 and e >= 0 with d^2 <= e^2 <= (1 - d)^2.  Then d <= e <= 1 - d,
    without taking square roots: read off the ordered field from the non-negative bases."""
    d = unknown("d")
    e = unknown("e")
    with given(
        d > 0,
        d < 1,
        e >= 0,
        1 - d >= 0,
        d**2 <= e**2,
        e**2 <= (1 - d) ** 2,
        example=[d == exact("1/8"), e == exact("1/2")],
    ):
        return show(d <= e) and show(e <= 1 - d)


@theorem
def the_strict_band_ends_are_load_bearing():
    """The strict ends are needed.  If b1 = K/2 then L = -eta < 0, so the eccentricity could
    approach zero; if b0 = 0 then U = 1 + eta > 1, so it could approach one.  The band's
    b0 > 0 and b1 < K/2 are exactly what exclude both degeneracies."""
    K = unknown("K", above=0)
    eta = unknown("eta", above=0)
    return (
        show(1 - 2 * (K / 2) / K - eta == -eta)
        and show(-eta < 0)
        and show(1 - 2 * 0 / K + eta == 1 + eta)
        and show(1 + eta > 1)
    )


# ---------------------------------------------- exact samples


@theorem
def the_window_at_the_upper_end_exact_sample():
    """d = 1/4, e = 3/4, t = -1: d^2 = 1/16, e^2 = 9/16, 1 - e^2 = 7/16 = d(2 - d),
    1 - d^2 = 15/16, and W = 1 - e = 1/4 = d.  The bounds are attained at the upper end."""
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
    """d = 1/3, e = 1/2, t = -1: 1 - e^2 = 3/4, d(2 - d) = 5/9, 1 - d^2 = 8/9, so
    5/9 < 3/4 < 8/9, and W = 1/2 lies strictly between d = 1/3 and 2 - d = 5/3.  The window
    bounds hold strictly at an interior point."""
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


@theorem
def the_derived_window_at_an_exact_sample():
    """K = 1, b0 = 1/4, b1 = 2/5, eta = 1/10 give L = 1/10, U = 3/5.  With d = 1/8:
    d^2 = 1/64 <= 1/10 = L and (1 - d)^2 = 49/64 >= 3/5 = U, so the derived window
    [1/8, 7/8] contains every e with e^2 in [1/10, 3/5]."""
    K = exact(1)
    b0 = exact("1/4")
    b1 = exact("2/5")
    eta = exact("1/10")
    L = 1 - 2 * b1 / K - eta
    U = 1 - 2 * b0 / K + eta
    d = exact("1/8")
    return (
        show(exact("1/10") == L)
        and show(exact("3/5") == U)
        and show(L > 0)
        and show(U < 1)
        and show(L <= U)
        and show(d > 0)
        and show(d < 1 / 2)
        and show(d**2 <= L)
        and show((1 - d) ** 2 >= U)
        and show(d < 1 - d)
    )


# ---------------------------------------------- the consumer's arithmetic hand-off


@theorem
def the_positive_spread_hands_off_as_the_consumer_uses_it():
    """The consumer's program takes c0 > 0, p > 0, PI > 3 and p^3 (2 PI) <= c0, and checks
    c0/p^3 >= PI.  The same step is reproduced here so the shared join carries it once:
    dividing by p^3 > 0 gives c0/p^3 >= 2 PI > PI > 0.  The constant c0 is the positive
    c(d) of h-j-spread; this theorem is the final arithmetic only."""
    c0 = unknown("c0")
    p = unknown("p")
    PI = unknown("PI")
    with given(
        c0 > 0,
        p > 0,
        PI > 3,
        p**3 * (2 * PI) <= c0,
        example=[c0 == exact(1), p == exact("1/4"), exact("22/7") == PI],
    ):
        return show(c0 / p**3 >= PI) and show(c0 / p**3 >= 2 * PI)
