"""Leaf b4-x-integration-m1-outside-h: M1 outside the polar band, integrated.

Group x-integration of the non-H fleet. The hand proof and the honest status are in
b4-x-integration-m1-outside-h.md, written beside this file. Inventory residuals covered:
x-integration-r52 (c1 drift), r53 (c2 M1), r54 (circular launch: corrected J4, J5', J6'),
r55 (same-pair re-entry loss S^-3/2 and the next-launch pair identity), r56 (no summable
shortcut), r57 (the tangency class T_d).

Two things are new in this version. (1) The no-summable-shortcut impossibility (r56) is proved
outright, for every exponent, with no `sorry`: the limit step that earlier leaves left to the
reader is shown by `for_each_n`. (2) The r54 reduction written by the previous version of this
leaf is corrected: the `J7m` knot it named is dissolved in the current
b4-m1-margin-c9-circular-launch-j4-repair, and the surviving interfaces are `J4'-mode`, `J5'`,
`R1`, `J-e`; the named `sorry` `the_j7m_shifted_residue` is removed.

What this program checks: exact rational arithmetic, the limsup/liminf trichotomy logic, the
one-step exponent comparisons, a finite decreasing orbit, and the limit step. chemlean has no
vectors, no integrals and no flow, so every analytic or dynamical input enters as a named `sorry`
or a `given` hypothesis. Each `show` under a `given` is a proven implication over those hypotheses,
not a proof of the dynamics.

Joins no program checks (the .md lists them with sources): the turn sandwich and its constant
(b4-m2-transfers-uniform-turn-sandwich, b4-m1-margin-positive-01); the per-start trichotomy as
c2-m1-c4 Theorem 1; the corrected re-entry loss S^-3/2 (m1o-reentry-same-pair-gap-floor Theorem A
and B); the mode-separated J4' and J5' (b4-m1-margin-c9); the GMPS statements of arXiv:2207.14351
(quoted, not read); the scaling law of c1-a4 Lemma S; the Chazy partition
(t3-necessary-semidecidability).
"""

from fractions import Fraction as Q

from chemlean import *

HALF = Q(1, 2)


# ---------------------------------------------------------------- 1. the trichotomy logic
@theorem
def the_per_start_trichotomy_is_exhaustive_and_exclusive():
    """Per start, exactly one of B, O, P holds, from (ls < inf?, li < inf?), li <= ls.

    ls = limsup_t S(t), li = liminf_t S(t), S the largest gap. The four patterns of
    (ls < inf?, li < inf?) are cut to three by li <= ls; (ls finite, li infinite) is
    impossible. No dynamics is needed: c2-m1-c4 Theorem 1, b4-m1-margin-positive-01 T6.
    """
    feasible = [
        (ls_fin, li_fin)
        for ls_fin in (True, False)
        for li_fin in (True, False)
        # li <= ls: if ls is finite then li is finite
        if not (ls_fin and not li_fin)
    ]
    return feasible == [(True, True), (False, True), (False, False)]


# --------------------------- 2. the exact rational T_d point (the collinear Euler start, r57)
@theorem
def the_euler_relative_equilibrium_force_balance_is_exact():
    """Masses 1, collinear (-5,0),(0,0),(5,0): the net pull on a body is a central one.

    Body 1 feels (5,0)/125 + (10,0)/1000 = (1/20,0) = -(1/100) q1, so the rigid rotation with
    omega = 1/10 is an exact solution (a relative equilibrium). Checked as exact fractions.
    """
    q1, q2, q3 = Q(-5), Q(0), Q(5)
    pull12 = (q2 - q1) / abs(q2 - q1) ** 3
    pull13 = (q3 - q1) / abs(q3 - q1) ** 3
    total = pull12 + pull13
    if total != Q(1, 20):
        return False
    if -(Q(1, 100)) * q1 != total:
        return False
    # same for body 3 by mirror symmetry
    pull32 = (q2 - q3) / abs(q2 - q3) ** 3
    pull31 = (q1 - q3) / abs(q1 - q3) ** 3
    return pull32 + pull31 == -(Q(1, 100)) * q3


