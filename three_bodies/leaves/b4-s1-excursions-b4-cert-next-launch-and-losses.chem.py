"""Leaf b4-s1-excursions-b4-cert-next-launch-and-losses: the next launch, the corrected
K1-up, and the precise obstruction to summing the losses.

Group s1-excursions, residuals s1-excursions-r24 ("inbound crossing and summing per-trip
losses") and s1-excursions-r33 ("K1 per-trip loss"). Node S1/S2 interface of LEAF_B.md.
Strategy C (finite-order certificates and the excursion boundary handoff). Kind: reduction,
sharpened.

This program checks the SCALAR and RATIONAL content of the .md:

  * the inbound crossing (R = S, R' < 0) is not an outward launch (R' >= 0);
  * the corrected K1-up UPPER bound: the energy part of the margin loss is C S^-3, set by the
    section S, with the matched constants 2304 = 256 + 2048, 16384, 4096/3, and the spin part
    S^-3/2 governs;
  * the CORRECTION of r33: the two-sided claim "not O(R_n^-q)" splits. For the MARGIN
    (spin-dominated) it holds, by K1-sharp (loss >= c' S^-3/2, uniform in the turn radius B).
    For the ENERGY PART ALONE it is FALSE per excursion: K1-zero gives da = 0 exactly, so no
    positive lower bound c S^-3 <= da holds. The earlier version of this leaf assumed that
    lower bound; it does not hold;
  * the per-trip loss bound C_L S^-3/2 is CONSTANT in the trip index (set by S, not the
    apocentre R_n), so the accumulated bound N L is unbounded and a carried margin runs out;
    any FINITE number of trips leaves a positive margin, so the obstruction is infinitary;
  * the restore dichotomy: if the compact phase is margin-non-increasing then a common margin
    fails; so a common margin forces the compact phase to restore the loss;
  * the two named open pieces, stated exactly and deferred: K1-up's hand join on m1o-reentry
    Theorem A (proved by hand in b4-s1-excursions-k1-true-loss section 2), and the S2 compact
    obligation (compact-window floor plus bounded diameter).

note 108 section 5 (READ) gives W(S) = infinity for unbounded returns; it is CONSISTENT with,
but NOT needed by, the obstruction here, which rests on the constant bound alone. The earlier
version's sorry note108_absolute_work_diverges is therefore dropped. No float run anywhere.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The two instants. Transversality (b4-cert-launch-reentry-map-ck, Lemma T) gives
#    R'(t*) <= -rho < 0 at the first return R = S. A launch is an OUTWARD crossing, R' >= 0.
# ---------------------------------------------------------------------------


@theorem
def the_inbound_crossing_has_negative_radial_speed():
    """Transversality gives R'(t*) <= -rho with rho > 0 at the first return R = S, hence
    R'(t*) < 0: the re-entry is an inward crossing."""
    rho, rp = unknown("rho", above=0), unknown("R' at re minus entry")
    with given(rho > 0, rp <= -rho):
        return show(rp < 0)


@theorem
def an_inbound_crossing_is_not_an_outward_launch():
    """An outward launch of the tree has R' >= 0. The inbound crossing has R' < 0, so its
    radial speed is strictly below every launch's: the two instants are different."""
    rho = unknown("rho", above=0)
    rp = unknown("R' at the inbound crossing")
    vL = unknown("R' at an outward launch")
    with given(rho > 0, rp <= -rho, vL >= 0):
        return show(rp < vL)


# ---------------------------------------------------------------------------
# 2. The corrected K1-up, UPPER half. K1-up on J_rho = {R >= rho}: energy drift <= DI(rho) =
#    O(rho^-3), ecc drift <= De(rho) = O(rho^-3/2), constants uniform in the turn radius.
#    At re-entry rho = S. The margin J = |s|^2 - 2 kappa d + kappa d^2/a loses
#    Loss = 2 s_max ds + kappa d^2 da / a_lo^2; the energy part is the da term, O(S^-3).
# ---------------------------------------------------------------------------


