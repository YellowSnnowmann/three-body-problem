"""Checks for b6-focus-p-p1-a1: the exact P1 child, its counterexample, and its scalar core.

Three independent blocks, all exact arithmetic (no float, no sorry).

1. The counterexample to "produce an outward crossing".  The collinear Euler relative
   equilibrium with masses (1, 3/4, 1) at x = (-1, 0), (0, 0), (1, 0), velocities
   (0, -1), (0, 0), (0, 1), G = 1, omega = 1: the centre of mass is 0, each acceleration
   is the centripetal one, the energy is -1, the smallest gap is 1, and R_1 = R_3 = 11/7
   while R_2 = 0.  Every R_k is below 2, so there is no outward crossing of R_k = S for
   any S >= 2, hence none for the P1 section S0 (which is far above 2).  This start is a
   rational classical solution with E < 0 and NOHIT at any d < 1.  It shows the child's
   existence clause is not a theorem about rational starts; it is the B/P decision.

2. The scalar core of the validated prefix.  Picard inclusion eps + h F <= rho, the
   contraction/uniqueness step, the interval-Newton sign test, and the box margins
   (gap loss, speed, step count) of the completeness proof.

3. The scalar core of the Taylor remainder and the exponential domination: the one-step
   width amplification, the discrete Gronwall induction step, the final width target, and
   the two critical-shot endpoint signs and the slow-shot contradiction.

Joins by reading, not checked here: that the rigid rotation with the stated initial data
is the global solution (rotational symmetry plus uniqueness of the ODE solution); that an
interval enclosure B of the state gives the scalar gap and speed bounds pair by pair; and
the passages of the P1/P2/P3 leaves cited in the markdown.  Notes 15 and 16 were not read
by me; they enter only through the sibling leaves, as the markdown says.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The counterexample: a rational bounded relative equilibrium.
# ---------------------------------------------------------------------------


@theorem
def the_counterexample_has_a_zero_centre_of_mass():
    """m = (1, 3/4, 1) at x = (-1, 0, 0), (0, 0, 0), (1, 0, 0): the x-centre of mass is 0."""
    return show((1 * (-1) + Frac(3, 4) * 0 + 1 * 1) / (1 + Frac(3, 4) + 1) == 0)


@theorem
def the_counterexample_accelerations_are_centripetal():
    """With G = 1 and omega = 1, each body's gravitational acceleration is -x_i, the
    centripetal value for unit angular velocity.  The gaps are 1, 2, 1."""
    return (
        show(Frac(3, 4) * (0 - (-1)) / 1**3 + 1 * (1 - (-1)) / 2**3 == 1)
        and show(1 * (-1 - 0) / 1**3 + 1 * (1 - 0) / 1**3 == 0)
        and show(1 * (-1 - 1) / 2**3 + Frac(3, 4) * (0 - 1) / 1**3 == -1)
        and show(1 * 1 == 1 * 1)
        and show(1**2 * 1 == 1)
    )


@theorem
def the_counterexample_energy_is_minus_one():
    """T = (1/2)(1*1 + (3/4)*0 + 1*1) = 1; U = -(3/4 + 1/2 + 3/4) = -2; E = -1 < 0."""
    return (
        show(Frac(1, 2) * (1 * 1 + Frac(3, 4) * 0 + 1 * 1) == 1)
        and show(1 * Frac(3, 4) / 1 + 1 * 1 / 2 + Frac(3, 4) * 1 / 1 == 2)
        and show(1 - 2 == -1)
        and show(-1 < 0)
    )


@theorem
def the_counterexample_has_no_gap_below_one():
    """r12^2 = 1, r13^2 = 4, r23^2 = 1: the smallest gap is 1, so NOHIT holds for d = 1/2."""
    return (
        show((0 - (-1)) ** 2 == 1)
        and show((1 - (-1)) ** 2 == 4)
        and show((1 - 0) ** 2 == 1)
        and show(Frac(1, 2) < 1)
    )


@theorem
def the_counterexample_far_body_radii_are_bounded():
    """R_1 = |x_1 - cm(2,3)| = 11/7, R_2 = |x_2 - cm(1,3)| = 0, R_3 = 11/7.
    All are below 2, so R_k = S has no crossing for every S >= 2."""
    return (
        show(0 - (Frac(3, 4) * 0 + 1 * 1) / (Frac(3, 4) + 1) == Frac(-4, 7))
        and show(-1 - Frac(4, 7) == Frac(-11, 7))
        and show((1 * (-1) + 1 * 1) / (1 + 1) == 0)
        and show((1 * (-1) + Frac(3, 4) * 0) / (1 + Frac(3, 4)) == Frac(-4, 7))
        and show(1 - Frac(-4, 7) == Frac(11, 7))
        and show(Frac(11, 7) < 2)
        and show(0 < 2)
    )


@theorem
def a_radius_kept_below_the_section_never_crosses():
    """If R = 11/7 for all t and S0 = 2, then R(t) != S0 for all t: the crossing premise of
    the child cannot be met on this start, at the section 2 or any larger S0."""
    R, S0 = unknown("R"), unknown("S0")
    with given(Frac(11, 7) == R, S0 == 2, example=[Frac(11, 7) == R, S0 == 2]):
        return show(R != S0) and show(R < S0)


# ---------------------------------------------------------------------------
# 2. The validated prefix: Picard, contraction, interval Newton, box margins.
# ---------------------------------------------------------------------------


@theorem
def the_picard_image_lies_in_the_ball():
    """eps + h F <= rho, with the start box of radius eps inside the ball of radius rho and
    the field bounded by F, puts X_0 + [0,h] f(B) inside B.  (h F <= rho alone does not.)"""
    eps = unknown("eps", above=0)
    h = unknown("h", above=0)
    F = unknown("F", above=0)
    rho = unknown("rho", above=0)
    with given(eps + h * F <= rho, example=[eps == 1, h == 1, F == 1, rho == 2]):
        return show(h * F <= rho - eps)


@theorem
def the_picard_contraction_gives_uniqueness():
    """If two curves in B differ by d >= 0, d <= (h L) d and h L < 1, then d = 0: the
    solution on the step is unique."""
    d = unknown("d")
    c = unknown("c")
    with given(d >= 0, c >= 0, d <= c * d, c < 1, example=[d == 0, c == Frac(1, 2)]):
        return show(d <= 0) and show(d >= 0)


@theorem
def the_box_margin_leaves_the_floor_strict():
    """eps <= delta/32 and rho = delta/16 give rho + eps <= 3 delta/32; with 2 sqrt 3 < 7/2
    the gap loss 2 sqrt 3 (rho + eps) is at most 21 delta/64 < delta/2, so gaps in B stay
    above d + delta/2."""
    delta = unknown("delta", above=0)
    with given(delta > 0, example=[delta == 1]):
        return (
            show(2 * Frac(7, 4) * (Frac(3, 32) * delta) == Frac(21, 64) * delta)
            and show(2 * Frac(7, 4) == Frac(7, 2))
            and show(Frac(21, 64) < Frac(1, 2))
            and show(Frac(3, 32) < Frac(1, 8))
        )


@theorem
def the_step_count_is_bounded_by_the_margin():
    """(steps - 1) h < T and h >= (delta/32)/F give steps < 32 F T/delta + 1."""
    steps = unknown("steps", above=0)
    h = unknown("h", above=0)
    T = unknown("T", above=0)
    F = unknown("F", above=0)
    delta = unknown("delta", above=0)
    with given(
        (steps - 1) * h < T,
        h >= delta / (32 * F),
        T > 0,
        F > 0,
        delta > 0,
        example=[steps == 2, h == 1, T == 2, F == 1, delta == 32],
    ):
        return show(steps < 32 * F * T / delta + 1)


@theorem
def a_positive_derivative_floor_gives_at_most_one_root():
    """g' >= m > 0 and two roots t1 < t2 give 0 = g(t2) - g(t1) >= m (t2 - t1) > 0."""
    m = unknown("m", above=0)
    t1, t2 = unknown("t1"), unknown("t2")
    with given(m > 0, t2 > t1, example=[m == 1, t1 == 0, t2 == 1]):
        return show(not (m * (t2 - t1) <= 0))


