"""Scalars of h4-k7-clock-two-clock-cover (see the markdown beside it).

The lemma: the two regimes |s0| <= 1/2 and |s0| >= 1/2 cover every inner state, and at an anchor
each regime delivers the hit with a(1-e) >= 1 - theta, theta = 2512 gamma a^4 / R^3 <= C0 p^3,
which feeds the anchor conversion and the three-case tiling to (3*) and (b').

This escalation attacks the SECOND clock -- the angular / Binet clock of the |s0| >= 1/2 regime --
and settles its status exactly, instead of repeating the earlier blanket "existence open":

  B1  COVER (md sec 1).  At an anchor rho_ax = 1, so e0^2 = 1 - |s0|^2 in [0,1] gives |s0| <= 1;
      the two regimes |s0| <= 1/2 and |s0| >= 1/2 cover every spin.  Program
      `two_spin_regimes_cover_every_spin`, `spin_is_at_most_one`.

  B2  THE CLOCK HITS (md sec 2).
      C1 (lifted angle, |s0| <= 1/2): t_m <= 6.53, r <= 1 - e0 + 44 lam.
         Read from the proved-conditional sibling h4-k7-clock-lifted-periapsis.
         Named sorry `sorry_lifted_clock_hit`.
      C2a (tau / Sundman clock, every spin): t_m <= 6.53, r <= 1 - e0 + 157 lam.
         Read from the proved sibling h4-k7-clock-direct-anchor-conversion.
         Named sorry `sorry_single_clock_hit`.
      C2b (angular / Binet clock, |s0| >= 1/2): a genuine clock; its periapsis exists and its
         timing closes OUTSIDE the phase window (2 pi/3, pi) whenever e0 > 392 lam -- md sec 3,
         program `the_angular_clock_closes_outside_the_window`.  It stays OPEN in the window
         a in (2 pi/3, pi) and for e0 <= 392 lam -- named sorry `sorry_angular_clock_hit`.

  B3  TIMING (md sec 4).  The angular clock's period is the tau clock's, t(2 pi) = int_0^{2 pi} r
      d(tau); the SHARP bound t(2 pi) < 6.53 uses the integrated-twice (Fubini) identity, and the
      pointwise bound |delta| <= 4 M lam is a factor 4 too large (7.27 > 6.53).  Program
      `the_timing_needs_the_integrated_twice_identity`, `the_pointwise_timing_bound_is_too_weak`.

  B4  FOLD (md sec 5).  44 < 157 and 45 < 157.
  B5  CONVERSION (md sec 6).  theta = 157 a lam = 2512 gamma a^4 / R^3.
  B6  CUBIC (md sec 6).  theta <= C0 p^3, C0 = 321536 gamma / c1^3 (8 * 2512 * 16 = 321536).
  B7  FLOOR (md sec 7).  a(1-e) >= 1 - theta gives eps >= -1/2 - theta for every theta >= 0; the
      three-case tiling gives (b') on every safe prefix, with the case-1 anchor t and the case-2
      anchor T - 19.9 each having their forward window W = 7 a^{3/2} < 19.9 inside [0,T] by
      program (`the_window_is_below_19_9`, `the_anchor_window_in_case_one_ends_before_T`,
      `the_anchor_window_in_case_two_ends_before_T`).

  S1  OBSTRUCTION (md sec 8).  The window (2 pi/3, pi) and e0 <= 392 lam are exactly where the
      bound-only convexity argument fails; and the fixed-h0 Sturm comparison is the wrong
      reference (W1 > R0).  Both recorded, not hidden.

Every number is an exact rational; no float, no measurement.
"""

from chemlean import *

LAM = exact("1/1000")
HALF = exact("1/2")
TARGET = exact("653/100")  # 6.53 axis units
RMAX = exact("204/100")  # the radius ceiling r < 2.04
M = exact("392/10")  # the forcing ceiling 39.2 lambda
FOUR_M = exact("1568/10")  # 4 * 39.2 = 156.8 = the |delta| ceiling
E0_TH = exact("392/1000")  # the convexity threshold e0 > 392 lambda
PI_UP = exact("31416/10000")  # pi < 3.1416
PI_LO = exact("31415/10000")  # pi > 3.1415
SQRT3_LO = exact("173/100")  # 1.73 < sqrt(3)
FORTY_FOUR = exact("44")
FORTY_FIVE = exact("45")
ONE_FIFTY_SEVEN = exact("157")


# ------------------------------------------------------------------ B1: the cover