@theorem
def energy_drift_constant_adds_up():
    """theta = 1/2, r+ = 4 a0 (a0 = 1). Boundary 2 r+^2/theta^3 = 256; integral term
    12 r+^2 theta^-4 (2/3) = 2048; sum 2304; H_B term 12 r+^2 theta^-4 (16/3) = 16384."""
    theta = Q(1, 2)
    rp2 = Q(16)
    boundary = 2 * rp2 / theta**3
    integral = 12 * rp2 / theta**4 * Q(2, 3)
    hterm = 12 * rp2 / theta**4 * Q(16, 3)
    return boundary == 256 and integral == 2048 and boundary + integral == 2304 and hterm == 16384


@theorem
def eccentricity_drift_constant_adds_up():
    """|A(t) - A(t')| <= 4 mu sqrt(2/kappa) r+^{3/2} theta^-3 L_rho = De(rho) with r+ = 4,
    theta = 1/2, so 4 * 8 * 8 * 16/3 = 4096/3."""
    return 4 * 8 * 8 * Q(16, 3) == Q(4096, 3)


@theorem
def the_spin_part_governs_the_margin_loss():
    """The spin part 2 s_max ds = O(S^-3/2) dominates the energy part kappa d^2 da/a_lo^2 =
    O(S^-3): with y = S^-1/2 in [0,1], S^-3/2 = y^3 >= y^6 = S^-3."""
    y = unknown("y equals S^ minus 1 over 2", above=0)
    with given(y >= 0, y <= 1):
        return show(y**3 >= y**6)


@theorem
def the_energy_part_of_the_margin_loss_is_bounded_by_C_S_minus_three():
    """The energy part of the margin loss is kappa d^2 da / a_lo^2 with |da| <= 2 DI = 2 CI S^-3,
    so it is at most kappa d^2 (2 CI S^-3) / a_lo^2 = O(S^-3). Set by the section S."""
    kappa, d, alo, CI = (unknown(n) for n in ("kappa", "d", "a_lo", "C_I"))
    Sinv3, da = unknown("S^ minus 3", above=0), unknown("da")
    with given(da >= 0, da <= 2 * CI * Sinv3, kappa > 0, d > 0, alo > 0, CI >= 0, Sinv3 >= 0):
        energy_part = kappa * d**2 * da / alo**2
        return show(energy_part <= kappa * d**2 * (2 * CI * Sinv3) / alo**2)


# ---------------------------------------------------------------------------
# 3. The CORRECTION of r33. The lemma's two-sided claim "loses C S^-3 (energy part), not
#    O(R_n^-q)" splits into two statements of different strength:
#      (a) refute the upper bound C_q R_n^-q for the MARGIN: needs a lower bound. K1-sharp
#          supplies it (margin loss >= c' S^-3/2, uniform in B). Holds.
#      (b) refute C_q R_n^-q for the ENERGY PART ALONE: needs da >= c S^-3. K1-zero refutes
#          it (da = 0 exactly). The earlier version assumed (b) with no proof.
# ---------------------------------------------------------------------------


@theorem
def the_margin_does_not_decay_in_the_turn_radius():
    """K1-sharp: the margin loss is >= c' S^-3/2, uniform in the turn radius B (any B >= 2S).
    So a proposed upper bound bq = C_q B^-q (q > 0) with bq < c' S^-3/2 is violated: the
    margin does not decay in the apocentre."""
    c, Sinv32 = unknown("c'", above=0), unknown("S^ minus 3 over 2", above=0)
    bq, loss = unknown("C_q B^ minus q", above=0), unknown("margin loss")
    with given(c > 0, Sinv32 > 0, loss >= c * Sinv32, bq < c * Sinv32):
        return show(bq < loss)


@theorem
def a_positive_lower_bound_for_the_energy_part_is_false():
    """K1-zero: on an admitted (symmetric) excursion the net energy drift is da = 0 exactly.
    So no positive lower bound c S^-3 <= da holds, and the O(R_n^-q) refutation for the
    energy PART alone is unavailable. The upper bound of section 2 is unaffected."""
    c, Sinv3 = unknown("c", above=0), unknown("S^ minus 3", above=0)
    da = unknown("da energy drift")
    with given(c > 0, Sinv3 > 0, da == 0):
        return show(da < c * Sinv3)