@theorem
def the_interval_newton_left_endpoint_is_negative():
    """g' >= m > 0, g(mc) > 0 and a < mc - g(mc)/m give g(a) <= g(mc) - m(mc - a) < 0."""
    ga, gmc, m, a, mc = (unknown(name) for name in ("g(a)", "g(mc)", "m", "a", "mc"))
    m = unknown("m", above=0)
    with given(
        m > 0,
        ga <= gmc - m * (mc - a),
        mc - gmc / m > a,
        example=[ga == -1, gmc == 1, m == 1, a == 0, mc == 2],
    ):
        return show(ga < 0)


@theorem
def the_interval_newton_right_endpoint_is_positive():
    """g' >= m > 0, g(mc) < 0 and b > mc - g(mc)/m give g(b) >= g(mc) + m(b - mc) > 0."""
    gb, gmc, m, b, mc = (unknown(name) for name in ("g(b)", "g(mc)", "m", "b", "mc"))
    m = unknown("m", above=0)
    with given(
        m > 0,
        gb >= gmc + m * (b - mc),
        b > mc - gmc / m,
        example=[gb == 1, gmc == -1, m == 1, b == 2, mc == 0],
    ):
        return show(gb > 0)


@theorem
def the_interval_newton_test_is_a_sign_change():
    """The two endpoint signs above straddle 0, so a root exists; strict monotonicity makes it
    unique.  Scalar form of the existence step: lo < 0 and hi > 0."""
    lo, hi = unknown("lo"), unknown("hi")
    with given(lo < 0, hi > 0, example=[lo == -1, hi == 1]):
        return show(lo < 0 and hi > 0)