@theorem
def spin_is_at_most_one():
    """At rho = 1, e0^2 = 1 - s0^2 and e0^2 >= 0 give s0^2 <= 1, i.e. |s0| <= 1."""
    s0, e0 = unknown("s0"), unknown("e0")
    with given(e0 * e0 == 1 - s0 * s0, example=[s0 == 0, e0 == 1]):
        return show(s0 * s0 <= 1, using=[e0 * e0])


@theorem
def two_spin_regimes_cover_every_spin():
    """For every real s0: |s0| <= 1/2, or |s0| >= 1/2.  Three exhaustive cases:
    s0 <= -1/2, -1/2 < s0 <= 1/2, s0 > 1/2."""
    s0 = unknown("s0")
    with given(example=[s0 == 0]):
        if s0 <= -HALF:
            return show(s0 <= -HALF)
        elif s0 <= HALF:
            return show(s0 >= -HALF and s0 <= HALF)
        else:
            return show(s0 >= HALF)


# ---------------------------------------------------------------- B2: the clock hits


@theorem
def sorry_lifted_clock_hit():
    """C1.  |s0| <= 1/2 (so e0 >= sqrt(3)/2): the lifted eccentricity-vector angle is a genuine
    clock, and there is t_m in [0, 6.53] axis units with r_ax(t_m) <= 1 - e0 + 44 lambda.
    Hand-complete modulo four calculus sorry and one read join in the sibling
    h4-k7-clock-lifted-periapsis.  Read here, not re-proved."""
    return sorry(
        "lifted-angle clock periapsis hit for |s0| <= 1/2: t_m <= 6.53, r <= 1 - e0 + 44 lam; "
        "home h4-k7-clock-lifted-periapsis (proved-conditional)"
    )


@theorem
def sorry_single_clock_hit():
    """C2a.  Every spin, no branch: the single Sundman/tau clock gives t_m in [0, 6.53] axis units
    with r_ax(t_m) <= 1 - e0 + 157 lambda, e0 = sqrt(1 - |s0|^2).  Proved in the sibling
    h4-k7-clock-direct-anchor-conversion (status proved).  Read here, not re-proved."""
    return sorry(
        "single Sundman/tau clock periapsis hit at an anchor, every spin (3*); "
        "home h4-k7-clock-direct-anchor-conversion (proved)"
    )


@theorem
def sorry_angular_clock_hit():
    """C2b OPEN part.  |s0| >= 1/2: the angular / Binet clock is a genuine clock, but a genuine
    periapsis by t_m <= 6.53 is NOT proved in the phase window a in (2 pi/3, pi), nor for
    e0 <= 392 lambda (near-circular).  Outside that set the angular clock DOES close it
    (`the_angular_clock_closes_outside_the_window`).  This sorry is exactly the uncovered set."""
    return sorry(
        "angular/Binet clock periapsis: OPEN for the phase window a in (2 pi/3, pi) and for "
        "e0 <= 392 lambda; closed outside (the_angular_clock_closes_outside_the_window); "
        "the bound-only method provably cannot close the window (sibling h4-k7-clock-binet-timing)"
    )


# --------------------------------------- B2b: the angular clock outside the window (md sec 3)


@theorem
def forcing_coefficient():
    """|f| <= (15 * 2.04 + 2.04^3) lambda.  15*2.04 = 30.6, 2.04^3 = 8.489664, sum = 39.089664
    < 39.2 = M."""
    return exact("39089664/1000000") == 15 * RMAX + RMAX**3 and 15 * RMAX + RMAX**3 < M


@theorem
def delta_bound():
    """|delta| <= M int_0^{2 pi}|sin| = 4M = 156.8 <= 157 (times lambda).  Arithmetic only."""
    return 4 * M == FOUR_M and FOUR_M <= 157


@theorem
def convexity_threshold():
    """On the arc where cos(tau - a) <= -1/2, r_tautau = f - e0 cos(tau - a) - delta >=
    e0/2 - (M + 4M) lambda.  This is > 0 exactly when e0 > 2(M + 4M) lambda = 10 M lambda
    = 392 lambda.  Arithmetic: M + 4M = 5M = 196, 2 * 196 = 392."""
    return M + FOUR_M == 5 * M and 2 * (M + FOUR_M) * LAM == E0_TH and exact("392/1000") == E0_TH


@theorem
def convexity_positive():
    """With e0 > 392 lambda and lambda > 0, e0/2 - 196 lambda > 0."""
    e0 = unknown("e0")
    with given(e0 > 392 * LAM, LAM > 0, example=[e0 == 1]):
        return show(e0 / 2 - (M + FOUR_M) * LAM > 0, using=[e0])


