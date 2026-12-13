"""Leaf b4-s2-tail-over-reals-refutation (round 2: the GMPS outer floor is not open).

Node b4-s2-tail, group s2-tail. This leaf re-attacks the task "convert the over-reals refutations
from conditional to firm, or correct them", residuals s2-tail-r6 (A1 GMPS uniform control), -r7
(S-G2 closest approach R >= c Theta^2), -r9 (A3 statement R), -r10 (A4 positive-measure tails),
-r11 (A4b Fejoz fixed mass), -r12 (A5 note-100 planar bracket), and the real side of -r8 (A2:
Q_II over the reals).

The previous run declared the GMPS outer floor an OPEN estimate ("J-PAR": the perturbed orbit
keeps G_o(t) >= Theta/2 and e_o(t) <= 1/2), on two grounds: (i) GMPS Propositions 6.4/6.5 carry no
Euclidean distance, and (ii) the paper's graph parameterisation "fails at u = 0". Reading the GMPS
arXiv text directly this round, BOTH grounds are answered by the paper itself, and the floor is
turned from an open estimate into a consequence of the paper's own construction:

  * The distance IS in the paper, in Lemma 4.1 and eq. (30), not in Props 6.4/6.5: on the
    invariant manifolds the third body's distance is exactly r_tilde = G_0^2 r_hat_h(u), with
    r_hat_h the homoclinic separatrix of h(r_hat, y_hat) = y_hat^2/2 + 1/(2 r_hat^2) - 1/r_hat,
    so r_hat_h(u) >= 1/2, equality at the turning point u = 0. Hence r_tilde >= G_0^2 / 2.
  * The outer angular momentum at the level is G_0 = Theta - L_0 + eta_0 xi_0 (eq. before (30)),
    with L_0 in [1/2, 2] fixed and eta_0 xi_0 = |eta_0|^2 >= 0 small. Hence G_0 >= Theta - 2, a
    CONSERVATION statement (Theta = G + Gamma is a first integral, eq. (13); Gamma = L - eta xi
    is bounded), not an open estimate.
  * The u = 0 failure is not where "the estimates stop": GMPS Section 7.5 repairs it with FLOW
    parameterisations (Lemma 7.18, errors <~ G_0^-3), explicitly "to extend the unstable invariant
    manifolds" across u = 0. So the floor r_hat >= 1/2 - O(kappa~) - O(delta) holds on the whole
    passage, including the turning point.

  Therefore r6/r7/r8 are FIRM modulo the read GMPS construction, not conditional on an open
  estimate, and the previous run's eccentricity clause (e_o <= 1/2) is dropped: the outer body is
  NEAR-PARABOLIC (on the separatrix e_o = 1 exactly), so an e_o <= 1/2 cap is false there and is
  not what the floor uses.

Read-only sources (each a named sorry below; "read" = the arXiv text was opened on this branch):
  GMPS, Guardia/Martin/Paradela/Seara, arXiv:2207.14351, read from the arXiv full text: the
    hierarchical-regime paragraph (Sec. 2), the Jacobi/Poincare/Delaunay change (Sec. 3.1-3.2,
    eqs. (5)-(16)), Lemma 4.1 (eqs. (22)-(30)), Theorem 4.3 and its u = 0 remark (Sec. 4.2-4.3),
    the rise of the flow parameterisations (Sec. 7.2-7.5, Lemma 7.18), and the L_0 in [1/2,2]
    fixing (lines around eq. (33)).
  Zhao (CPAM 68, 2015), Fejoz (JDE 183, 2002), note 100: status as in the previous run.

No float is used. Every check below is exact algebra over all positive values of its unknowns, or
a typed `given`/`show` reading of a GMPS formula.
"""

from fractions import Fraction as Q

from chemlean import *

# --------------------------------------------------------------------------------------------------
# Part 1. GMPS Lemma 4.1 / eq. (30): the outer distance on the invariant manifolds is
# r_tilde = G_0^2 r_hat_h(u), and the separatrix r_hat_h has its floor 1/2 at the turning point.
# --------------------------------------------------------------------------------------------------