@theorem
def a_tangent_crossing_has_no_strict_derivative_sign():
    """At a periapse exactly on the section, g' = 0, so the interval-Newton hypothesis g' > 0
    fails: transversality is an independent hypothesis of the certified crossing."""
    return show(not (0 > 0))


# ---------------------------------------------------------------------------
# 3. Taylor remainder, exponential domination, and the critical shot.
# ---------------------------------------------------------------------------


@theorem
def the_one_step_width_amplification():
    """w' <= G w + b, G >= 1, b >= 0 give w' <= G (w + b): the step's amplification is at
    most G and the Taylor remainder b is paid with the same factor."""
    w = unknown("w", above=0)
    G = unknown("G", above=0)
    b = unknown("b", above=0)
    with given(G >= 1, b >= 0, example=[w == 1, G == 2, b == 1]):
        return show(G * w + b <= G * (w + b))


@theorem
def the_discrete_gronwall_induction_step():
    """If w_n <= G^n (w_0 + b n), then w_{n+1} <= G w_n + b <= G^{n+1}(w_0 + b(n+1)):
    with W = G^n (w_0 + b n), the second inequality is the one-step amplification."""
    W = unknown("W", above=0)
    G = unknown("G", above=0)
    b = unknown("b", above=0)
    with given(G >= 1, b >= 0, example=[W == 1, G == 2, b == 1]):
        return show(G * W + b <= G * (W + b))


@theorem
def the_final_width_target():
    """eps_0 <= delta/(64 G) and 2 R h^p T <= delta/(64 G) give G(eps_0 + 2 R h^p T) <= delta/32:
    the initial width and the Taylor remainder together fit the box margin."""
    e0 = unknown("eps_0", above=0)
    rem = unknown("remainder", above=0)
    G = unknown("G", above=0)
    delta = unknown("delta", above=0)
    with given(
        e0 <= delta / (64 * G),
        rem <= delta / (64 * G),
        G > 0,
        delta > 0,
        example=[e0 == Frac(1, 64), rem == Frac(1, 64), G == 1, delta == 1],
    ):
        return show(G * (e0 + rem) <= delta / 32)


@theorem
def the_taylor_remainder_is_of_order_h_to_the_p():
    """0 <= h <= 1 gives h^3 <= h^2 and h^2 <= h: at p = 1 or 2 the remainder C h^(p+1) is no
    larger than the P1 leaf's C h^p, so the stated order is conservative."""
    h = unknown("h")
    with given(h >= 0, h <= 1, example=[h == Frac(1, 2)]):
        return show(h**3 <= h**2) and show(h**2 <= h)


@theorem
def the_critical_shot_endpoints_straddle_the_turn_region():
    """At v = 0, R'^2 - 4/R = -4/S < 0 (the shot turns immediately); at v = 3/sqrt S,
    9/S - 4/S = 5/S > 0 (it is a fast escape)."""
    S = unknown("S", above=0)
    with given(S > 0, example=[S == 1]):
        return show(-4 / S < 0) and show(9 / S - 4 / S == 5 / S) and show(5 / S > 0)


@theorem
def a_slow_escaping_shot_contradicts_its_own_speed():
    """If R'^2 <= 1/R - c with c > 0 and R > 1/c, then R'^2 < 0: the middle shot cannot stay
    slow while R -> infinity, so it obeys R'^2 >= 1/R."""
    v2, R, c = (unknown(name) for name in ("R'^2", "R", "c"))
    R, c = unknown("R", above=0), unknown("c", above=0)
    with given(v2 <= 1 / R - c, 1 / c < R, c > 0, example=[v2 == -1, R == 2, c == 1]):
        return show(v2 < 0)


@theorem
def a_transverse_enclosure_cannot_decide_the_zero():
    """An enclosure of Delta with lo < 0 < hi contains both signs.  A certified crossing box of
    positive width therefore cannot decide Delta = 0; it can only bracket it (the P2 core)."""
    lo, hi = unknown("lo"), unknown("hi")
    with given(lo < 0, hi > 0, example=[lo == -1, hi == 1]):
        return show(lo < 0) and show(hi > 0)