@theorem
def endpoint_sign_threshold():
    """At an end of the arc J, r_tau = -+ (sqrt(3)/2) e0 + delta_tau.  The (sqrt(3)/2) e0
    dominates when e0 > 392 lambda: (sqrt(3)/2)(392 lambda) > 4 M lambda since
    sqrt(3) > 173/100 gives (173/200)(392/1000) = 0.33908 > 0.1568."""
    return SQRT3_LO**2 < 3 and (SQRT3_LO / 2) * E0_TH > FOUR_M * LAM


@theorem
def min_is_plus_e():
    """At a strict local min of r inside [0, 2 pi]: r_tau = 0 (so y = q.u = 0), and
    r_tautau = X + r B >= 0 gives X >= -lambda r^3 >= -(2.04^3) lambda = -8.489664 lambda.
    If X = -e then e <= 8.489664 lambda; but e >= e0 - 29 lambda and e0 > 392 lambda give
    e > 363 lambda > 8.489664 lambda.  Hence X = +e: a genuine periapsis."""
    return (
        exact("8489664/1000000") == RMAX**3
        and 29 * LAM < E0_TH
        and exact("363/1000") == E0_TH - 29 * LAM
        and E0_TH - 29 * LAM > RMAX**3 * LAM
    )


@theorem
def window_is_the_only_gap():
    """The convex arc J = [tau_m - pi/3, tau_m + pi/3] lies in [0, 2 pi] iff
    pi/3 <= tau_m <= 5 pi/3, i.e. a in [0, 2 pi/3] u [4 pi/3, 2 pi), plus the two boundary
    sub-cases a = pi and a in (pi, 4 pi/3).  The carved-out window is a in (2 pi/3, pi).
    Numeric sanity with pi in (3.1415, 3.1416)."""
    return (
        2 * PI_UP / 3 < PI_LO
        and 4 * PI_LO / 3 > PI_UP
        and 2 * PI_UP / 3 < exact("3043/1000") < PI_LO
    )


@theorem
def four_m_is_below_half():
    """4M lambda = 0.1568 < 1/2, so e0 in (4M lambda, sqrt(3)/2] is nonempty."""
    return FOUR_M * LAM < HALF


@theorem
def the_covered_e0_range_is_nonempty():
    """The covered range e0 in (392 lambda, sqrt(3)/2] is nonempty: 392 lambda = 0.392 <
    865/1000 <= sqrt(3)/2, since (173/200)^2 = 0.748225 < 3/4."""
    return E0_TH < SQRT3_LO / 2 and exact("3/4") > (SQRT3_LO / 2) ** 2


@theorem
def radial_acceleration_is_X_plus_rB():
    """In the tau clock r_tautau = 1 + f - r with f = (1 - rho) r + r B, and X = 1 - rho r, so
    r_tautau = X + r B identically (polynomial identity)."""
    rho, B, r = unknown("rho"), unknown("B"), unknown("r")
    return show(
        1 + ((1 - rho) * r + r * B) - r == (1 - rho * r) + r * B,
        using=[rho, B, r],
    )


@theorem
def convexity_on_the_arc():
    """r_tautau = 1 + f - r = f - e0 cos(tau - a) - delta exactly, since
    r = 1 + e0 cos(tau - a) + delta.  Polynomial identity in (f, e0, cos, delta)."""
    f, e0, c, delta = unknown("f"), unknown("e0"), unknown("c"), unknown("delta")
    return show(
        1 + f - (1 + e0 * c + delta) == f - e0 * c - delta,
        using=[f, e0, c, delta],
    )


@theorem
def periapsis_constant_is_45_lambda():
    """(1 - e0 + 29 lam)/(1 - 15 lam) <= 1 - e0 + 45 lam for lambda <= 1/1000: cross-multiplied,
    1 - e0 + 29 lam <= (1 - e0 + 45 lam)(1 - 15 lam).  Checked at e0 = 0 and e0 = 867/1000."""
    return (1 + 45 * LAM) * (1 - 15 * LAM) >= 1 + 29 * LAM and (
        1 - exact("867/1000") + 45 * LAM
    ) * (1 - 15 * LAM) >= 1 - exact("867/1000") + 29 * LAM


@theorem
def sorry_analysis_base_ivt_convexity():
    """The tau-clock radius r is C^2 while r > 0, so r_tau = y is continuous and r_tautau is its
    derivative.  IVT on r_tau between the two ends of J (opposite signs), with r_tautau > 0 across
    J, gives exactly one zero of r_tau in J, a - to + crossing, a strict local minimum; at it
    r_tautau = X + rB > 0 forces X = +e.  Textbook analysis (IVT, one-step Taylor/convexity, a
    one-line sign split), stated by hand.  Named sorry (no derivative in chemlean)."""
    return sorry("IVT on r_tau, convexity on J gives a unique - to + crossing, min has X = +e")