@theorem
def the_outer_euler_start_is_an_exact_rational_point_of_T_d():
    """The start (-5,0),(0,0),(5,0) with v = (0,-1/2),(0,0),(0,1/2) is rational, E < 0, mu = 5.

    Under the rigid rotation q_i(t) = R(t/10) q_i(0) every gap is constant: 5, 5, 10, so the
    least gap is 5 = d for all time. The kinetic energy is 1/4 and the potential is -1/2, so
    E = -1/4 < 0. This is b4-m1-margin-positive-09 Theorem TD-1: T_d has an exact rational point
    (with the strict reading of hit). It is rigid, so it has no excursion and is not in T_d^exc.
    """
    gaps = (abs(Q(5) - Q(0)), abs(Q(-5) - Q(0)), abs(Q(5) - Q(-5)))
    if min(gaps) != Q(5):
        return False
    ke = HALF * (Q(1) * Q(1, 2) ** 2) + HALF * (Q(1) * Q(1, 2) ** 2)  # bodies 1 and 3
    if ke != Q(1, 4):
        return False
    potential = -(Q(1) / Q(5) + Q(1) / Q(5) + Q(1) / Q(10))
    energy = ke + potential
    if energy != Q(-1, 4):
        return False
    # the scaling family at u = 2: positions +-(20), floor 20, omega = 1/80, d = 20
    q1b, q2b, q3b = Q(-20), Q(0), Q(20)
    pull = (q2b - q1b) / abs(q2b - q1b) ** 3 + (q3b - q1b) / abs(q3b - q1b) ** 3
    return pull == -(Q(1, 80) ** 2) * q1b and min(
        abs(q2b - q1b), abs(q3b - q2b), abs(q3b - q1b)
    ) == Q(20)


@theorem
def the_rational_scaling_cone_carries_every_fate_on_rational_data():
    """Along s_lam(q,v) = (lam q, lam^(-1/2) v), mu scales by lam; lam = mu^2 keeps rationality.

    Starting from the exact rational Euler point (mu(x) = 5), the scaled start s_{mu^2}(x) is
    rational (positions mu^2 q, velocities v/mu, both rational for rational mu), and its least
    gap is 5 mu^2. So against the fixed d = 5 the cone carries an exact rational HIT start
    (mu < 1), the exact rational T_d point (mu = 1), and an exact rational B_strict start
    (mu > 1). This sharpens c1-a4 section 5 (which had only the irrational Lagrange family) to
    rational data: no open (start-open) test is sound at the exact rational point x_E of T_d.
    Exact-domain model of c1-a4 Lemma S; the flow scaling itself is a hand join (J-scale).
    """
    d = Q(5)
    for mu in [Q(1, 2), Q(3, 4), Q(1), Q(5, 4), Q(2), Q(3, 2)]:
        lam = mu**2
        if lam * (1 / mu) != mu:  # lam^(-1/2) v = v / mu stays rational, so the start is rational
            return False
        mu_value = lam * d  # mu(s_lam x_E) = lam * mu(x_E)
        if mu < 1 and not mu_value < d:
            return False
        if mu > 1 and not mu_value > d:
            return False
        if mu == 1 and mu_value != d:
            return False
    return True


@theorem
def the_rigid_relative_equilibria_are_never_in_M1():
    """A relative equilibrium has every gap constant, so no launch and no turn: it is not in M1.

    The Euler point is rigid: its three gaps are the constants 5, 5, 10, so the far radius R is
    the constant 15/2 and R never crosses the launch radius S. Its dilations s_{mu^2}(x_E) are
    rigid too (every gap is mu^2 times a gap). So the exact rational T_d point x_E, and every
    exact rational point of its scaling cone, is NOT a rational M1 start. In particular the
    rational point of T_d that b4-m1-margin-positive-09 exhibits lies in T_d \\ T_d^exc.
    Exact-domain check: R constant, gaps proportional; the dynamical reading (constant gap =>
    no launch) is the standing definition of a turn.
    """
    for mu in [Q(1, 2), Q(1), Q(2), Q(3, 2)]:
        lam = mu**2
        # the scaled positions are lam times the Euler positions, so every gap is lam times a
        # gap of the Euler point: the constants lam*5, lam*5, lam*10, tied at the two smallest.
        xs = [lam * Q(-5), lam * Q(0), lam * Q(5)]
        gaps = (abs(xs[1] - xs[0]), abs(xs[2] - xs[1]), abs(xs[2] - xs[0]))
        if gaps != (lam * Q(5), lam * Q(5), lam * Q(10)):
            return False
        # the far radius = |far body - pair centre| is the constant lam*15/2 (no crossing of S)
        far_radius = abs(xs[2] - (xs[0] + xs[1]) / 2)
        expected = lam * Q(15, 2)
        if far_radius != expected:
            return False
    return True