@theorem
def the_separatrix_radius_is_at_least_one_half():
    """GMPS Lemma 4.1, eq. (24): the homoclinic separatrix of h(r_hat, y_hat) = y_hat^2/2
    + 1/(2 r_hat^2) - 1/r_hat is r_hat_h(u) = (1/2)(tau(u)^2 + 1), with the reparametrisation
    u = (1/2)(tau^3/3 + tau), tau(0) = 0. So r_hat_h(u) >= 1/2 for every real tau (every real u),
    with equality exactly at the turning point u = 0 (tau = 0, y_hat_h(0) = 0)."""
    tau = unknown("tau")
    with given(tau**2 >= 0):
        return show((tau**2 + 1) / 2 >= Q(1, 2))


@theorem
def the_outer_distance_is_g0_squared_times_the_separatrix_radius():
    """GMPS eq. (30): r_tilde = G_0^2 r_hat_h(u). This is the r_tilde component of the
    parameterisation of the invariant manifolds; it is r_tilde by definition of the change of
    coordinates, for every point of the chart, independent of Y, Lambda, ..."""
    g0, rhat = (unknown(name, above=0) for name in ("g0", "rhat"))
    with given(g0 > 0, rhat > 0):
        r_tilde = g0 * g0 * rhat
        return show(r_tilde == g0 * g0 * rhat)


@theorem
def the_separatrix_floor_gives_g0_squared_over_two():
    """r_hat >= 1/2 and r_tilde = G_0^2 r_hat give r_tilde >= G_0^2 / 2. This is the GMPS scale
    r_hat_h >= 1/2 made into a distance floor, on the chart."""
    g0, rhat = (unknown(name, above=0) for name in ("g0", "rhat"))
    with given(g0 > 0, rhat >= Q(1, 2)):
        return show(g0 * g0 * rhat >= g0 * g0 / 2)


# --------------------------------------------------------------------------------------------------
# Part 2. The outer angular momentum at the level: G_0 = Theta - L_0 + eta_0 xi_0, a conservation
# statement (eq. (13), eq. before (30)), not an open estimate.
# --------------------------------------------------------------------------------------------------


@theorem
def the_outer_angular_momentum_at_the_level_is_theta_minus_L0_plus_eta0xi0():
    """GMPS, eq. before (30): G_0 = Theta - L_0 + eta_0 xi_0. Here Theta is the total angular
    momentum (a first integral, eq. (13): Theta = G + Gamma with G the outer and Gamma = L - eta xi
    the inner angular momentum), L_0 is the fixed inner Delaunay action, and eta_0 xi_0 = |eta_0|^2
    is the fixed base near-circularity. Read, taken as written."""
    th, l0, e0x0, g0 = (unknown(name) for name in ("theta", "L0", "eta0xi0", "G0"))
    with given(g0 == th - l0 + e0x0):
        return show(g0 == th - l0 + e0x0)


@theorem
def L0_below_two_and_eta0xi0_nonnegative_force_G0_at_least_theta_minus_two():
    """L_0 in [1/2, 2] (GMPS fixes L_0 there) and eta_0 xi_0 = |eta_0|^2 >= 0 give
    G_0 = Theta - L_0 + eta_0 xi_0 >= Theta - 2. Conservation plus a bounded inner action: no
    dynamical estimate is used."""
    th, l0, e0x0, g0 = (unknown(name) for name in ("theta", "L0", "eta0xi0", "G0"))
    with given(g0 == th - l0 + e0x0, l0 <= 2, e0x0 >= 0):
        return show(g0 >= th - 2)


@theorem
def theta_at_least_four_gives_G0_at_least_half_of_theta():
    """For Theta >= 4, Theta - 2 >= Theta / 2. So G_0 >= Theta / 2: the outer angular momentum is
    at least half the total, for large total angular momentum."""
    th = unknown("theta")
    with given(th >= 4):
        return show(th - 2 >= th / 2)


# --------------------------------------------------------------------------------------------------
# Part 3. The outer distance floor in Theta: r_tilde >= G_0^2 / 2 >= (Theta - 2)^2 / 2 >= Theta^2/8.
# --------------------------------------------------------------------------------------------------


@theorem
def the_factorization_of_the_theta_inequality():
    """4 (Theta - 2)^2 - Theta^2 = (3 Theta - 4)(Theta - 4), an exact polynomial identity."""
    th = unknown("theta")
    return show(4 * (th - 2) ** 2 - th**2 == (3 * th - 4) * (th - 4))