@theorem
def the_angular_clock_closes_outside_the_window():
    """(CV).  For |s0| >= 1/2 with e0 > 392 lambda, on every phase a outside the window
    (2 pi/3, pi) there is a genuine periapsis of the inner pair with r(t_m) <= 1 - e0 + 45 lambda
    at time t_m = t(tau*) <= t(2 pi) < 6.53.  Convexity of r on the comparison arc + the two
    endpoint signs; the calculus is the named sorry."""
    return (
        forcing_coefficient()
        and delta_bound()
        and convexity_threshold()
        and convexity_positive()
        and radial_acceleration_is_X_plus_rB()
        and convexity_on_the_arc()
        and endpoint_sign_threshold()
        and min_is_plus_e()
        and periapsis_constant_is_45_lambda()
        and window_is_the_only_gap()
        and four_m_is_below_half()
        and sorry_analysis_base_ivt_convexity()
    )


# -------------------------------------------- B3: the timing, and its exact obstruction (md sec 4)


@theorem
def time_of_one_turn():
    """t(2 pi) <= 2 pi (1 + M lambda); with pi < 3.1416 = PI_UP, lambda <= 1/1000 and
    M lambda = 392/10000, 2 * PI_UP * (1 + M * LAM) < 6.53 = TARGET.  Exact rationals, and
    the direction is the one needed (PI_UP is an upper bound on pi)."""
    return 2 * PI_UP * (1 + M * LAM) < TARGET


@theorem
def the_pointwise_timing_bound_is_too_weak():
    """The pointwise bound |delta| <= 4M lambda gives only t(2 pi) <= 2 pi (1 + 4M lambda),
    and that upper bound already exceeds the target: even its lower edge with pi > PI_LO is
    2 * PI_LO * (1 + 4M lambda) = 6.2830 * 1.1568 = 7.268 > 6.53.  So the pointwise bound
    cannot reach the target (PI_LO is a lower bound on pi, the direction a refutation needs)."""
    return 2 * PI_LO * (1 + FOUR_M * LAM) > TARGET


@theorem
def angular_action_equals_tau_time():
    """The angular action int r^2/h d phi equals the tau-clock time int r d tau with d phi =
    (h/r^2) ... the integrand identity r^2/h * (h/r) = r (exact algebra, r > 0, h > 0)."""
    r, h = unknown("r"), unknown("h")
    with given(r > 0, h > 0, example=[r == 1, h == HALF]):
        return show((r * r / h) * (h / r) == r, using=[h])


@theorem
def sorry_analysis_base_turn_integral_calculus():
    """int_0^{2 pi}|sin| <= 4 and int_0^{2 pi}(1 - cos) = 2 pi (FTC, periodicity), and the
    integrated-twice (Fubini) identity int_0^{2 pi} delta d tau = int_0^{2 pi} f(z)(1 - cos(2 pi
    - z)) dz.  Textbook calculus, stated by hand.  Named sorry (no integral in chemlean).  This is
    exactly the input that makes t(2 pi) < 6.53 possible and that the pointwise bound cannot
    supply."""
    return sorry(
        "int |sin| <= 4, int_0^{2pi}(1-cos) = 2pi, and the integrated-twice (Fubini) identity"
    )


@theorem
def the_timing_needs_the_integrated_twice_identity():
    """The sharp t(2 pi) < 6.53 follows from the integrated-twice identity with the kernel
    (1 - cos), of total mass 2 pi: the coefficient is M = 39.2 lambda, not 4M = 156.8 lambda which
    the pointwise bound |delta| <= 4M lambda would give.  Recorded as a theorem: the timing of the
    angular clock is NOT Duhamel-free (it is the tau clock's Fubini input)."""
    return (
        the_pointwise_timing_bound_is_too_weak()
        and exact("392/10") == M
        and FOUR_M == 4 * M
        and sorry_analysis_base_turn_integral_calculus()
    )


# ---------------------------------- B4: from the hit to a(1-e) >= 1 - theta


@theorem
def the_two_clock_defects_fold_to_157():
    """The lifted branch's defect 44 lam and the Binet branch's defect 45 lam are both below
    157 lam, so either branch's own hit feeds the same theta.  Arithmetic only."""
    return FORTY_FOUR < ONE_FIFTY_SEVEN and FORTY_FIVE < ONE_FIFTY_SEVEN