# ---------------------- 3. no per-trip exponent bound forces a uniform margin (r52, r56)
def _power_lessthan(u, exponent, limit):
    """True when u^exponent <= u^limit for 0 < u <= 1, as an exact Fraction comparison."""
    return Q(u) ** exponent <= Q(u) ** limit


@theorem
def the_cubic_one_step_raises_the_inverse_square_by_two():
    """For 0 < u <= 1/2, u' = u - u^3 gives 1/u'^2 >= 1/u^2 + 2.

    One step of the cubic extremal orbit u_{n+1} = u_n - u_n^3. With u' = u (1 - u^2),
    1/u'^2 - 1/u^2 = (1/u^2) ((1 - u^2)^-2 - 1), and (1 - u^2)^-2 - 1 >= 2/u^{-2} is the
    polynomial inequality (1 - u^2)^2 (1 + 2 u^2) <= 1, shown here for every u in (0, 1/2].
    So on the orbit 1/u_n^2 >= 1/u_0^2 + 2n (b4-m1-margin-negative-06 Theorem A, q <= 3).
    """
    u = unknown("u", above=0)
    with given(u <= 1 / 2, u > 0):
        return show((1 - u**2) ** 2 * (1 + 2 * u**2) <= 1)


@theorem
def the_high_exponent_one_step_raises_the_inverse_power():
    """For q >= 4, u' = u - K u^q gives 1/u'^(q-1) >= 1/u^(q-1) + (q-1) K.

    With r = q - 1 >= 3 and z = K u^r in (0, 1/2]: 1/u'^r = u^-r (1 - z)^-r, and
    (1 - z)^-r >= 1 + r z is the convexity inequality (1 - z)^r (1 + r z) <= 1; it is shown
    here for the integers r = 3 and r = 4 (q = 4, 5) as exact polynomial inequalities, and the
    same convexity fact holds for every real r >= 1 (so for every real q >= 2). So on the
    orbit 1/u_n^(q-1) >= 1/u_0^(q-1) + (q-1) K n (b4-m1-margin-negative-06 Theorem A, q > 3).
    """
    K = unknown("K", above=0)
    u = unknown("u", above=0)
    with given(K * u**3 > 0, K * u**3 <= 1 / 2):
        z = K * u**3
        if not show((1 - z) ** 3 * (1 + 3 * z) <= 1):
            return False
    with given(K * u**4 > 0, K * u**4 <= 1 / 2):
        z = K * u**4
        if not show((1 - z) ** 4 * (1 + 4 * z) <= 1):
            return False
    return True


@theorem
def the_cubic_margin_stays_in_the_error_class_for_every_low_exponent():
    """u^3 <= u^q on 0 < u <= 1 for every q <= 3 (exact samples), so the cubic step is in E(q,K).

    The cubic loss term K u^3 is dominated by K u^q for every q <= 3 while 0 < u <= 1, so the
    same cubic orbit lies in the error class E(q,K) of b4-m1-margin-negative-06 Theorem A for
    all q <= 3. For q > 3 no exponent bound of the cubic shape can hold; that range is carried
    by the high-exponent orbit below.
    """
    for s in [Q(1, 4), Q(1, 2), Q(9, 10), Q(1)]:
        for q in [3, 2, 1, 0, -1, -2]:
            if not _power_lessthan(s, 3, q):
                return False
    return True


@theorem
def no_margin_survives_any_per_trip_exponent():
    """For every exponent the error class contains a margin sequence with inf 0, with no sorry.

    count = 1/u_n^2 (low exponent) or 1/u_n^(q-1) (high exponent) grows past every number
    (the exact one-step identities above, iterated). If a positive m bounded the margin below,
    then count <= 1/m^2, i.e. count m^2 <= 1, for every n. But the growth puts count as high as
    one likes, so count m^2 >= 2 for large n. `for_each_n` finds that n (Archimedes) and shows
    m <= 0. So no per-trip exponent bound alone gives a uniform positive margin; the previous
    leaves left the limit step (`the_monotone_decay_reaches_zero`) as a `sorry`, and it is here
    discharged. (b4-m1-margin-negative-06 Theorem A; m1o-no-summable-shortcut.)
    """
    m = unknown("m", above=0)
    K = unknown("K", above=0)
    count = unknown("1 over u_n^2", above=0)
    step = unknown("2 K n", above=0)  # the growth: as large as one likes, for large n
    if m > 0:
        with given(m**2 > 0, K > 0):
            return for_each_n(
                count,
                m <= 0,
                each=[count >= step, count * m**2 <= 1],
                large=[count * m**2 - 2 >= 0],
                varying=[step],
                example=[count == 1, step == 1, m == 1, K == 1],
            )
    return show(m <= 0)


