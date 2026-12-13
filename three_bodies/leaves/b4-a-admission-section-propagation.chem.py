"""Leaf b4-a-admission-section-propagation: the section map at the first return.

Serves node A (residual a-admission-r7). Kind: reduction, with a corrected positive part.
This file is the exact-arithmetic core; the hand proof is the .md beside it.

What is shown here:

  (P) The integral saturation Omega* = { c : for all y in Sigma, I(y) = c => y in Omega }
      propagates to EVERY section return: a first integral is carried unchanged through the
      flow, so the saturated test holds at every return once it holds at the start. This is
      a7's Theorem 1, extended from one application of Phi to all of them (no new dynamics).

  (L) The first crossing of the section g = 0 is LOCALISED to any precision by an explicit
      modulus that uses NO separation from Omega, under a hypothesis strictly WEAKER than
      the whole-window monotonicity of the sibling leaf: it is enough that g be certified
      < 0 on the closed prefix [0, t-], that g(t+) > 0 at some t+ > t- (a negative prefix
      plus a sign change, which gives the FIRST zero), and that g' >= m > 0 on the BRACKET
      [t-, t+] (the input interval Newton needs). A critical point of g inside the window is
      allowed.

What is named as an honest obstruction:

  (O1) The localisation is a SEMI-decision, not a decision. It halts when a crossing is
      certified in a finite window and never halts on "no crossing ever" (the whole-future
      S2/M0 question). The previous leaf called the procedure a "semi-decision in the
      separation delta"; that misses this second, purely geometric half.
  (O2) The exit state (transversal vs grazing) and the boundary test Phi(x0) in bd Omega
      are decided IFF a positive separation is certified; at exact equality no enclosure
      rule decides (p2 N1). The equality is the named open statement H-bd.

Joins made by reading (no program checks them; the three named sorries below):

  J2. The corrected validated-integration width estimate
      (r2-g10-textbook-validated-enclosure-width, READ): w(X_N) <= Gamma theta with
      theta = delta0 + N eps + C h^p T and Gamma = exp(Lam T) = exp(L T) exp(T(D h^p + K rho)),
      Lam = L + D h^p + K rho, under the guard exp(Lam T) theta <= rho. The naive bound
      exp(LT)(delta + N eps + C h^p T) is FALSE there; the usable form needs N eps -> 0.
      The SOUND enclosure and its width, and the elementary Lipschitz-in-time bound
      |phi_t1 - phi_t2| <= M |t1 - t2|, are both its content. Sorry
      `the_section_box_localisation_modulus`.
  J3. Interval Newton on a bracket [t-, t+] containing the first zero, with g' >= m > 0 on
      the BRACKET (not the whole window): t* in X_k, width(X_k) <= (t+ - t-)/2^k
      (r2-g10-textbook-interval-newton-crossing T0-T6, READ; MVT/IVT are its sorries).
      Sorry `interval_newton_localises_the_first_crossing`.
  J4. a1 to a4 (sign of an algebraic number) and a6 (Tarski-Seidenberg) are used as stated
      in their files, not re-proved here.
  J5. Archimedes: 2^k passes every bound (the modulus witness count exists); used through
      ``for_each_n``.

No outside source was read. No float run is used. Nothing rests on an unread source.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------
# Part 1. The integral saturation propagates to every return (no enclosure).
# ---------------------------------------------------------------------------------------

c, a = unknown("c"), unknown("a")


@theorem
def the_invariant_and_its_test_are_carried_through_every_return():
    """c is the value of a first integral (E, or |L|^2 in the toy); a = 1 records that the
    saturated test "c >= k" holds. A section return advances the state but leaves the
    integral value and the test unchanged, so an admitted start is admitted at every
    return, whatever the return index. This is the (P) core: nothing but conservation."""
    return repeats(
        [(c, c), (a, a)],
        start=[(c, 7), (a, 1)],
        keeps=[c >= 4, a == 1],
    )


def angular_momentum_sq(x, y, u, w):
    """Planar Kepler toy: |L|^2 = (x w - y u)^2, rational at a rational state."""
    v = x * w - y * u
    return v * v


@theorem
def the_toy_saturation_is_decided_at_the_start():
    """Toy Omega* = {c : c >= 4} (integral-only). The start (2,0,0,3/2) has |L|^2 = 9 >= 4,
    so it is admitted; (1,0,0,1) has |L|^2 = 1 < 4, so it is not. Both are exact integer
    comparisons, decided at the start by a6 plus the a1-a4 arithmetic."""
    admitted = angular_momentum_sq(exact("2"), exact("0"), exact("0"), exact("3/2"))
    refused = angular_momentum_sq(exact("1"), exact("0"), exact("0"), exact("1"))
    return admitted >= exact("4") and not (refused >= exact("4"))


# ---------------------------------------------------------------------------------------
# Part 2. The corrected localisation: a negative prefix plus a sign change suffices.
# ---------------------------------------------------------------------------------------

d, gpre, gtp = unknown("d"), unknown("gpre"), unknown("gtp")


@theorem
def a_certified_negative_prefix_pins_the_first_crossing():
    """The corrected hypothesis. If g is certified <= -d < 0 on the closed prefix [0, t-]
    (gpre stands for its sup there) and certified >= d > 0 at t+, then g < 0 on the prefix
    and g > 0 at t+: a sign change, and because the whole prefix is strictly negative the
    change brackets the FIRST zero. No monotonicity on the whole window is used, so a
    critical point of g inside it is allowed."""
    with given(d > 0, gpre <= -d, gtp >= d):
        return show(gpre < 0) and show(gtp > 0)


@theorem
def a_critical_point_before_the_crossing_kills_whole_window_monotonicity():
    """Concrete witness that the sibling's hypothesis is strictly stronger. Take
    g(t) = t^3 - 3 t - 1 on [0, 2]. Then g(0) = -1 < 0, the critical point t = 1 has
    g(1) = -3 < 0 with the slope there 0, g is convex (g'' = 6 t >= 0 at 0),
    g(7/5) = -307/125 < 0, and g(2) = 1 > 0. So g < 0 on [0, 7/5] and the first zero lies
    in [7/5, 2], yet the slope vanishes at t = 1 inside the window, so no m > 0 has
    g' >= m on [0, 2]. The corrected localisation still localises the crossing; the
    whole-window monotonicity does not exist here. All values are exact rationals."""
    g0 = exact("0") ** 3 - 3 * exact("0") - 1
    g1 = exact("1") ** 3 - 3 * exact("1") - 1
    g2 = exact("2") ** 3 - 3 * exact("2") - 1
    g75 = exact("7/5") ** 3 - 3 * exact("7/5") - 1
    slope_at_1 = 3 * exact("1") ** 2 - 3
    convexity_at_0 = 6 * exact("0")
    return (
        g0 < 0
        and g1 < 0
        and g75 < 0
        and g2 > 0
        and g75 < g2
        and slope_at_1 == 0
        and not (slope_at_1 > 0)
        and convexity_at_0 >= 0
    )


xi, ck, w, T = unknown("xi"), unknown("ck"), unknown("w"), unknown("T")


@theorem
def the_crossing_time_modulus_needs_no_separation():
    """Interval Newton gives width(X_k) <= T/2^k, modelled as w * ck <= T with ck = 2^k.
    If the count also passes T/xi (xi * ck >= T) then w <= xi. So a crossing-time
    separation xi is reached at the explicit count ck = 2^k with xi ck >= T. NO separation
    from Omega and NO boundary distance appears: the crossing geometry is decided on its
    own."""
    with given(xi > 0, ck > 0, w >= 0, T >= 0, xi * ck >= T, w * ck <= T):
        return show(w <= xi)


L, wX, wB = unknown("L"), unknown("wX"), unknown("wB")


@theorem
def the_section_point_modulus_needs_no_separation():
    """The section-point box is Lipschitz in the time bracket, wB <= L wX (L = the speed
    bound M). From wX ck <= T and xi ck >= L T follows wB <= xi. So a section-point
    separation xi is reached at the count with xi ck >= L T. Again no separation from
    Omega is used; this and the previous theorem are why the crossing geometry is decided
    separation-free."""
    with given(
        xi > 0,
        ck > 0,
        L >= 0,
        wX >= 0,
        wB >= 0,
        wB <= L * wX,
        wX * ck <= T,
        xi * ck >= L * T,
    ):
        return show(wB <= xi)


# ---------------------------------------------------------------------------------------
# Part 3. The separation dichotomy: a positive margin decides; equality decides nothing.
# ---------------------------------------------------------------------------------------

p, b, half, delta = unknown("p"), unknown("b"), unknown("half"), unknown("delta")
lo, hi = unknown("lo"), unknown("hi")


@theorem
def separation_puts_the_box_on_one_side():
    """The section point is at p, the boundary at b, and dist = delta > 0. A box of width
    wbox < delta around p, with p >= b + delta, has lower end lo = p - wbox/2 strictly above
    b. So a positive separation decides which side the box is on; a6 then reads
    membership."""
    wbox = unknown("wbox")
    with (
        given(wbox > 0, delta > 0, p >= b + delta),
        given(
            wbox < delta,
            lo == p - wbox / 2,
            example=[p == 3, b == 1, delta == 1, wbox == 1 / 2, lo == 11 / 4],
        ),
    ):
        return show(lo > b)


@theorem
def a_box_around_the_boundary_straddles_it():
    """When the section point is ON the boundary (p == b), every box of width w > 0 has
    lo < b < hi. No width shrinks the two sides away, so no enclosure decides equality.
    This is the scalar core of the open boundary case and of p2-N1."""
    with (
        given(w > 0, p == b),
        given(
            lo == p - w / 2,
            hi == p + w / 2,
            example=[p == 0, b == 0, w == 1, lo == -1 / 2, hi == 1 / 2],
        ),
    ):
        return show(lo < b) and show(hi > b)


@theorem
def a_larger_margin_needs_no_more_steps():
    """If a box is decided against a margin d2 (w < d2) it is decided against every larger
    margin d1 >= d2 (w < d1): the modulus is non-increasing in the margin."""
    d1, d2 = unknown("d1"), unknown("d2")
    with given(w < d2), given(d2 <= d1, example=[w == 0, d2 == 1, d1 == 2]):
        return show(w < d1)


gdot, m, wd = unknown("gdot"), unknown("m"), unknown("wd")


@theorem
def transversality_margin_separates_from_grazing():
    """The exit state is the sign of g'(tau). If the enclosure of g' has a lower bound
    m > 0 on the bracket, then g' >= m, so the crossing is transversal and cannot be a
    graze (g' = 0): any box of width wd < m keeps a strict positive sign. So a certified
    transversality margin decides the exit state; the graze is separated from the true
    value by m."""
    with given(m > 0, gdot >= m), given(wd < m, wd > 0, example=[m == 1, gdot == 2, wd == 1 / 2]):
        return show(gdot - wd > 0)


@theorem
def the_procedure_branches_by_the_separation():
    """Take cases on the separation delta of the section point from the boundary.
    delta > 0: a box of half-width below delta, on the side p >= bnd + delta, is decided
    (separation_puts_the_box_on_one_side). delta <= 0: the equality / undecided path,
    where no width decides (part 3, and the named open statement). The branch is total; the
    equality branch is the open H-bd statement. This program branch establishes only
    totality: on delta <= 0 it returns show(True), so the equality-branch content is carried
    by a_box_around_the_boundary_straddles_it, not by this branch."""
    pt, bnd = unknown("pt"), unknown("bnd")
    if delta > 0:
        with (
            given(half > 0),
            given(
                half < delta,
                pt >= bnd + delta,
                example=[delta == 1, pt == 3, bnd == 1, half == 1 / 2],
            ),
        ):
            return show(pt - half > bnd)
    return show(True)


# ---------------------------------------------------------------------------------------
# Part 4. The semi-decision obstruction (O1): the negative side never terminates.
# ---------------------------------------------------------------------------------------

T1w, T2w, tau = unknown("T1"), unknown("T2"), unknown("tau")


@theorem
def a_crossing_in_a_window_survives_every_larger_window():
    """Window monotonicity. If the first crossing is localised inside [0, T1] and
    T1 <= T2, it is localised inside [0, T2]. Enlarging the window never revokes a
    certificate, so the positive side of the search is sound."""
    with given(tau <= T1w, T1w <= T2w):
        return show(tau <= T2w)


@theorem
def a_failed_window_does_not_forbid_a_later_crossing():
    """The negative side never terminates. A window [0, T1] with g certified < 0
    throughout (no crossing) and a crossing at tau with T1 < tau <= T2 both hold. So "no
    crossing in [0, T1]" is compatible with a crossing later: the search can never
    conclude "no crossing ever" from finitely many windows. This is the (O1) half of the
    obstruction, and is exactly the whole-future S2/M0 question."""
    gT1 = unknown("gT1")
    with given(gT1 < 0, T1w < tau, tau <= T2w, T1w <= T2w):
        return show(T1w < T2w)


# ---------------------------------------------------------------------------------------
# Part 5. The limiting width is zero (Archimedes; the modulus witness exists).
# ---------------------------------------------------------------------------------------

eps, wlim, Tlim = unknown("eps"), unknown("wlim"), unknown("Tlim")
count = unknown("2^k", above=0)


@theorem
def the_limiting_width_is_zero():
    """If the width obeys w * count <= T for every count = 2^k and the width is
    nonnegative, then for each eps > 0 the count can be taken so large that
    eps * count >= T, and then w <= T/count <= eps. This is Archimedes and is the
    existence half of the modulus (the search for the count halts)."""
    with given(eps > 0, wlim >= 0):
        return for_each_n(
            count,
            wlim <= eps,
            each=[wlim * count <= Tlim],
            large=[eps * count - Tlim >= 0],
            example=[eps == 1, wlim == 0, Tlim == 1, count == 2],
        )


# ---------------------------------------------------------------------------------------
# Part 6. Named steps not shown (the standard analysis, and the open boundary equality).
# ---------------------------------------------------------------------------------------


@theorem
def the_section_box_localisation_modulus():
    """J2. Validated Taylor steps of order p and size h = T/N on a certified collision-free
    window give a SOUND box containing the true flow, with the CORRECTED width
    (r2-g10-textbook-validated-enclosure-width Theorem 4, READ):
    w(X_N) <= Gamma theta, theta = delta0 + N eps + C h^p T,
    Gamma = exp(Lam T) = exp(L T) exp(T(D h^p + K rho)), Lam = L + D h^p + K rho,
    under the guard exp(Lam T) theta <= rho. With delta0 = 0, eps = h^2, N = T/h:
    theta = T^2/N + C T^{p+1}/N^p <= (T^2 + C T^{p+1})/N, so the explicit modulus
    N*(xi) = max(N_guard, ceil(2 Gbar (T^2 + C T^{p+1})/xi)) gives w <= xi for N >= N*(xi)
    with Gbar = exp(T(L + 2D + K r)) a constant (h <= 1, rho <= r/2). The naive bound
    exp(LT)(delta + N eps + C h^p T) is FALSE (its section 2 counterexample). The sound
    enclosure, its width, and the elementary Lipschitz-in-time bound wB <= M wX are its
    content."""
    return sorry(
        "J2: r2-g10-textbook-validated-enclosure-width Theorem 4 (read); its S0, S1, S3,"
        " J4 are its own sorries"
    )


@theorem
def interval_newton_localises_the_first_crossing():
    """J3. Let [t-, t+] contain the first zero t* of g, with g' >= m > 0 on the BRACKET
    [t-, t+] (not the whole window; the first-ness comes from the negative-prefix
    certificate of part 2, which is where the sibling leaf placed the stronger hypothesis).
    Then interval Newton gives t* in X_k with width(X_k) <= (t+ - t-)/2^k, quadratically
    when the derivative enclosure is Lipschitz in the interval
    (r2-g10-textbook-interval-newton-crossing T0-T6, READ; its MVT and IVT are its
    sorries)."""
    return sorry(
        "J3: r2-g10-textbook-interval-newton-crossing T0-T6 (read); MVT/IVT are its sorries"
    )


@theorem
def transcendental_boundary_equality_is_open():
    """H-bd, the exact open statement (a7 boundary_equality_for_transcendental_images). A
    section point Phi(x0) on the boundary of Omega, where that boundary is not given by an
    exact integral, makes dist(Phi(x0), bd Omega) = 0 an equality between a value of the
    flow and a number; likewise a tangential first crossing makes g'(t*) = 0 such an
    equality. No shrinking enclosure decides it (part 3: a box around the boundary has both
    signs), and the a1-a4 exact arithmetic does not reach a transcendental value. Whether a
    RATIONAL start can have such a point is open. This is named, not asserted. (The integral
    part of the boundary is decided exactly at the start by a6 plus a1-a4, since
    I(Phi(x0)) = I(x0) is a value at the rational start; that part is Theorem P's input and
    is not the open one.)"""
    return sorry(
        "OPEN H-bd: a rational start with a transcendental boundary equality or tangential"
        " first crossing; a7 boundary_equality_for_transcendental_images; p2-N1"
    )