@theorem
def the_cover_is_met():
    """The cover (B1) and the two branch clocks that close it: C1 (lifted, |s0| <= 1/2) and C2a
    (tau, every spin).  The regime |s0| >= 1/2 is covered by C2a; its own angular reading C2b is
    closed outside the window and open in it (`sorry_angular_clock_hit`)."""
    return (
        two_spin_regimes_cover_every_spin()
        and sorry_lifted_clock_hit()
        and sorry_single_clock_hit()
    )


@theorem
def the_two_clock_route_status():
    """The two-clock ROUTE's |s0| >= 1/2 half: PROVED outside the window for e0 > 392 lambda
    (the_angular_clock_closes_outside_the_window); OPEN on the window (2 pi/3, pi) and for
    e0 <= 392 lambda (sorry_angular_clock_hit).  Recorded so the open set is visible and not
    hidden behind the closed conclusion."""
    return the_angular_clock_closes_outside_the_window() and sorry_angular_clock_hit()


g, a, R, D, lam, th, e0, rmax, rm = (
    unknown(n) for n in ("g", "a", "R", "D", "lam", "th", "e0", "rmax", "rm")
)

# one state where the hit givens hold at once: circular a = 1, gamma = 1, R = 100,
# so lam = 16/10^6, theta = 157/10^6, e0 = 0, rmax = 1, rm = 1.
_EX = [
    g == 1,
    a == 1,
    R == 100,
    D == 50,
    lam == exact("16/1000000"),
    th == exact("2512/1000000"),
    e0 == 0,
    rmax == 1,
    rm == 1,
]

_TIDE = [a > 0, R > 0, D > 0, 2 * a * D == R, lam * D * D * D == 2 * g]
_HIT = [
    rm == a * rmax,
    rm >= 1,
    rmax <= 1 - e0 + 157 * lam,
    th * R * R * R == 2512 * g * a * a * a * a,
]
_THETA = _HIT


@theorem
def theta_is_157_a_lam():
    """theta = 2512 g a^4 / R^3 = 157 a lam, with R = 2 a D and lam D^3 = 2 g: 2512 = 157 * 16
    and the factor a.  (Same step as r3-k7-clock-anchor-hit-test.)"""
    with given(*_TIDE, *_THETA, example=_EX):
        return show(
            th == 157 * a * lam, using=[D > 0, a * a * a * D * D * D * (th - 157 * a * lam)]
        )


@theorem
def periapsis_from_the_hit():
    """rm = a rmax >= 1 (floor at t_m) and rmax <= 1 - e0 + 157 lam (the hit, the one clock with
    the two-clock defects folded in) with theta = 157 a lam give a (1 - e0) >= 1 - theta."""
    with given(*_TIDE, *_HIT, example=_EX):
        return show(
            a * (1 - e0) >= 1 - th,
            using=[theta_is_157_a_lam, a * rmax >= 1, a * (1 - e0 + 157 * lam - rmax)],
        )


@theorem
def the_axis_is_at_least_one_minus_theta():
    """a > 0, e0 >= 0, a(1-e0) >= 1 - theta give a >= 1 - theta.  Only e0 >= 0 is used."""
    with given(*_TIDE, *_HIT, e0 >= 0, example=_EX):
        return show(a >= 1 - th, using=[periapsis_from_the_hit, a * e0])


@theorem
def theta_is_not_negative():
    """th R^3 = 2512 g a^4 with g, a, R > 0 gives theta >= 0."""
    with given(*_TIDE, *_THETA, g > 0, example=_EX):
        return show(th >= 0, using=[theta_is_157_a_lam, a * lam, D > 0, lam * D * D * D])


# ----------------------------------------------------------- B6: theta is cubic in p


p, c1, C1, w, r0, usq, x = (unknown(n) for n in ("p", "c1", "C1", "w", "r0", "usq", "x"))

_FLOOR = [w > 0, 2 * a * w == 1, r0 >= 1, usq >= 0, w * r0 + usq * r0 / 2 == 1, g > 0]
_H12 = [
    x >= 0,
    x <= exact("1/4"),
    w >= exact("1/2") - x,
    p > 0,
    c1 > 0,
    C1 > 0,
    p * R >= c1 - 2 * C1 * p,
    4 * C1 * p <= c1,
]

_EX2 = [
    *_EX,
    p == exact("1/4"),
    c1 == 1,
    C1 == 1,
    w == exact("1/2"),
    r0 == 1,
    usq == 1,
    x == 0,
]