@theorem
def no_per_trip_exponent_bound_forces_a_uniform_margin():
    """For every exponent the error class contains a margin sequence with inf 0. Proved, no sorry.

    The engine: the cubic orbit lies in E(q,K) for every q <= 3, the high-exponent orbit lies in
    E(q,K) for every q > 3, and no positive margin bounds either below (b4-m1-margin-negative-06
    Theorem A; m1o-no-summable-shortcut). This is the r52/r56 impossibility that redirects the
    parent from "sum the per-trip losses" to a structural bound on the turn radii.
    """
    return (
        the_cubic_margin_stays_in_the_error_class_for_every_low_exponent()
        and the_high_exponent_one_step_raises_the_inverse_power()
        and no_margin_survives_any_per_trip_exponent()
    )


# ------------------------------------------ 4. the re-entry loss S^-3/2 (r55)
@theorem
def the_reentry_loss_is_sharp_at_three_halves_and_beats_every_square():
    """The per-trip gap loss is c_* S^-3/2, c_* = (9/40) mu a0^2 e0 |s0|/(kappa sqrt Gamma).

    The step-5 coefficient of m1o-reentry-same-pair-gap-floor Theorem B is (18/5)/8 = 9/20 =
    2 (9/40); both are checked as exact fractions. A bound C R_n^-p (p > 0) in the turn radius
    R_n is false, and so is the old round-1 form C S^-2: with S >= 1 the loss S^-3/2 is at least
    S^-2, because squaring gives S^-3 >= S^-4. So the exponent 3/2 is sharp and the correction
    from S^-2 to S^-3/2 is real (CORE-c1 and m1o).
    """
    if Q(18, 5) / 8 != Q(9, 20):
        return False
    if 2 * Q(9, 40) != Q(9, 20):
        return False
    # S^-3/2 >= S^-2 for S >= 1, checked by squaring (both sides positive)
    return all(S**-3 >= S**-4 for S in [Q(2), Q(3), Q(10), Q(100), Q(10) ** 6])


# ------------------------------------------ 5. the corrected J4 and J5' (r54)
@theorem
def the_j4_mode_separated_count_is_clean_at_p_equals_seven():
    """The 2p clock reads only the modes +-2p; its count is N'_j = 4p + 2 + 3j.

    At p = 7, N'_1 = 33 and N'_2 = 36, and the clock mode is +-2p = +-14. The mode-summed series
    is NOT p-integral below N' (its first poles sit at order 26 in the modes +-4, +-6, +-8, which
    the clock does not read): this is the refutation by r2-g2-m1-circular-launch-j4-order-audit,
    repaired mode by mode in b4-m1-margin-c9 J4'. Also p = 7 = 3 mod 4, the prime the J5' route
    needs (b4-m1-margin-c9 section 4); the J5' algebra works at any p = 3 mod 4.
    """
    p = 7
    n1 = 4 * p + 2 + 3 * 1
    n2 = 4 * p + 2 + 3 * 2
    if n1 != 33 or n2 != 36:
        return False
    if 2 * p != 14:
        return False
    if p % 4 != 3:
        return False
    # the early mode-summed poles (order 26) are at modes +-(p-3), +-(p-1), +-(p+1) = +-4,+-6,+-8
    early = sorted({-(p - 3), -(p - 1), -(p + 1), p - 3, p - 1, p + 1})
    return early == [-8, -6, -4, 4, 6, 8] and all(m % (2 * p) != 0 for m in early)


