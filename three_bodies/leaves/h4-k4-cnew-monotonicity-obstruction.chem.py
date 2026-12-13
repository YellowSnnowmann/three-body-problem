"""Lemma h4-k4-cnew-monotonicity-obstruction (round 4): on the p-neighbourhood of the
saddles phi in pi Z the per-circuit increment of v* has no region-wide sign, the sharp
sign threshold is Lambda |X Y1| = M_r p, and there is a genuine band ORBIT along which the
increment takes both signs, so v* is not per-circuit monotone along it.

What this program checks (elementary real arithmetic, one sincos rearrangement, one exact
existence arithmetic, one two-section orbit step):

  1. sign-forced strips (sharp threshold).  From the row (R): |D - p^2 L s| <= M p^3,
     with s = X Y1 and L = Lambda > 0, the true increment D is > 0 wherever L s > M p and
     < 0 wherever L s < -M p.  The Caps {M p < L s < 2 M p}, {-2 M p < L s < -M p} lie
     strictly inside the window {|L s| < 2 M p}, so D takes both signs on the window.
  2. the core forces no sign, and the threshold is sharp.  On L |s| <= M p the row bounds
     both signs, |D| <= 2 M p^3; and at EVERY core point L |s| < M p the two extremal
     remainders give one positive and one negative increment, so no sign is forced and the
     threshold M p cannot be lowered.
  3. comparability.  On the whole window |p^2 L s| < 2 M p^3: the leading term is at most a
     factor two above the error M p^3, so neither dominates.
  4. existence (sharp, and the previous value form).  The band allows |A| in [d, 1-d], so
     |s| = |X Y1| ranges over [0, (1-d)^2/2].  The open caps meet it iff 2 M p < L (1-d)^2.
  5. the orbit-level failure (new).  One orbit, one section in the open negative strip and
     one in the open positive strip, has increments of opposite sign: D_a < 0 < D_b.  The
     reduced slow field phi' = v, v' = L X Y1 (note 183 (5)) has a rotating orbit whose
     s = X Y1 reaches +-|A|^2/2; since |A| >= d and 2 M p < d^2 L that is beyond the strip
     edges, so such an orbit exists in the band.  This is the orbit-level obstruction.
  6. the computed p^5 v term.  D - D' = p^3 t + e with |e| <= C p^4 and t = Theta (v-v'):
     the sign of the v-difference is the sign of t once |t| > C p.  So the increment is not
     a function of the slow data s alone.
  7. the phase reading.  X Y1 = (r2/2) sin 2 delta, and 8/3 < pi.

It does NOT check:
  * the row (R) itself: it is the hypothesis, taken from r3-k4-cnew-rows (status reduced);
  * the computed structure D = p^2 L s + p^3 (v Theta + R_1) + O(p^4): read from
    h4-k4-cnew-row4-v-completion (J-sources, J-kappa) and r3-k4-cnew-rows section 7;
  * the existence of the rotating band orbit (J-rot): read from note 183 (5) and (2), a
    join, not proved here; the program checks only the arithmetic that the rotating orbit's
    s = |A|^2/2 lies beyond the strip edges once 2 M p < d^2 L;
  * Jordan's inequality sin x >= 2 x/pi on [0, pi/2]: proved by hand in the markdown;
  * the physical v_old = v* + O(p^5) passage and its non-monotonicity
    (r3-k4-cnew-section-shift section 7, read).
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The sign-forced strips, and the window that contains them.
#    (R): |D - p^2 L s| <= M p^3.  Where L s > M p the leading term beats the error;
#    where L s < -M p it loses with the opposite sign.
# ---------------------------------------------------------------------------


@theorem
def above_the_sharp_threshold_the_increment_is_positive():
    """L,M,p > 0, D - p^2 L s >= -M p^3, L s > M p  =>  D > 0."""
    L, M, p, s, D = unknown("L"), unknown("M"), unknown("p"), unknown("s"), unknown("D")
    with given(
        L > 0,
        M > 0,
        p > 0,
        D - p**2 * L * s >= -M * p**3,
        L * s > M * p,
    ):
        return show(D > 0)


@theorem
def below_the_sharp_threshold_the_increment_is_negative():
    """L,M,p > 0, D - p^2 L s <= M p^3, L s < -M p  =>  D < 0."""
    L, M, p, s, D = unknown("L"), unknown("M"), unknown("p"), unknown("s"), unknown("D")
    with given(
        L > 0,
        M > 0,
        p > 0,
        D - p**2 * L * s <= M * p**3,
        L * s < -M * p,
    ):
        return show(D < 0)


@theorem
def the_sign_forced_caps_lie_strictly_inside_the_window():
    """M,p > 0  =>  M p < 2 M p: the caps {M p < L s < 2 M p} and {-2 M p < L s < -M p}
    are nonempty open parts of the window {|L s| < 2 M p}."""
    M, p = unknown("M"), unknown("p")
    with given(M > 0, p > 0):
        return show(M * p < 2 * M * p)


# ---------------------------------------------------------------------------
# 2. On the core band L |s| <= M p the row forces no sign, and the threshold is sharp:
#    every strictly interior core point admits both a positive and a negative increment.
# ---------------------------------------------------------------------------


@theorem
def the_core_band_forces_no_sign():
    """|D - p^2 L s| <= M p^3 and |L s| <= M p  =>  D <= 2 M p^3 and -D <= 2 M p^3.
    The row bounds the increment above and below by the same 2 M p^3: no sign is forced."""
    L, M, p, s, D = unknown("L"), unknown("M"), unknown("p"), unknown("s"), unknown("D")
    with given(
        L > 0,
        M > 0,
        p > 0,
        L * s <= M * p,
        -L * s <= M * p,
        D - p**2 * L * s <= M * p**3,
        p**2 * L * s - D <= M * p**3,
    ):
        return show(2 * M * p**3 >= D) and show(2 * M * p**3 >= -D)


@theorem
def the_core_admits_a_positive_increment():
    """M,p > 0 and L s > -M p  =>  D := p^2 L s + M p^3 obeys |D - p^2 L s| = M p^3 and
    D > 0.  The upper extremal remainder realises a positive increment in the core."""
    L, M, p, s = unknown("L"), unknown("M"), unknown("p"), unknown("s")
    with given(L > 0, M > 0, p > 0, L * s > -M * p):
        D = p**2 * L * s + M * p**3
        return show(D > 0) and show(D - p**2 * L * s == M * p**3)


@theorem
def the_core_admits_a_negative_increment():
    """M,p > 0 and L s < M p  =>  D := p^2 L s - M p^3 obeys |D - p^2 L s| = M p^3 and
    D < 0.  The lower extremal remainder realises a negative increment in the core."""
    L, M, p, s = unknown("L"), unknown("M"), unknown("p"), unknown("s")
    with given(L > 0, M > 0, p > 0, L * s < M * p):
        D = p**2 * L * s - M * p**3
        return show(D < 0) and show(p**2 * L * s - D == M * p**3)


@theorem
def the_leading_term_is_comparable_to_the_error_on_the_whole_window():
    """On |L s| < 2 M p the leading term obeys |p^2 L s| < 2 M p^3: at most a factor two
    above the error M p^3, so neither term dominates."""
    L, M, p, s = unknown("L"), unknown("M"), unknown("p"), unknown("s")
    with given(L > 0, M > 0, p > 0, L * s < 2 * M * p, -L * s < 2 * M * p):
        return show(p**2 * L * s < 2 * M * p**3) and show(p**2 * L * (-s) < 2 * M * p**3)


# ---------------------------------------------------------------------------
# 3. Existence.  The band allows |A| in [d, 1-d], so |s| = |X Y1| ranges over
#    [0, (1-d)^2/2].  The open caps meet that range iff 2 M p < L (1-d)^2 (sharp);
#    the value form 3 M p/L <= (1-d)^2 implies it (sufficient, not sharp).
# ---------------------------------------------------------------------------


@theorem
def the_open_caps_are_nonempty_when_two_Mp_is_below_the_bound():
    """0<d<1/2, M,L,p > 0, 2 M p < L (1-d)^2  =>  M p < L (1-d)^2/2.
    The inner edge of the +cap (L s = M p) is strictly below the largest attainable
    L |s| = L (1-d)^2/2, so the open cap meets the band."""
    d, M, L, p = unknown("d"), unknown("M"), unknown("L"), unknown("p")
    with given(d > 0, d < 1 / 2, M > 0, L > 0, p > 0, 2 * M * p < L * (1 - d) ** 2):
        return show(M * p < L * (1 - d) ** 2 / 2)


@theorem
def corrected_existence_condition():
    """0<d<1/2, M,L,p > 0, p <= (1-d)^2 L/(3M)  =>  3 M p/L <= (1-d)^2.
    The value-form condition: a band point with |s| = 3 M p/(2 L) exists."""
    d, M, L, p = unknown("d"), unknown("M"), unknown("L"), unknown("p")
    with given(d > 0, d < 1 / 2, M > 0, L > 0, p > 0, p * 3 * M <= (1 - d) ** 2 * L):
        return show(3 * M * p / L <= (1 - d) ** 2)


@theorem
def the_value_form_implies_the_sharp_cap_form():
    """0<d<1, M,L,p > 0, 3 M p <= L (1-d)^2  =>  2 M p < L (1-d)^2.
    The value form 3 M p/L <= (1-d)^2 is a sufficient sub-case of the sharp cap form."""
    d, M, L, p = unknown("d"), unknown("M"), unknown("L"), unknown("p")
    with given(d < 1, M > 0, L > 0, p > 0, 3 * M * p <= L * (1 - d) ** 2):
        return show(2 * M * p < L * (1 - d) ** 2)


@theorem
def the_old_d_squared_condition_is_sufficient_but_not_sharp():
    """0<d<1/2  =>  d^2 <= (1-d)^2.  Hence p <= d^2 L/(3M) implies the corrected condition;
    the corrected condition is strictly weaker (allows larger p)."""
    d = unknown("d")
    with given(d > 0, d < 1 / 2):
        return show(d**2 <= (1 - d) ** 2)


@theorem
def the_old_condition_implies_the_corrected_one():
    """0<d<1/2, M,L,p > 0, d^2 <= (1-d)^2, p <= d^2 L/(3M)  =>  p <= (1-d)^2 L/(3M)."""
    d, M, L, p = unknown("d"), unknown("M"), unknown("L"), unknown("p")
    with given(
        d > 0,
        d < 1 / 2,
        M > 0,
        L > 0,
        p > 0,
        d**2 <= (1 - d) ** 2,
        p * 3 * M <= d**2 * L,
    ):
        return show(p * 3 * M <= (1 - d) ** 2 * L)


@theorem
def the_both_signs_value_is_attainable_when_r2_is_large_enough():
    """r2 L >= 3 M p  =>  2 (3 M p/(2 L)) <= r2, i.e. |s| = 3 M p/(2 L) <= r2/2 with
    r2 = |A|^2.  This is the per-|A| form of the corrected condition."""
    L, M, p, r2 = unknown("L"), unknown("M"), unknown("p"), unknown("r2")
    with given(L > 0, M > 0, p > 0, r2 * L >= 3 * M * p):
        return show(2 * (3 * M * p / (2 * L)) <= r2)


# ---------------------------------------------------------------------------
# 4. The orbit-level failure (new).  One orbit, a section in each open strip, gives
#    increments of opposite sign.  The rotating band orbit supplies both sections.
# ---------------------------------------------------------------------------


@theorem
def two_strips_on_one_orbit_force_opposite_increments():
    """One orbit, sections x_a with L s_a < -M p and x_b with L s_b > M p.  (R) at each
    gives D_a < 0 < D_b: the increment takes both signs along the orbit, so v* is not
    per-circuit monotone along it."""
    L, M, p, sa, sb, Da, Db = (
        unknown("L"),
        unknown("M"),
        unknown("p"),
        unknown("sa"),
        unknown("sb"),
        unknown("Da"),
        unknown("Db"),
    )
    with given(
        L > 0,
        M > 0,
        p > 0,
        Da - p**2 * L * sa <= M * p**3,
        L * sa < -M * p,
        Db - p**2 * L * sb >= -M * p**3,
        L * sb > M * p,
        example=[L == 1, M == 1, p == 1 / 2, sa == -2, sb == 2, Da == -1, Db == 1],
    ):
        return show(Da < 0) and show(Db > 0)


@theorem
def the_rotating_orbit_maximum_is_at_least_d_squared_halves():
    """|A| >= d > 0  =>  |A|^2/2 >= d^2/2.  The reduced field's rotating orbit reaches
    s = +-|A|^2/2, hence at least +-d^2/2 (note 183 (5), a read join)."""
    a, d = unknown("a"), unknown("d")
    with given(a >= d, d > 0):
        return show(a**2 / 2 >= d**2 / 2)


@theorem
def the_rotating_orbit_reaches_the_strips_when_p_is_small():
    """0<d<1, M,L,p > 0, 2 M p < d^2 L  =>  d^2/2 > M p/L: since the rotating orbit's
    s = |A|^2/2 >= d^2/2 exceeds M p/L, its two turning points lie in the two open strips
    {|L s| > M p}, one on each side."""
    d, M, L, p = unknown("d"), unknown("M"), unknown("L"), unknown("p")
    with given(d > 0, d < 1, M > 0, L > 0, p > 0, 2 * M * p < d**2 * L):
        return show(d**2 / 2 > M * p / L)


# ---------------------------------------------------------------------------
# 5. The computed p^5 v term.  D = p^2 L s + p^3 (v Theta + R_1) + O(p^4), so the
#    v-difference is D(v) - D(v') = p^3 Theta (v-v') + e with |e| <= C p^4.  Its sign is
#    the sign of Theta (v-v') once |Theta (v-v')| > C p: the increment is not a function
#    of the phase s alone.
# ---------------------------------------------------------------------------


@theorem
def the_v_difference_is_positive_when_Theta_delta_beats_the_remainder():
    """p,C > 0, D - D' = p^3 t + e, e >= -C p^4, t > C p  =>  D - D' > 0."""
    p, C, t, e, D, Dp = (
        unknown("p"),
        unknown("C"),
        unknown("t"),
        unknown("e"),
        unknown("D"),
        unknown("Dp"),
    )
    with given(
        p > 0,
        C > 0,
        t > C * p,
        e >= -C * p**4,
        D - Dp == p**3 * t + e,
        example=[p == 1, C == 1, t == 2, e == 0, D == 2, Dp == 0],
    ):
        return show(D - Dp > 0)


@theorem
def the_v_difference_is_negative_when_minus_Theta_delta_beats_the_remainder():
    """p,C > 0, D - D' = p^3 t + e, e <= C p^4, t < -C p  =>  D - D' < 0."""
    p, C, t, e, D, Dp = (
        unknown("p"),
        unknown("C"),
        unknown("t"),
        unknown("e"),
        unknown("D"),
        unknown("Dp"),
    )
    with given(
        p > 0,
        C > 0,
        t < -C * p,
        e <= C * p**4,
        D - Dp == p**3 * t + e,
        example=[p == 1, C == 1, t == -2, e == 0, D == -2, Dp == 0],
    ):
        return show(D - Dp < 0)


# ---------------------------------------------------------------------------
# 6. The phase reading: X Y1 = (r2/2) sin 2 delta, and 8/3 < pi.
# ---------------------------------------------------------------------------


@theorem
def X_Y1_is_half_r2_sin_two_delta():
    """X = r cos phi, Y1 = r sin phi, sin^2 + cos^2 = 1, sin 2 phi = 2 sin phi cos phi
    =>  X Y1 = (r^2/2) sin 2 phi.  With phi = pi n + delta and n an integer,
    sin 2 phi = sin 2 delta."""
    r, sp, cp, s2 = unknown("r"), unknown("sp"), unknown("cp"), unknown("s2")
    with given(
        sp**2 + cp**2 == 1,
        s2 == 2 * sp * cp,
        example=[r == 1, sp == 1, cp == 0, s2 == 0],
    ):
        X = r * cp
        Y = r * sp
        return show((r**2 / 2) * s2 == X * Y)


@theorem
def pi_exceeds_eight_thirds():
    """8/3 < pi, so 3 pi/4 > 2: the phase distance |delta| to a both-signs point is below
    3 pi M p/(4 L r2) < 2.36 M p/(L r2), the same order as the window width 2 M p/(L r2)."""
    return show(pi > 8 / 3)


# ---------------------------------------------------------------------------
# 7. The shrinking band.  If the row-4 constant grows like d^-k, the corrected
#    condition cannot hold once d is small enough.  Write m = d^k and w = m/p;
#    then M >= c/m forces w >= 3c/L.  With d = p^s this reads p^(sk-1) >= 3c/L.
# ---------------------------------------------------------------------------


@theorem
def a_power_growth_of_the_constant_empties_the_window():
    """0<d<1/2, M,L,p,c,m > 0, M >= c/m, p <= (1-d)^2 L/(3M)  =>  m/p >= 3c/L.
    With m = d^k and d = p^s this reads p^(sk-1) >= 3c/L: for sk > 1 the window is empty
    at small p.  Contrapositive: if m/p < 3c/L there is no both-signs section."""
    d, M, L, p, c, m = (
        unknown("d"),
        unknown("M"),
        unknown("L"),
        unknown("p"),
        unknown("c"),
        unknown("m"),
    )
    with given(
        d > 0,
        d < 1 / 2,
        M > 0,
        L > 0,
        p > 0,
        c > 0,
        m > 0,
        M * m >= c,
        p * 3 * M <= (1 - d) ** 2 * L,
    ):
        return show(m / p >= 3 * c / L)


# Prints:
#
#     Obstruction: v* has no region-wide per-circuit sign on |X Y1| < 2 M p/Lambda, and
#     a rotating band orbit has both signs of the increment.
#
@main
def report():
    print("Obstruction: v* has no region-wide per-circuit sign on |X Y1| < 2 M p/Lambda, and")
    print("a rotating band orbit has both signs of the increment.")