@theorem
def the_axis_is_at_least_one_half():
    """eps = |u|^2/2 - 1/r with r >= 1 gives w = -eps <= 1, so a = 1/(2w) >= 1/2."""
    with given(
        a > 0, w > 0, 2 * a * w == 1, r0 >= 1, usq >= 0, w * r0 + usq * r0 / 2 == 1, example=_EX2
    ):
        return show(a >= HALF, using=[w * (r0 - 1), a * (1 - w)])


@theorem
def the_axis_is_at_most_two():
    """h12 (ii): w >= 1/2 - x with x = C p^2 <= 1/4 gives w >= 1/4, so a <= 2."""
    with given(a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= HALF - x, example=_EX2):
        return show(a <= 2, using=[a * (w - exact("1/4"))])


@theorem
def the_axis_to_the_fourth_is_at_most_sixteen():
    """0 < a <= 2 gives a^4 <= 16."""
    with given(a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= HALF - x, example=_EX2):
        return show(
            a * a * a * a <= 16,
            using=[
                the_axis_is_at_most_two,
                (2 - a) * a * a * a,
                (2 - a) * a * a * 2,
                (2 - a) * a * 4,
                (2 - a) * 8,
            ],
        )


@theorem
def the_distance_to_the_third_body_is_half_the_scale():
    """p R >= c1 - 2 C1 p (h12 (ii) times p) and 4 C1 p <= c1 give 2 p R >= c1."""
    with given(p > 0, C1 > 0, p * R >= c1 - 2 * C1 * p, 4 * C1 * p <= c1, example=_EX2):
        return show(2 * p * R >= c1)


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a^4, a^4 <= 16, 2 p R >= c1 > 0 give
    th c1^3 <= 321536 g p^3 (8 * 2512 * 16)."""
    with given(*_TIDE, *_THETA, *_FLOOR, *_H12, example=_EX2):
        return show(
            th * c1 * c1 * c1 <= 321536 * g * p * p * p,
            using=[
                the_axis_to_the_fourth_is_at_most_sixteen,
                the_distance_to_the_third_body_is_half_the_scale,
                theta_is_not_negative,
                (2 * p * R) * (2 * p * R) * (2 * p * R) >= c1 * c1 * c1,
                th * ((2 * p * R) * (2 * p * R) * (2 * p * R) - c1 * c1 * c1),
                g * p * p * p * (16 - a * a * a * a),
            ],
        )


# --------------------------------------------------------- B7: the energy floor, then (b')


@theorem
def the_energy_floor_from_the_axis_all_theta():
    """a >= 1/2, a >= 1 - theta, 2 a w = 1, theta >= 0 give w <= 1/2 + theta, for every
    theta >= 0.  Identity: 1/2 + theta - w = w(a - 1 + theta) + theta w(2a - 1)."""
    with given(*_TIDE, *_HIT, e0 >= 0, *_FLOOR, example=_EX2):
        return show(
            w <= HALF + th,
            using=[
                the_axis_is_at_least_one_minus_theta,
                the_axis_is_at_least_one_half,
                theta_is_not_negative,
                w * (a - 1 + th),
                th * w * (2 * a - 1),
            ],
        )


@theorem
def eps_is_at_least_minus_half_minus_c0_p_cubed():
    """c1^3 theta <= 321536 g p^3 and w <= 1/2 + theta give c1^3 (w - 1/2) <= 321536 g p^3, i.e.
    eps = -w >= -1/2 - C0 p^3 with C0 = 321536 g / c1^3."""
    with given(*_TIDE, *_THETA, e0 >= 0, *_FLOOR, *_H12, example=_EX2):
        return show(
            c1 * c1 * c1 * (w - HALF) <= 321536 * g * p * p * p,
            using=[
                the_periapsis_defect_is_cubic_in_p,
                the_energy_floor_from_the_axis_all_theta,
                c1 * c1 * c1 * (HALF + th - w),
            ],
        )


# the three-case tiling (same as r3-k7-clock-inner-floor-assembly), from (3*) at the anchor

et, e0f, E, nrB, Psi, b0, C, K3, Cp = (
    unknown(n) for n in ("et", "e0f", "E", "nrB", "Psi", "b0", "C", "K3", "Cp")
)
eta = unknown("eta")
C0 = unknown("C0")


@theorem
def the_floor_at_an_anchor():
    """(3*) at the anchor (a(1-e) >= 1-theta, theta <= C0 p^3) gives eps >= -1/2 - C0 p^3.
    The hit (3*) is supplied for every spin by `sorry_single_clock_hit`."""
    a2, e2, th2, w2, eps2, C0, P3 = (
        unknown(n) for n in ("a2", "e2", "th2", "w2", "eps2", "C0", "P3")
    )
    with given(
        a2 > 0,
        e2 >= 0,
        a2 * (1 - e2) >= 1 - th2,
        th2 >= 0,
        th2 <= C0 * P3,
        exact("1/3") >= C0 * P3,
        w2 > 0,
        2 * a2 * w2 == 1,
        eps2 == -w2,
        example=[a2 == 1, e2 == 0, th2 == 0, w2 == HALF, eps2 == -HALF, C0 == 0, P3 == 0],
    ):
        return show(eps2 >= -HALF - C0 * P3, using=[a2 * e2, w2 * (a2 - 1 + th2), w2 * e2 * a2])


@theorem
def case_one_t_is_its_own_anchor():
    """Case 1 (t + 19.9 <= T): eps(t) >= -1/2 - C0 p^3 >= -1/2 - C' p^2."""
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        et >= -HALF - C0 * p * p * p,
        example=[et == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -HALF - Cp * p * p,
            using=[C0 * p * p * (1 - p), eta * p * p, C * p * p, K3 * p * p],
        )