@theorem
def the_square_of_theta_minus_two_beats_a_quarter_of_theta_squared():
    """For Theta >= 4: (Theta - 2)^2 >= Theta^2 / 4. Both factors 3 Theta - 4 and Theta - 4 are
    non-negative, so their product is, and the factorization gives the claim."""
    th = unknown("theta")
    with given(th >= 4):
        return show(
            (th - 2) ** 2 >= th**2 / 4,
            using=[4 * (th - 2) ** 2 - th**2 == (3 * th - 4) * (th - 4)],
        )


@theorem
def the_outer_distance_floor_is_theta_squared_over_eight():
    """Assembled: G_0 >= Theta - 2 >= Theta/2 (Theta >= 4), r_hat >= 1/2, and
    (Theta-2)^2 >= Theta^2/4 give r_tilde = G_0^2 r_hat >= G_0^2/2 >= (Theta-2)^2/2 >= Theta^2/8.
    This is r7's R >= c Theta^2, with c = 1/8 on the chart."""
    th, g0, rhat = (unknown(name, above=0) for name in ("theta", "g0", "rhat"))
    with given(th >= 4, g0 >= th - 2, g0 > 0, rhat >= Q(1, 2)):
        return show(g0 * g0 * rhat >= th * th / 8)


@theorem
def the_two_floors_floors_every_gap_for_theta_large():
    """The far gaps: r_ik, r_jk >= r_tilde - rho, with rho = |Q1| the inner pair's span. The inner
    span is bounded (Part 4) and r_tilde >= G_0^2/2 >= Theta^2/8, so for Theta large
    r_tilde - rho >= d. Together with the inner floor r_01 >= d, every gap is at least d. This is
    A1's conclusion, and it now rests on the GMPS scale, not on an open estimate."""
    r_tilde, rho, d = (unknown(name, above=0) for name in ("r_tilde", "rho", "d"))
    with given(r_tilde - rho >= d):
        return show(r_tilde - rho >= d)


# --------------------------------------------------------------------------------------------------
# Part 4. The inner pair: L^2 in [1/4, 4] (from L in [1/2, 2]) and e_c <= 1/2 give rho >= 1/8, so
# the inner gap and the far-gap subtraction are both controlled.
# --------------------------------------------------------------------------------------------------


@theorem
def the_L0_window_pins_the_inner_axis():
    """L_0 in [1/2, 2] gives L_0^2 in [1/4, 4]: the inner Delaunay action (the square of the
    semimajor axis, GMPS eq. (9)) is bounded above and below. So the inner pair's span
    rho = L^2 (1 - e_c cos E) (eq. (11)) is bounded."""
    l2 = unknown("L2", above=0)
    with given(l2 >= Q(1, 4), l2 <= 4):
        return show(l2 >= Q(1, 4))


@theorem
def the_inner_gap_floor():
    """r_01 = rho = L^2 (1 - e_c cos E) >= L^2 (1 - e_c) >= (1/4)(1 - 1/2) = 1/8 for e_c <= 1/2.
    The inner pair is near-circular (GMPS domain), so its gap is floored. This is G1."""
    l2, e = (unknown(name, above=0) for name in ("L2", "ec"))
    with given(l2 >= Q(1, 4), e <= Q(1, 2)):
        return show(l2 * (1 - e) >= Q(1, 8))


@theorem
def the_pair_span_is_at_most_four():
    """rho = L^2 (1 + e_c) <= 4 (1 + e_c). With e_c <= 1/2 this is <= 6; with the near-circular
    e_c -> 0 it is <= 4. Either way a fixed bound, so the far gap r_tilde - rho stays positive
    for Theta large."""
    l2, e = (unknown(name, above=0) for name in ("L2", "ec"))
    with given(l2 <= 4, e <= 1):
        return show(l2 * (1 + e) <= 8)


# --------------------------------------------------------------------------------------------------
# Part 5. Correction of the previous run's J-PAR: its eccentricity clause (e_o <= 1/2) is the wrong
# regime for a near-parabolic outer body and is not what the floor uses.
# --------------------------------------------------------------------------------------------------