# ---------------------------------------------------------------------------
# 4. The per-trip loss is constant in the trip index; the summing route is obstructed. The
#    absolute per-trip loss is bounded by C_L S^-3/2 (spin), CONSTANT in n: set by S, not by
#    the apocentre R_n. So the accumulated bound diverges, and a carried margin runs out.
# ---------------------------------------------------------------------------


@theorem
def the_per_trip_loss_bound_is_constant_in_the_trip_index():
    """With y = S^-1/2 the per-trip bound is L = C_L y^3 for every trip n; two trips of the
    same section S have the same absolute bound L. Nothing in L depends on the apocentre."""
    CL = unknown("C_L", above=0)
    y = unknown("y equals S^ minus 1 over 2", above=0)
    L1, L2 = unknown("L at trip n1", above=0), unknown("L at trip n2", above=0)
    with given(CL * y**3 == L1, CL * y**3 == L2):
        return show(L1 == L2)


@theorem
def the_accumulated_bound_is_unbounded():
    """For every proposed finite bound K and every positive per-trip floor L, some number of
    trips N has N L > K: the partial sums of the constant per-trip bounds are unbounded.
    (Archimedean; the section S fixes L, so the trips alone make the sum grow.)"""
    L, K, N = unknown("L", above=0), unknown("K", above=0), unknown("N", above=0)
    with given(L > 0, K >= 0, N > K / L):
        return show(N * L > K)


@theorem
def a_constant_per_trip_bound_has_a_divergent_sum():
    """S = 900 (a square), so S^{3/2} = 27000 exactly, and T = S^{3/2}. With C_L = 1 and
    j_1 = 1, the carried margin j_1 - (n-1) C_L / T first falls to <= 0 at n = 27001."""
    T, C_L, j1 = Q(27000), Q(1), Q(1)
    n = 1
    while j1 - (n - 1) * C_L / T > 0:
        n += 1
    return n == 27001 and T == 27000


@theorem
def a_finite_number_of_trips_leaves_a_positive_margin():
    """Any FINITE number of trips leaves a positive margin: if N L < J1 then J1 - N L > 0. The
    obstruction is therefore INFINITARY — no finite prefix of trips shows the margin dying,
    and no finite prefix proves it survives. This is the finite-prefix face of note 108
    section 5 (read): a finite prefix cannot separate finitely many excursions from
    infinitely many."""
    L, J1, N = unknown("L", above=0), unknown("J1", above=0), unknown("N", above=0)
    with given(L >= 0, J1 > 0, N * L < J1):
        return show(J1 - N * L > 0)


# ---------------------------------------------------------------------------
# 5. The restore dichotomy. Write J_n for the launch margin of trip n and L = Loss(S) > 0 for
#    the excursion loss bound. The S1 side gives J(re-entry) >= J_n - L. If the compact phase
#    is margin-non-increasing (J_{n+1} <= J_n - L) the margin runs out; so a common margin
#    forces the compact phase to RESTORE the loss.
# ---------------------------------------------------------------------------


@theorem
def a_carried_margin_runs_out_finitely_many_trips():
    """If the only thing known is J_{n+1} <= J_n - L with L > 0 fixed (constant in n), then
    J_n <= J_1 - (n-1) L <= 0 once (n-1) L >= J_1. No divergent series is needed: a fixed S
    fails after finitely many trips."""
    L, J1, n = unknown("L", above=0), unknown("J1", above=0), unknown("n", above=0)
    with given(L > 0, J1 > 0, (n - 1) * L >= J1):
        return show(J1 - (n - 1) * L <= 0)