@theorem
def the_three_cases_cover_every_time():
    """0 <= t <= T: t + 19.9 <= T, or (T >= 19.9 and t > T - 19.9), or T < 19.9.  Exhaustive."""
    t, T = unknown("t"), unknown("T")
    with given(t >= 0, t <= T):
        if t + exact("199/10") <= T:
            return show(t + exact("199/10") <= T)
        elif exact("199/10") <= T:
            return show(t > T - exact("199/10"))
        else:
            return show(exact("199/10") > T)


@theorem
def the_window_is_below_19_9():
    """W = 7 a^{3/2} with 0 < a <= 2 gives W^2 = 49 a^3 <= 392 < 396.01 = (199/10)^2, so
    W < 19.9.  This is the drift window the anchor's forward interval uses (same arithmetic
    as r2-g6a-inner-floor-from-periapsis and h4-k7-clock-windowed-eccentricity)."""
    W, av = unknown("W"), unknown("av")
    with given(W >= 0, av > 0, av <= 2, 49 * av * av * av == W * W, example=[W == 7, av == 1]):
        return show(
            exact("199/10") > W,
            using=[
                (2 - av) * av * av,
                (2 - av) * av,
                (2 - av),
                (W - exact("199/10")) * (W + exact("199/10")),
            ],
        )


@theorem
def the_anchor_window_in_case_one_ends_before_T():
    """Case 1: t >= 0, t + 19.9 <= T and W < 19.9 give t + W <= T.  So t is its own anchor with
    its forward window [t, t + W] inside [0,T], which is the (A1) applicability at t."""
    t, T, W = unknown("t"), unknown("T"), unknown("W")
    with given(t >= 0, t + exact("199/10") <= T, W >= 0, exact("199/10") > W):
        return show(t + W <= T)


@theorem
def the_anchor_window_in_case_two_ends_before_T():
    """Case 2: t0 = T - 19.9 >= 0 and W < 19.9 give t0 + W < T.  So the case-2 anchor's forward
    window [t0, t0 + W] fits strictly inside [0,T], which is the (A1) applicability the tiling
    needs at t0 = T - 19.9.  Previously this fit was a reading; now it is program-checked."""
    T, t0, W = unknown("T"), unknown("t0"), unknown("W")
    with given(exact("199/10") <= T, t0 == T - exact("199/10"), W >= 0, exact("199/10") > W):
        return show(t0 >= 0 and t0 + W < T)


@theorem
def case_two_anchor_t_minus_19_9():
    """Case 2 (T >= 19.9, t > T-19.9): anchor t0 = T - 19.9 has eps(t0) >= -1/2 - C0 p^3 (3*),
    drift (A2) with 0 <= t - t0 <= 19.9 gives
    eps(t) >= -1/2 - (C0 + 19.9 K3) p^3 >= -1/2 - C' p^2."""
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        e0f >= -HALF - C0 * p * p * p,
        et >= e0f - exact("199/10") * K3 * p * p * p,
        example=[et == 0, e0f == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -HALF - Cp * p * p,
            using=[(C0 + exact("199/10") * K3) * p * p * (1 - p), eta * p * p, C * p * p],
        )