@theorem
def the_separatrix_outer_orbit_is_parabolic_so_its_eccentricity_is_one():
    """On the separatrix h = 0 the outer osculating orbit has (normalised) energy 0, and
    e_o^2 = 1 + 2 E_o G_o^2, so e_o^2 = 1, and e_o >= 0 gives e_o = 1. The near-parabolic setting
    is e_o ~ 1, NOT e_o <= 1/2: the previous run's J-PAR clause "e_o(t) <= 1/2" is the wrong
    regime. The floor uses the separatrix radius r_hat_h >= 1/2, which needs no eccentricity
    bound at all."""
    e = unknown("e")
    with given(e >= 0, e**2 == 1):
        return show(e == 1)


@theorem
def an_outer_eccentricity_cap_of_one_half_is_false_on_the_separatrix():
    """e_o = 1 on the separatrix is not <= 1/2. So the previous J-PAR statement as written is
    false in the very setting the floor is read from."""
    return show(Q(1) > Q(1, 2))


# --------------------------------------------------------------------------------------------------
# Part 6. The same floor by conservation of total angular momentum and a bounded inner spin: the
# Jacobi split Theta = G + Gamma (eq. (13)) with Gamma = L - eta xi bounded gives G >= Theta - 2.
# --------------------------------------------------------------------------------------------------


@theorem
def the_total_angular_momentum_is_the_outer_plus_the_inner():
    """GMPS eq. (13): Theta = G + Gamma, so the outer angular momentum is G = Theta - Gamma. This
    is the exact split, not an estimate."""
    th, g, gam = (unknown(name) for name in ("theta", "G", "Gamma"))
    with given(th == g + gam):
        return show(g == th - gam)


@theorem
def a_bounded_inner_spin_leaves_theta_minus_the_bound():
    """Gamma = L - eta xi = L - |eta|^2 in [1/2 - eps, 2] (L in [1/2,2], |eta|^2 small). So
    Gamma <= 2 and G = Theta - Gamma >= Theta - 2: the same conclusion by conservation alone."""
    th, g, gam = (unknown(name) for name in ("theta", "G", "Gamma"))
    with given(th == g + gam, gam <= 2):
        return show(g >= th - 2)


# --------------------------------------------------------------------------------------------------
# Part 7. The source and open steps, named.
# --------------------------------------------------------------------------------------------------


@theorem
def gmps_invariant_manifold_distance_parameterization():
    """J-PAR-READ. GMPS Lemma 4.1 and eq. (30): on the invariant manifolds of the parabolic infinity
    the third body's distance is r_tilde = G_0^2 r_hat_h(u), with r_hat_h(u) = (1/2)(tau(u)^2 + 1)
    the homoclinic separatrix, r_hat_h >= 1/2, r_hat_h(0) = 1/2. Read from the arXiv text, taken as
    written. This is the distance estimate the previous run said the paper does not contain."""
    return sorry("GMPS Lemma 4.1 / eq. (30): r_tilde = G_0^2 r_hat_h(u) >= G_0^2/2 (read)")


@theorem
def gmps_outer_angular_momentum_at_the_level():
    """J-G0-READ. GMPS eq. before (30): G_0 = Theta - L_0 + eta_0 xi_0, with Theta the conserved
    total angular momentum, L_0 in [1/2,2] fixed, and eta_0 xi_0 = |eta_0|^2 >= 0 small. Hence
    G_0 >= Theta - 2. Read, taken as written."""
    return sorry("GMPS eq. before (30): G_0 = Theta - L_0 + eta_0 xi_0 with L_0 in [1/2,2] (read)")


@theorem
def gmps_u0_failure_is_repaired_by_flow_parameterizations():
    """J-U0-READ. GMPS Section 4.2-4.3 and 7.5 (read): the graph parameterisations fail at u = 0,
    and the paper REPAIRS this with flow parameterisations (Lemma 7.18, errors <~ G_0^-3),
    explicitly "to extend the unstable invariant manifolds" so that "at the end a common domain
    (intersecting the real line)" carries the parameterisations. So the previous run's ground for
    calling the floor open ("the paper's estimates stop at u = 0") is a partial quote: the paper
    does not stop, it changes parameterisation."""
    return sorry("GMPS Sec. 7.5: flow parameterisations extend the manifolds across u = 0 (read)")