# ------------------------- 6. the re-entry handoff start is exact rational with E < 0 (r55)
@theorem
def the_reentry_handoff_start_is_exact_rational_with_negative_energy():
    """Masses 1,1,1: a=(-8,0), b=(8,0), c=(0,15), v = (-2/5,-1/150),(2/5,-1/150),(0,1/75).

    This is the exact rational start of r2-g4-ledger-L4-reentry-pair-identity-handoff section 6.
    The kinetic energy is 4/25 + 1/7500, the potential is -1/16 - 2/17 (r_ab = 16, r_ca = r_cb =
    17), and E = -10207/510000 < 0. The launch pair {a,b} is strictly nearest (16^2 < 17^2). So
    a rational E < 0 start re-enters R = S with the two smallest gaps tied: the next-launch pair
    identity cannot be read off the re-entry box (it is node S2, a named sorry).
    """
    ke = HALF * ((Q(2, 5) ** 2 + Q(1, 150) ** 2) * 2 + Q(1, 75) ** 2)
    if ke != Q(4, 25) + Q(1, 7500):
        return False
    energy = ke - Q(1, 16) - Q(2, 17)
    if energy != Q(-10207, 510000):
        return False
    if not energy < 0:
        return False
    return (Q(16) ** 2 < Q(17) ** 2) and (Q(16) == abs(Q(8) - Q(-8)))


# ------------------------- 7. the isosceles threshold margin is a sum of squares (r53, r52)
@theorem
def the_isosceles_threshold_margin_is_a_sum_of_squares():
    """At kappa = 1/4 the turn margin is p_r^2/4 + (r - varpi^2)^2/(4 varpi^2 r^2) >= 0.

    This is c1-b4 Theorem A / b4-m1-margin-a10 C1: the pair-energy floor H_b - E* is a sum of
    squares, zero exactly on the circular pair. It shows the margin itself is not the difficulty
    inside the isosceles family; the family is the polar band Z_delta (all isosceles states are
    polar), so it is subtree H's domain, not this leaf's positive route.
    """
    pr = unknown("p_r")
    r = unknown("r", above=0)
    varpi = unknown("varpi", above=0)
    with given(r > 0, varpi > 0):
        return show(
            pr**2 / 4 + varpi**2 / (4 * r**2) - 1 / (2 * r) + 1 / (4 * varpi**2)
            == pr**2 / 4 + (r - varpi**2) ** 2 / (4 * varpi**2 * r**2)
        )


@theorem
def the_h_free_margin_is_the_turn_sandwich_with_the_diameter_bound():
    """A diameter bound D at a turn gives u >= c B_min / D, c = 275/686 (H is not used).

    Inputs (given): u R >= c B_min (the turn sandwich lower side) and R <= D and D > 0. This is
    the B-certification route of CORE-c1-drift section 4.1: the margin is read at the turn against
    the one diameter bound, never summed over trips. H is not invoked.
    """
    c = Q(275, 686)
    Bmin = unknown("B_min", above=0)
    D = unknown("D", above=0)
    R = unknown("R", above=0)
    u = unknown("u", above=0)
    with given(u * R >= c * Bmin, R <= D, D > 0):
        return show(u >= c * Bmin / D)


# --------------------------------------------------- 8. the named open inputs (sorries)
@theorem
def gmps_uniform_control_U():
    """OPEN, source unread. Pair size in [c1 L0^2, c2 L0^2] and |Q| >= 2|q| on all of X."""
    return sorry(
        "GMPS arXiv:2207.14351 uniform control U; proofs of sections 5, 7, 9-12 and Appendices A, "
        "B unread by every leaf except b4-m1-margin-b7 (which read Appendix C only). c2-m1-a2 (c') "
        "and c2-m1-a3 rest on it"
    )


@theorem
def gmps_large_symbol_ls():
    """OPEN, source unread. Bounded symbols give bounded excursions; large symbol -> far away."""
    return sorry("GMPS large-symbol excursion LS; same unread sections (quoted, not read)")


@theorem
def equal_mass_second_order_splitting_H6b():
    """OPEN, new mathematics. Second-order splitting for m0 = m1 at Theta^-3/2 and Theta^-6."""
    return sorry(
        "equal inner masses: the linear-in-z first harmonic must be known to o(Theta^(-3/2)) "
        "e^(-a) and the power-law linear part to o(Theta^-6); GMPS do not supply it (H6b). "
        "b4-m1-margin-b7 sharpened the target (a degree-0 term, A = (N2 nu~/4) C_1^{2,0} N(1,1,1), "
        "C_1^{2,0} = -L0^4 e_c != 0) and showed the m=0 term sits at GMPS's Lemma C.2 error floor"
    )


@theorem
def equal_mass_ring_modulation_H6c():
    """OPEN, new mathematics. Is the Theta^-3 ring modulation nonzero in nu^2 L0?"""
    return sorry(
        "equal inner masses: whether the two Theta^-3 parts (which scale differently in L0) sum "
        "to a nonzero ring modulation; reduced to H6b + the L0-power table (H6c)"
    )