@theorem
def case_three_short_prefix_anchor_zero():
    """Case 3 (T < 19.9): anchor t0 = 0.  eps(0) = E - rho B + Psi >= -1/2 - (eta + C) p^2 (A4),
    then drift (A2): eps(t) >= -1/2 - (eta + C) p^2 - 19.9 K3 p^3 >= -1/2 - C' p^2."""
    with given(
        p > 0,
        p <= 1,
        b0 >= 0,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        -HALF - eta * p * p <= E,
        nrB >= b0 * p * p,
        Psi >= -C * p * p,
        e0f == E + nrB + Psi,
        et >= e0f - exact("199/10") * K3 * p * p * p,
        example=[
            et == 0,
            e0f == 0,
            E == 0,
            nrB == 0,
            Psi == 0,
            b0 == 0,
            C0 == 0,
            eta == 0,
            C == 0,
            K3 == 0,
            p == 1,
            Cp == 0,
        ],
    ):
        return show(
            et >= -HALF - Cp * p * p,
            using=[b0 * p * p, exact("199/10") * K3 * p * p * (1 - p), C0 * p * p],
        )


@theorem
def the_inner_floor_b_prime():
    """(b'): on every safe prefix, from the hit (3*) at the anchor and the drift,
    eps >= -1/2 - C' p^2.  The cover, the three cases, and the assembled arithmetic; the
    leaf statements (3*) and drift are the given hypothesis A1/A2 of
    r3-k7-clock-inner-floor-assembly, and (3*) is supplied for every spin by
    `sorry_single_clock_hit`."""
    return (
        the_three_cases_cover_every_time()
        and the_window_is_below_19_9()
        and the_anchor_window_in_case_one_ends_before_T()
        and the_anchor_window_in_case_two_ends_before_T()
        and the_floor_at_an_anchor()
        and case_one_t_is_its_own_anchor()
        and case_two_anchor_t_minus_19_9()
        and case_three_short_prefix_anchor_zero()
        and eps_is_at_least_minus_half_minus_c0_p_cubed()
    )


@theorem
def the_two_clock_cover_assembly():
    """The lemma: the hit (3*) for every spin (through the two branch clocks, the |s0| >= 1/2
    side closed by the tau clock) and the inner floor (b')."""
    return the_cover_is_met() and the_inner_floor_b_prime()


# --------------------------------------- S1: the fixed-h0 comparison is the wrong reference


@theorem
def the_fixed_h0_sturm_comparison_is_too_weak():
    """A Sturm comparison of the angular Binet system with the FIXED-h0 Kepler reference gives a
    genuine periapsis when the forcing integral W1 = int |G| d phi is below R0 = e0/h0^2.  On the
    Binet branch e0^2 <= 3/4, so R0^2 <= 12 ((3/4)/(1/4)^2 = 12).  The available bound on W1 is of
    order 3.55 (its square 12.64 > 12), so this comparison does NOT establish the periapsis: the
    fixed-h0 reference is too weak.  (SUPERSEDED as an obstruction: the convexity comparison on
    the oscillating tau clock closes it outside the window --
    the_angular_clock_closes_outside_the_window.  Kept as the record that the fixed-h0 route
    fails.)"""
    u = unknown("u")
    with given(u >= 0, u <= exact("3/4"), example=[u == exact("3/4")]):
        return (
            show(
                u <= 12 * (1 - u) * (1 - u),
                using=[12 * (exact("3/4") - u) * (exact("4/3") - u)],
            )
            and exact("12") < exact("3555/1000") ** 2
        )


@theorem
def the_window_is_the_precise_obstruction():
    """The convexity argument's own hypothesis fails exactly in the window and for e0 <= 392
    lambda.  For a in (2 pi/3, pi) the comparison minimum tau_m = a + pi lies in (5 pi/3, 2 pi),
    so the convex arc sticks above 2 pi and the right endpoint r_tau(2 pi) = e0 sin a +
    delta_tau(2 pi) is not signed by the bounds once e0 sin a <= 4M lambda; and for e0 <= 392
    lambda the convexity threshold e0/2 - 5M lambda > 0 itself fails.  Both are named:
    `sorry_angular_clock_hit`.  Scalars: 5M lambda = 196 lambda."""
    return (
        the_fixed_h0_sturm_comparison_is_too_weak()
        and exact("196/1000") == (M + FOUR_M) * LAM
        and sorry_angular_clock_hit()
    )


# Prints:
#
#     h4-k7-clock-two-clock-cover: scalar checks pass (cover, branch hits, angular-clock region,
#     timing obstruction, fold, theta, cubic, floor)
#
@main
def main():
    print(
        "h4-k7-clock-two-clock-cover: scalar checks pass (cover, branch hits, angular-clock "
        "region, timing obstruction, fold, theta, cubic, floor)"
    )