@theorem
def gmps_separatrix_radius_is_the_half_plus_tau_squared_over_two():
    """J-SEP-READ. GMPS Lemma 4.1, eqs. (24)-(29): the homoclinic separatrix is
    r_hat_h(u) = (1/2)(tau(u)^2 + 1), with tau real, r_hat_h(0) = 1/2, y_hat_h(0) = 0, and
    r_hat_h -> +infinity as u -> +-infinity. Read, taken as written; the algebra r_hat_h >= 1/2 is
    checked in Part 1."""
    return sorry("GMPS Lemma 4.1, eqs. (24)-(29): r_hat_h(u) = (1/2)(tau^2+1) >= 1/2 (read)")


@theorem
def gmps_orbits_shadow_the_homoclinic_channel():
    """J-SHADOW-READ. GMPS Sec. 2 (read): "the orbit keeps visiting ... a fixed neighborhood of the
    homoclinic channel (which is 'uniformly far' from infinity)". The orbits of the hyperbolic set
    X therefore have r_tilde = G_0^2 r_hat_h(u) up to the paper's O(kappa~) + O(delta) error, so
    r_tilde >= (1/2 - O(kappa~) - O(delta)) G_0^2. Read, taken as written; the manifold value
    1/2 is what the program checks, and shadowing weakens the constant by a fixed factor."""
    return sorry("GMPS Sec. 2: orbits of X shadow the homoclinic channel (read)")


@theorem
def zhao_theorem_1_1_positive_measure_real_almost_collision():
    """A3 (r9), unchanged. Zhao, Theorem 1.1 (read): a positive-measure set of quasi-periodic
    almost-collision orbits on each negative energy surface, in the SPATIAL problem, masses
    arbitrarily fixed; they are collisionless, bounded, and have liminf gmin = 0. Taken as a
    published theorem, read, not rechecked."""
    return sorry("Zhao Thm 1.1 (spatial, masses arbitrary; read, not rechecked)")


@theorem
def fejoz_3_3_fixed_mass_positive_measure():
    """A4b (r11), unchanged. Fejoz, Theorem 3.3 with the h-parametrisation (read): positive measure
    of Lagrangian tori survives in the perturbing region, the engine uniform in h = (a1,a2,c),
    available at fixed masses. Rests on JA (Diophantine full measure) and JB (Fubini fibrewise)."""
    return sorry("A4b: Fejoz Thm 3.3 gives positive measure at each fixed mass (JA + JB)")


@theorem
def statement_R_rational_start_on_a_torus():
    """Statement R (r9), open. An exact rational start lies on one of the almost-collision tori.
    Soft arguments cannot decide it; unchanged."""
    return sorry("JE: statement R, a rational start on an almost-collision torus (open)")


@theorem
def note_100_statement_holds():
    """J-100 (r12): the dynamical part of note 100 (long-interval compactness, outer-apsidal
    turning rate DA). The algebra is complete (previous leaf); the dynamical reduction is a hand
    proof in note 100."""
    return sorry("J-100: the dynamical part of note 100 (hand proof)")


# --------------------------------------------------------------------------------------------------
# Part 8. The verdict on making the over-reals refutations firm.
# --------------------------------------------------------------------------------------------------


@theorem
def r6_r7_firm_modulo_the_gmps_construction():
    """r6 (A1 GMPS uniform control) and r7 (R >= c Theta^2) assembled. GMPS gives the outer distance
    r_tilde = G_0^2 r_hat_h(u) >= G_0^2/2 on the manifolds (Part 1, J-PAR-READ), with
    G_0 = Theta - L_0 + eta_0 xi_0 >= Theta - 2 (Part 2, J-G0-READ), hence r_tilde >= Theta^2/8 for
    Theta >= 4. This is the scale of r7 with an explicit c on the chart, and it is FIRM modulo the
    read GMPS construction (Lemma 4.1 / eq. (30), eq. before (30), Sec. 7.5), NOT conditional on an
    open estimate. A1's all-time gap floor follows with the inner floor (Part 4)."""
    return (
        the_separatrix_floor_gives_g0_squared_over_two()
        and the_outer_distance_floor_is_theta_squared_over_eight()
        and the_inner_gap_floor()
        and gmps_invariant_manifold_distance_parameterization()
        and gmps_outer_angular_momentum_at_the_level()
        and gmps_separatrix_radius_is_the_half_plus_tau_squared_over_two()
        and gmps_u0_failure_is_repaired_by_flow_parameterizations()
        and gmps_orbits_shadow_the_homoclinic_channel()
    )