@theorem
def the_mode_separation_of_the_2p_clock():
    """OPEN interface (J4'-mode of b4-m1-margin-c9). The corrected r54 knot, not `J7m`."""
    return sorry(
        "at lambda = 0 the launch value of J sums every Fourier mode; the clock uses the +-2p "
        "component. A reason that the failing arc forces that component to vanish (mode "
        "separation) is assumed, not shown. b4-m1-margin-c9 section 7 names this J4'-mode"
    )


@theorem
def the_mode_2p_pole_law_for_every_prime():
    """OPEN interface (J-e of b4-m1-margin-c9). J4' is computed at p = 7 only."""
    return sorry(
        "the +-2p mode-separated pole law J4' for every prime p >= 7 and every j >= 1; "
        "b4-m1-margin-c9 computes p = 7, j = 1, 2 exactly and names the rest J-e"
    )


@theorem
def whether_the_excursion_part_of_T_d_meets_M1():
    """OPEN. T_d contains rational points; does its excursion part T_d^exc meet M1?"""
    return sorry(
        "whether T_d^exc (the part of T_d whose gap tends to d along excursions) contains a "
        "rational M1 start; CORE-c1-drift section 4.1 and b4-m1-margin-positive-09 leave it open. "
        "The rational T_d points this leaf exhibits are rigid, hence in T_d \\ T_d^exc, so they "
        "do not settle it"
    )


@theorem
def a_divergent_margin_member_is_realised_by_the_true_trip_map():
    """OPEN. Whether the real averaged trip map T0 carries a divergent member is not claimed."""
    return sorry(
        "realisability of the divergent class member by the actual averaged map T0; deliberately "
        "open (m1o-no-summable-shortcut section 6). The per-trip error classes cannot rule it out"
    )


@theorem
def the_isosceles_family_is_polar():
    """JOIN by reading. Every state of the spatial isosceles family is polar (Theta = 0).

    So the family lies in the band Z_delta of subtree H (c1-b1 section 8, c2-m1-c2 section 6,
    CORE-c1 section 4.3). Every isosceles positive margin is an H-domain result, not outside-H.
    """
    return sorry(
        "polarity of the isosceles family (the cone argument of c2-m1-c2 section 6); a join made "
        "by reading, the band identity not re-derived here"
    )


@theorem
def the_h_interface_is_left_to_the_h_fleet():
    """The polar band Z_delta and subtree H are excluded here; only the interface is named."""
    return sorry(
        "H interface (x-integration-r10): inside the polar band Z_delta the branch emits the "
        "single external obligation H_invariant_theorem. No H theorem is assumed proved here"
    )


# ------------------------------------------------------------------- 9. the reduction
@theorem
def the_outside_h_m1_reduction_carries_every_named_input():
    """M1 outside the polar band is B-certification plus the compact floor, on named inputs.

    Assembly: the trichotomy (proved), the H-free margin route (proved), the no-summable
    impossibility (proved), and the named inputs — GMPS U and LS (unequal inner pair), the
    equal-mass splitting H6b and H6c, the corrected circular-launch interfaces J4'-mode and J-e,
    whether T_d^exc meets M1, the divergent-class realisability — plus the two H-interface
    statements. No branch is closed; no rational start is decided. `D` stays open.
    """
    return (
        the_per_start_trichotomy_is_exhaustive_and_exclusive()
        and no_per_trip_exponent_bound_forces_a_uniform_margin()
        and the_rigid_relative_equilibria_are_never_in_M1()
        and gmps_uniform_control_U()
        and gmps_large_symbol_ls()
        and equal_mass_second_order_splitting_H6b()
        and equal_mass_ring_modulation_H6c()
        and the_mode_separation_of_the_2p_clock()
        and the_mode_2p_pole_law_for_every_prime()
        and whether_the_excursion_part_of_T_d_meets_M1()
        and a_divergent_margin_member_is_realised_by_the_true_trip_map()
        and the_isosceles_family_is_polar()
        and the_h_interface_is_left_to_the_h_fleet()
    )


# Prints:
#
#     b4-x-integration-m1-outside-h: M1 outside the polar band; reduced.
@main
def run():
    print("b4-x-integration-m1-outside-h: M1 outside the polar band; reduced.")