@theorem
def if_the_margin_survives_the_compact_phase_restores_it():
    """If the compact phase is margin-non-increasing (J_n <= J_1 - (n-1) L) then for n large
    enough the margin is below ANY j_* > 0. Contrapositive: a common margin j_* > 0 for all n
    forces the compact phase to raise the margin by at least the loss L at the bottom of the
    range. This is obligation (O4) of r2-g1-drift-uniform-S-star section 4, made exact."""
    L, jstar, J1, n = (unknown(n, above=0) for n in ("L", "j_ times", "J1", "n"))
    Jn = unknown("J_n")
    with given(L > 0, jstar > 0, J1 > 0, Jn <= J1 - (n - 1) * L, (n - 1) * L > J1 - jstar):
        return show(Jn < jstar)


# ---------------------------------------------------------------------------
# 6. The named open pieces (deferred; not claimed here).
# ---------------------------------------------------------------------------


@theorem
def k1_up_upper_bound_read_from_theorem_A():
    """The analytic UPPER bound of K1-up on J_rho = {R >= rho} for every rho >= S: the drift
    estimates of m1o-reentry Theorem A restricted to R >= rho, constants uniform in the turn
    radius. Its hand joins 1 and 2 (radial energy, Taylor remainders, ODE existence) are not
    machine-checkable. Proved by hand in b4-s1-excursions-k1-true-loss section 2 (read)."""
    return sorry(
        "K1-up on {R >= rho}: m1o-reentry Theorem A restricted to R >= rho; constants "
        "2304, 16384, 4096/3 are its arithmetic; hand joins 1 and 2. Proved by hand in "
        "b4-s1-excursions-k1-true-loss section 2. md section 3."
    )


@theorem
def the_S2_compact_floor_and_the_next_launch():
    """S2 obligation (exact, deferred). The inbound crossing is not a launch. The compact phase
    must serve the re-entry box B_re (R = S, R' < 0, the K1 box) to the NEXT OUTWARD crossing
    of R = S with the same nearest pair, and must supply (i) a uniform COMPACT-WINDOW FLOOR:
    every gap >= d + delta_c on the compact phase and on the window one inner period after the
    launch, and (ii) a bounded diameter. Then the fresh launch margin J >= j_* > 0 for one
    j_* follows (c1-a2, a1). NOT proved here; node S2 / CORE-c5-s2tail."""
    return sorry(
        "S2: re-entry box -> next outward launch, same nearest pair, compact-window floor "
        "(class C of the t1 ledger) plus bounded diameter; the fresh margin j_* follows. "
        "Node S2 / c5. md sections 4, 5."
    )


@theorem
def the_next_launch_and_losses_reduction():
    """The next-launch-and-losses obligation is the corrected K1-up (proved here up to the
    source hand join) AND the exact S2 compact obligation (deferred). The revised reading of
    r24 is that the per-trip losses are NOT summed: a uniform margin is a compactness fact
    (bounded diameter + strict floor), not a carried or cancelled drift."""
    return (
        energy_drift_constant_adds_up()
        and eccentricity_drift_constant_adds_up()
        and the_spin_part_governs_the_margin_loss()
        and the_energy_part_of_the_margin_loss_is_bounded_by_C_S_minus_three()
        and the_margin_does_not_decay_in_the_turn_radius()
        and a_positive_lower_bound_for_the_energy_part_is_false()
        and the_per_trip_loss_bound_is_constant_in_the_trip_index()
        and the_accumulated_bound_is_unbounded()
        and a_constant_per_trip_bound_has_a_divergent_sum()
        and a_finite_number_of_trips_leaves_a_positive_margin()
        and a_carried_margin_runs_out_finitely_many_trips()
        and if_the_margin_survives_the_compact_phase_restores_it()
        and k1_up_upper_bound_read_from_theorem_A()
        and the_S2_compact_floor_and_the_next_launch()
    )


@theorem
def whole_leaf():
    return (
        the_inbound_crossing_has_negative_radial_speed()
        and an_inbound_crossing_is_not_an_outward_launch()
        and the_next_launch_and_losses_reduction()
    )


# Prints:
#
#     b4-s1-excursions-b4-cert-next-launch-and-losses checked
#
@main
def show_it():
    print("b4-s1-excursions-b4-cert-next-launch-and-losses checked")