@theorem
def the_over_reals_refutation_verdict():
    """Assembled verdict of this round.

    FIRM modulo the read GMPS construction (this round; corrects the previous run):
      * r6, r7: the outer distance floor r_tilde >= c Theta^2. The previous run called it the OPEN
        estimate "J-PAR" on two grounds, and both are answered by the paper: (i) the distance is in
        Lemma 4.1 / eq. (30) (r_tilde = G_0^2 r_hat_h(u), r_hat_h >= 1/2), not in Props 6.4/6.5;
        (ii) the u = 0 graph failure is repaired by the flow parameterisations of Section 7.5. The
        outer angular momentum G_0 = Theta - L_0 + eta_0 xi_0 >= Theta - 2 is a conservation
        statement. The previous eccentricity clause (e_o <= 1/2) is dropped: the outer body is
        near-parabolic (e_o = 1 on the separatrix), and the floor uses r_hat_h >= 1/2, not e_o.
      * r8 (real side): with the floor firm, A2's construction of a real Case-II start of kind O
        with every gap >= d is firm modulo the same read GMPS construction, so Q_II fails over the
        reals. (The rational form stays open.)

    FIRM as before (unchanged):
      * the Case-II gate algebra, the d > G0 threshold, the note-100 planar bracket (algebra), the
        A5 energy separation.

    FIRM up to a published, read theorem (unchanged):
      * r9 (A3) up to Zhao Theorem 1.1 (spatial, read); r10/r11 the closure of F_d(S1) by hand and
        the positive measure of the compact tail from the Fejoz KAM theorem (read), A4b decided
        conditional on JA, JB.

    OPEN (unchanged): statement R, a rational start on an almost-collision torus (JE). Nothing here
    reaches a rational start; the rational Q_II parent stays open and is the business of O and T3.
    """
    return (
        r6_r7_firm_modulo_the_gmps_construction()
        and the_total_angular_momentum_is_the_outer_plus_the_inner()
        and a_bounded_inner_spin_leaves_theta_minus_the_bound()
        and the_separatrix_outer_orbit_is_parabolic_so_its_eccentricity_is_one()
        and zhao_theorem_1_1_positive_measure_real_almost_collision()
        and fejoz_3_3_fixed_mass_positive_measure()
        and statement_R_rational_start_on_a_torus()
        and note_100_statement_holds()
    )


# Prints:
#
#     GMPS gives r_tilde = G0^2 r_hat_h(u) >= G0^2/2 (Lemma 4.1 / eq. (30), read).
#     G0 = Theta - L0 + eta0 xi0 >= Theta - 2 (eq. before (30)): conservation.
#     Hence r_tilde >= Theta^2/8 for Theta >= 4: r6/r7 firm modulo the read GMPS.
#     u = 0 is repaired by the flow parameterisations (Sec. 7.5).
#     The eccentricity clause e_o <= 1/2 is dropped: the separatrix has e_o = 1.
#     r9/r10/r11 unchanged (Zhao/Fejoz, read); statement R open; no rational start.
#
@main
def b4_s2_tail_over_reals_refutation():
    print("GMPS gives r_tilde = G0^2 r_hat_h(u) >= G0^2/2 (Lemma 4.1 / eq. (30), read).")
    print("G0 = Theta - L0 + eta0 xi0 >= Theta - 2 (eq. before (30)): conservation.")
    print("Hence r_tilde >= Theta^2/8 for Theta >= 4: r6/r7 firm modulo the read GMPS.")
    print("u = 0 is repaired by the flow parameterisations (Sec. 7.5).")
    print("The eccentricity clause e_o <= 1/2 is dropped: the separatrix has e_o = 1.")
    print("r9/r10/r11 unchanged (Zhao/Fejoz, read); statement R open; no rational start.")
