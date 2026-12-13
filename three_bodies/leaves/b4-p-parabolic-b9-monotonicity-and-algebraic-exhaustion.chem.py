"""Exact algebra behind b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion.md (round 2).

This leaf's two S2 tools, re-derived and sharpened:

  Part I  (r64) strict monotonicity of eps -> v*_eps, its sign (-c), the exact critical-speed
          identity, and the *rate* question: the rate is equivalent to a one-sided bound on
          the eps-derivative of the tidal response Theta, which is strictly weaker than the
          named sorry C1-eps.  A roughness ladder sign < rate < C1-eps.
  Part II (r69) algebraic-certificate exhaustion by fibre saturation (Theorem A), the rank
          case table, and the two transversality determinants.
  Part III(r70) the homoclinic channel exclusion (Theorem B), the GMPS-region corollary
          (Corollary C), HC, and the decoupled-model refutation, here made exact:
          {g = 0} equals the parabolic set {h_out = 0} with no spurious real branch.
  Part IV (r71) the spatial axial slice reduces to the restricted Sitnikov problem, which
          *carries* a parabolic escape (NI-axial is a genuine gap for the slice mechanism).

Checked here in exact fractions (via `must`) or with `show`/`given`:
  - Part I  the toy model: pushed radial energy is conserved, and the critical speed slope
    is -c/(S^4 v*), so an outward push (c > 0) LOWERS v*;
  - Part I  the push U = c (1+R^2)^-2 has U' = -4 rho, rho = R (1+R^2)^-3 <= R^-5, and
    Jacobian eigenvalues 1-6x in (-5, 1];
  - Part I  every numeric margin of the notes-15/16 re-run with the push (radial-acceleration
    margin 1/2 and 2, pair-energy margin W/2, inner-response coefficients, the D <= z/1000
    bootstrap, the section-4 budget z/16, the drift p'' <= z''/5, the speed comparison 7/10,
    and the growth-clock contradiction);
  - Part I  (NEW) the rate: 2 Phi + Theta' >= (3/2) Phi under Theta' >= -Phi/2, and
    sqrt(2K) <= 3/2 in the units K = 1, so the rate c0 = |c| S^{-7/2}/2 needs only the
    one-sided bound, not the full C^1 bootstrap;
  - Part II the dimension count (12 - 6 = 6, n = 7), the window {2,3,4}, the label counts,
    the rank case table (for d = 1..6 the only surviving rank is r = d-2 for d = 2..5, with
    none for d = 1 and none for d = 6, which would need r >= d-2 = 4 while r <= 3), and the
    two determinants (saturated family: +-1; unsaturated: (a1-b1)^2);
  - Part III(NEW) the decoupled zero set: g = R^2 (|P|^2/2 - mu/R)(|P|^2/2 + mu/R) and the
    second factor is strictly positive, so {g = 0} = {h_out = 0} exactly;
  - Part IV (NEW) the restricted Sitnikov critical axial speed v*^2 = 4 G m / w with
    w = sqrt(rho_c^2 + L^2), i.e. E3 = 0 at v*^2 = 4 G m/w (parabolic escape on the axis);
  - Part IV the planar symmetry slices: isosceles inward push, inversion and homographic
    boundedness.
Not checked: that note 16's re-run lists every place the push enters (hand join K-H); the
C^1 bootstrap in eps (named sorry C1-eps); that the rate's one-sided Theta' bound holds
(named sorry RATE-Theta); the exact tidal-response identity (p2 Prop. D and the p2 bootstrap,
quoted); Chazy/BFM/GMPS/BCR theorems (quoted, not read); the real-algebraic-geometry dimension
facts (J9, J15; J9 is the singular set of a real algebraic set having smaller dimension, as
in t2); HC, NI-axial (open).  Joins by reading: see the markdown file.  No float run.
No outside source was read.
"""

from chemlean import *
from fractions import Fraction as Frac


def must(claim: bool) -> bool:
    """Exact fractions; fail loudly on a false bool (which `show` would ignore)."""
    if not claim:
        raise AssertionError("claim is false")
    return True


# ============================================================================ Part I (r64)
# The pushed field, its standing condition, the toy model, and the rate ladder.

PUSH = Frac(1, 1024)


@theorem
def pushed_radial_energy_is_conserved():
    """Outer-potential U(R) = c R^-4.  R'' = -K/R^2 + h^2/R^3 + 4 eps c R^-5 and
    E = R'^2/2 + h^2/(2 R^2) - K/R + eps c R^-4; then dE/dt = 0."""
    r, rd, k, h, c, e = (unknown(n) for n in ("R", "Rd", "K", "h", "c", "eps"))
    with given(r > 0):
        rdd = -k / r**2 + h**2 / r**3 + 4 * e * c / r**5
        de = rd * rdd + (-(h**2) / r**3) * rd + k / r**2 * rd - 4 * e * c / r**5 * rd
        return show(de == 0)


@theorem
def outward_push_lowers_the_critical_speed():
    """At R = S: v*^2 = 2K/S - h^2/S^2 - 2 eps c S^-4.  With q = S^-4 > 0, w = v* > 0,
    2 w w' = -2 c q, so w w' = -c q; for c > 0 the slope is < 0."""
    q, w, wp, c = (unknown(n) for n in ("q", "w", "wp", "c"))
    with given(q > 0, w > 0, c > 0, w * wp == -c * q):
        return show(2 * w * wp == -2 * c * q) and show(wp == -c * q / w) and show(wp < 0)


@theorem
def inward_push_raises_the_critical_speed():
    """The sign rule: inward push (c < 0) raises v*.  The task's claimed sign is wrong."""
    q, w, c, wp = (unknown(n) for n in ("q", "w", "c", "wp"))
    with given(q > 0, w > 0, c < 0, w * wp == -c * q):
        return show(wp > 0)


@theorem
def the_two_shot_comparison_gives_escape_set_monotonicity():
    """(B) reduces to a slope of the right sign.  Fix the section data.  For c > 0 and
    eps2 > eps1 the two-shot comparison of the note-16 style shows v*_{eps2} < v*_{eps1}
    (shot 2, field eps2 at the critical speed of field 1, reaches R2' >= R1' + (7/10) w > 0
    when it leaves the unresolved region, hence leaves by R'^2 > 4/R, not by a turn).  Since
    H16 / p2 Theorem A make the escape set the half-line (v*_eps, infinity), this is also
    escape-set monotonicity: a speed above v*_{eps1} escapes in field eps2 as well.  The
    comparison uses no variation equation, only the sign chain 2 Phi + Theta' > 0 read at
    v = v*.  Checked here: the slope -c q / w stays below zero for c, q, w > 0."""
    q, w, c = (unknown(n) for n in ("q", "w", "c"))
    with given(q > 0, w > 0, c > 0):
        return show(-c * q / w < 0) and show(2 * w * (-c * q / w) == -2 * c * q)


@theorem
def the_rate_needs_only_half_of_phi_not_the_full_c1_eps():
    """(NEW) The exact identity v*^2 = A - 2 eps Phi(S) - Theta(eps) gives
    d(v*^2)/deps = -2 Phi - Theta'.  For c > 0 (Phi > 0) a one-sided bound Theta' >= -Phi/2
    already forces 2 Phi + Theta' >= (3/2) Phi > 0 and |d(v*^2)/deps| >= (3/2) Phi.  So the
    rate needs only a one-sided Lipschitz bound on Theta, strictly weaker than C1-eps
    (which bounds |Theta'| <= C S^-2 |Phi|)."""
    phi, tp = unknown("Phi"), unknown("Tp")
    with given(phi > 0, tp >= -phi / 2):
        return show(2 * phi + tp >= 3 * phi / 2) and show(2 * phi + tp > 0)


@theorem
def the_sqrt_constant_fits_under_three_halves():
    """(NEW) The rate c0 = |c| S^{-7/2}/2 needs v* >= sqrt(2K/S)(1 - o(1)) and sqrt(2K) <= 3/2;
    in the units K = 1 this is (3/2)^2 = 9/4 >= 2.  So a slope >= (3/2)|Phi|/(2v*) >=
    |c| S^{-7/2}/2 = c0 for S large in the family."""
    return must(Frac(3, 2) ** 2 >= 2) and must(Frac(9, 4) - 2 == Frac(1, 4))


@theorem
def the_roughness_ladder_sign_then_rate_then_c1_eps():
    """(NEW) Three increasingly strong conclusions and their thresholds on |Theta'|/(|Phi|):
    the SIGN (strict monotonicity) needs Theta' > -2|Phi| and is proved by the comparison with
    no Theta' bound at all; the RATE needs Theta' >= -(1/2)|Phi| (one-sided, open: RATE-Theta);
    C1-eps needs |Theta'| <= C S^-2 |Phi| (two-sided, smoother, open: C1-eps).  1/2 < 2."""
    return must(Frac(1, 2) < 2) and must(Frac(1, 2) > 0)


# ------------------------------------------------ the push geometry


@theorem
def the_analytic_push_has_derivative_minus_four_rho():
    """U(R) = (1+R^2)^-2, so U'(R) = -4 rho(R) with rho = R (1+R^2)^-3."""
    r = unknown("R")
    with given(r > 0):
        s = 1 + r**2
        u_prime = -2 * s ** (-3) * (2 * r)
        rho = r * s ** (-3)
        return show(u_prime == -4 * rho)


@theorem
def rho_is_at_most_R_to_the_minus_five():
    """rho = R/(1+R^2)^3 <= R/R^6 = R^-5, since (1+R^2)^3 >= R^6."""
    r = unknown("R")
    with given(r > 0):
        return show((1 + r**2) ** 3 - r**6 > 0)


@theorem
def push_jacobian_eigenvalues_lie_in_minus_five_one():
    """D[4 c rho(R) Y/R] = 4 c (1+R^2)^-3 (I - 6 x l l^T), x = R^2/(1+R^2) in [0,1).
    Eigenvalues 1 (twice) and 1 - 6x in (-5, 1], so the norm is <= 20 |c| R^-6."""
    x = unknown("x")
    with given(x >= 0, x < 1):
        return show(1 - 6 * x > -5) and show(1 - 6 * x <= 1)


# ------------------------------------------------ notes 15/16 re-run with the push (K-H)


@theorem
def margin_M1_radial_acceleration_bounds_survive_the_push():
    """Note 15: pull g in [225/256, 16/9] (in K/R^2), h^2/R^3 <= (3/8)/R^2.  The push adds
    <= (4|eps c|S^-3)/R^2 <= (1/256)/R^2 by (P).  Upper 3/8 - 225/256 + 1/256 = -1/2;
    lower -16/9 - 1/256 >= -2."""
    p = 4 * PUSH
    return (
        must(p == Frac(1, 256))
        and must(Frac(3, 8) - Frac(225, 256) + p == Frac(-1, 2))
        and must(-Frac(16, 9) - p >= -2)
    )


@theorem
def margin_M2_pair_energy_stays_below_minus_half_W():
    """E <= -W, outer kinetic >= 0, |far potential| <= W/4 (S >= a + 4B/W), |push potential|
    <= W/4.  Then E_pair = E - kin - far - push <= -W/2."""
    e, kin, far, push, w = (unknown(n) for n in ("E", "kin", "far", "push", "W"))
    with given(w > 0, e <= -w, kin >= 0, far >= -w / 4, push >= -w / 4):
        return show(e - kin - far - push <= -w / 2)


@theorem
def margin_M3_inner_response_coefficients_still_fit_C():
    """Note 16 section 3 with the push (s2-l3 section 3.4).  The response coefficient of z/m^2
    is 5 + 5/1024, up from 5.  The derivative bound carries 45 + 5/1024 for z/m^2 (that is,
    5 + 5/1024 plus 40) and 52 for d/m^2.  With B, J >= 1 every coefficient fits under
    C = 64 J B^2."""
    c_z = 5 + 5 * PUSH + 40
    c_d = 4 + 8 + 40
    return must(Frac(15, 4) <= 64) and must(c_z <= 64) and must(c_d <= 64)


@theorem
def margin_M3_the_energy_term_is_bounded_by_z():
    """T_E = (|lambda|/4)(U(S) - U(R2)), U(S) - U(R2(s)) = int 4 rho R2' <= 8 S^-1/2 int rho,
    and z >= (255/256)|lambda| I(t): int T_E <= (512/255) S^-1/2 z."""
    return must(Frac(1, 4) * 8 == 2) and must(2 / Frac(255, 256) == Frac(512, 255))


@theorem
def bootstrap_gives_D_at_most_z_over_1000():
    """D <= C (9 z + 8 D)/sqrt S + (C/64)(512/255) z/sqrt S with sqrt S >= 20000 C."""
    k = Frac(9) + Frac(512, 255 * 64)
    bound = (k / 20000) / (1 - Frac(8, 20000))
    return must(bound <= Frac(1, 1000))


@theorem
def section_four_error_budget_still_fits_one_sixteenth():
    """Errors in Delta Y''/beta - (2 z e - p): direction (6/256)(5z/4), inner offsets
    2D <= z/500, push Jacobian 20 kappa PUSH (5z/4), kappa = (512/511)^6 (513/512)^3.
    Sum <= z/16, so z'' >= 31 beta z/16 and |p''| <= z''/5."""
    kappa = Frac(512, 511) ** 6 * Frac(513, 512) ** 3
    budget = Frac(6, 256) * Frac(5, 4) + Frac(2, 1000) + 20 * kappa * PUSH * Frac(5, 4)
    return must(kappa <= Frac(103, 100)) and must(budget <= Frac(1, 16))


@theorem
def transverse_drift_is_at_most_a_fifth_of_the_radial():
    """z'' >= (31/16) beta z + (255/256) lam rho, |p''| <= (5/16) beta z + lam rho/256."""
    return must(Frac(5, 16) <= Frac(31, 16) / 5) and must(Frac(1, 256) <= Frac(255, 256) / 5)


@theorem
def the_pushed_shot_is_strictly_faster_outward():
    """R2' - R1' >= (255/256 - 1/4) w - loss_curv - loss_trans >= 7/10 w > 0, so shot 2
    cannot turn out of the common unresolved prefix; it leaves by R'^2 > 4/R."""
    loss_curv = Frac(1, 128) * Frac(5, 2) * Frac(2, 3)
    loss_trans = Frac(5, 2) * Frac(2, 3) * Frac(1, 2048)
    net = Frac(255, 256) - Frac(1, 4) - loss_curv - loss_trans
    return must(loss_curv == Frac(5, 384)) and must(net >= Frac(7, 10))


@theorem
def a_linearly_growing_gap_cannot_fit_two_unresolved_shots():
    """z >= w1 (t-1) and z <= R1 + R2 <= 2 (S^(3/2) + 3t)^(2/3).  Cubing:
    w1^3 (t-1)^3 <= 8 (A + 3t)^2, A = S^(3/2) >= 1, w1 <= 1.  At
    t = 1 + 64 (A+4)^2 / w1^3 the left side already exceeds the right."""
    a, w1 = unknown("A"), unknown("w1")
    with given(a >= 1, w1 > 0, w1 <= 1):
        t = 1 + 64 * (a + 4) ** 2 / w1**3
        lhs = w1**3 * (t - 1) ** 3
        rhs = 8 * (a + 3 * t) ** 2
        return show(lhs > rhs)


@theorem
def the_exact_critical_speed_identity_and_the_rate_reduction():
    """The p2 identity (Prop. D and the bootstrap), quoted: along the critical shot,
    v*_eps^2 = 2K/S - |b|^2/S^2 - 2 eps Phi(S) - Theta(eps), Theta = O(S^-3).  Hence the
    whole rate question is the eps-derivative of the tidal response Theta (named sorry
    TIDAL-ID / RATE-Theta)."""
    return sorry("TIDAL-ID: v*^2 = 2K/S - |b|^2/S^2 - 2 eps Phi(S) - Theta(eps), Theta = O(S^-3), d(v*^2)/deps = -2 Phi - Theta'")


@theorem
def the_rate_one_sided_bound_is_weaker_than_c1_eps():
    """The rate needs |Theta'| bounded below by -(1/2)|Phi| one-sided.  C1-eps gives the
    two-sided |Theta'| <= C S^-2 |Phi|.  For S large C S^-2 <= 1/2, so C1-eps implies the
    rate's input; the converse is false.  (The rate input is named RATE-Theta.)"""
    return sorry("RATE-Theta: a uniform one-sided bound Theta' >= -(1/2) Phi(S) on the critical shot (weaker than C1-eps)")


@theorem
def the_eps_c1_bootstrap_is_the_only_missing_smoothness_step():
    """Sublemma C1-eps, kept for completeness: the p2 weighted first and second variations
    with eps added give C^1 in eps and dv*/deps = -(Phi(S)/v*)(1 + O(S^-2)).  Not needed for
    strict monotonicity, and stronger than the rate needs."""
    return sorry("C1-eps: weighted first and second variations in eps; v* is C^1 in eps with slope ~ -Phi/v*")


# ============================================================================ Part II (r69, r70)
# Fibre saturation, the rank window, and the homoclinic exclusion.

PHASE_DIM = 12
INTEGRALS = 6  # E, L, P (2), G (2)
M_DIM = PHASE_DIM - INTEGRALS  # 6
N = M_DIM + 1  # 7
LABELS = 3  # (c_in, omega, theta_inf)
P_INF_IN_M = LABELS + 1  # plus the binary phase
ORBITS_OF_W = M_DIM - 1 - 1  # W has dimension 5; its orbit space has dimension 4


@theorem
def the_fibre_has_dimension_six_and_sigma_has_dimension_five_in_it():
    """12 - 6 = 6 = n - 1, so n = 7.  Sigma is a hypersurface of M: dimension n - 2 = 5."""
    return M_DIM == 6 and N == 7 and (N - 2) + INTEGRALS == PHASE_DIM - 1


def admitted(d):
    """A local dimension d of an invariant variety passes the three tests: not open in M
    (t2 Theorem 8), not a hypersurface of M (t2 Theorem 7), not a curve or point (L5' Thm 5)."""
    return d < N - 1 and d != N - 2 and d >= 2


@theorem
def the_dimension_window_is_two_to_four():
    """d from 0 to 6: exactly 2, 3, 4 survive.  Window [2, n-3] with n = 7."""
    return [d for d in range(0, M_DIM + 1) if admitted(d)] == [2, 3, 4] == list(range(2, N - 3 + 1))


@theorem
def the_label_counts():
    """P_inf meet M has dimension 4 = 3 labels + 1 phase.  W = W^s(P_inf) has dimension 5.
    Its orbit space has dimension 4 = 3 labels + 1 phase offset sigma.  W^s(gamma) is 2."""
    return (
        P_INF_IN_M == 4
        and P_INF_IN_M + 1 == N - 2
        and ORBITS_OF_W == LABELS + 1
        and 1 + 1 == 2
    )


def rank_survives(d, r):
    """N is a d-dim invariant piece of W; orbit space dim d-1.  The label map has rank r; its
    fibres lie in the sigma circle (dim <= 1), so d-1-r <= 1, i.e. r >= d-2.  Also r <= d-1.
    r = d-1 is excluded (the omega-limit loops over a (d-1)-family fill a d-dim C^1 set inside
    Z0 meet {s=0}, of dim <= d-1, J15)."""
    return 0 <= r <= LABELS and r <= d - 1 and d - 1 - r <= 1 and r != d - 1


@theorem
def fibre_saturation_case_analysis():
    """Theorem A.  For d = 1..6 the only surviving ranks are r = d-2 for d = 2..5; there is
    none for d = 1 and none for d = 6 (d = 6 would need r >= d-2 = 4, but r <= LABELS = 3).
    So 2 <= d <= 5 (L5' Theorem 5 without Bezout), and V_x contains W^s(gamma_c) for a
    (d-2)-dimensional family C of labels."""
    surviving = {d: [r for r in range(0, LABELS + 1) if rank_survives(d, r)] for d in range(1, 7)}
    return surviving == {1: [], 2: [0], 3: [1], 4: [2], 5: [3], 6: []}


a1, a2, a3, b1 = unknown("a1"), unknown("a2"), unknown("a3"), unknown("b1")


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    total = 0
    for j in range(len(rows)):
        minor = [row[:j] + row[j + 1 :] for row in rows[1:]]
        total = total + (-1) ** j * rows[0][j] * det(minor)
    return total


@theorem
def a_saturated_family_crosses_every_channel_graph():
    """Orbit-space coordinates (c1, c2, c3, sigma).  A channel is the graph sigma = sigma_h(c)
    with slopes a1, a2, a3.  A saturated family (Theorem A) holds the sigma direction.  The
    sigma direction and the three graph vectors span R^4 whatever the slopes: det = +-1."""
    rows = [[0, 0, 0, 1], [1, 0, 0, a1], [0, 1, 0, a2], [0, 0, 1, a3]]
    return show(det(rows) * det(rows) == 1)


@theorem
def an_unsaturated_family_can_be_tangent_to_a_channel():
    """Without the sigma direction a family with slope b1 spans R^4 only if b1 != a1: the
    determinant is a1 - b1 up to sign.  This is why Theorem A is needed first."""
    rows = [[1, 0, 0, b1], [1, 0, 0, a1], [0, 1, 0, a2], [0, 0, 1, a3]]
    return show(det(rows) * det(rows) == (a1 - b1) ** 2)


@theorem
def chazy_binary_limit_and_stable_manifolds():
    """J11 and J12 (quoted, not read): Chazy's parabolic asymptotics, and BFM20's analytic
    stable manifold of each periodic orbit at infinity, smooth in the base orbit."""
    return sorry("J11, J12: Chazy 1922 (not read; L5' J4) and BFM20 via GMPS22 outline (BFM not read)")


@theorem
def real_algebraic_dimension_facts():
    """J9, J15 (quoted, not re-read): Zariski closure keeps dimension; a real polynomial not
    vanishing on an irreducible set cuts it in smaller dimension; a real algebraic set
    contains no C^1 submanifold of larger dimension; and the singular set of a real algebraic
    set has smaller dimension (J9, real geometry as in t2)."""
    return sorry(
        "J9, J15: BCR real-algebraic dimension theory "
        "(and the singular set of smaller dimension, J9)"
    )


@theorem
def minimal_invariant_variety_exists_and_is_smallest():
    """L5' Theorem 1 (re-read, not re-derived): V_x is Q-defined for rational x, irreducible,
    flow invariant, and contained in every invariant real algebraic set through x."""
    return sorry("L5' Theorem 1")


@theorem
def fibre_saturation():
    """Theorem A.  If V meet U is nonempty and inside W, and d = dim V_x, then 2 <= d <= 5
    (d = 6 would need a label rank r >= d-2 = 4, but r <= 3), and there is a
    (d-2)-dimensional C^1 family C of labels with W^s(gamma_c) inside V_x for every c in C."""
    return (
        the_label_counts()
        and fibre_saturation_case_analysis()
        and chazy_binary_limit_and_stable_manifolds()
        and real_algebraic_dimension_facts()
        and minimal_invariant_variety_exists_and_is_smallest()
    )


@theorem
def gmps_channels_and_lambda_lemma():
    """J13, J14, J16 (quoted/hand, not read): GMPS22 transversal homoclinic channels to
    infinity; the parabolic Lambda lemma, run backward; and its lift to M."""
    return sorry("J13, J14, J16: GMPS22 channels and parabolic Lambda lemma (body not read); lift hand")


@theorem
def homoclinic_exclusion():
    """Theorem B.  If a label of the family C of Theorem A is the forward label of a
    transversal homoclinic channel, then V meet U inside W is impossible."""
    return (
        fibre_saturation()
        and a_saturated_family_crosses_every_channel_graph()
        and gmps_channels_and_lambda_lemma()
        and real_algebraic_dimension_facts()
    )


@theorem
def the_lemma_holds_over_the_gmps_channel_region():
    """Corollary C.  In the GMPS regime no point of V meet U has its label in the channel
    region R_h; if every point has its label there, V meet U is empty.  The lemma, there."""
    return homoclinic_exclusion()


@theorem
def homoclinic_crossing_outside_the_known_regime():
    """HC (open).  For each x in W, some label in the family C of Theorem A lies in R_h.
    This is the exact remaining gap of IVW after Theorem B."""
    return sorry("HC: a transversal homoclinic channel over a label of x, outside the GMPS regime")


@theorem
def the_window_is_empty_from_hc():
    """IVW follows from Theorem B plus HC (and the planar slices plus NI-axial).  The
    implication "HC implies IVW" is what is assembled here: Theorem B is the easy direction,
    and the converse (IVW implies HC) is not proved here."""
    return homoclinic_exclusion() and homoclinic_crossing_outside_the_known_regime()


# ------------------------------------------------------ the decoupled-model refutation


X, Y, U, W, R, mu = (unknown(s) for s in ("X", "Y", "U", "W", "R", "mu"))


@theorem
def decoupled_outer_kepler_energy_is_kept():
    """Decoupled model (no tide): Q = (X,Y), P = (U,W), R = |Q|.  h_out = |P|^2/2 - mu/R is
    kept, so {h_out = 0} is invariant: every orbit in it is a parabolic escape."""
    with given(R > 0, mu > 0, R**2 == X**2 + Y**2):
        h = (U**2 + W**2) / 2 - mu / R
        rates = [(X, U), (Y, W), (U, -mu * X / R**3), (W, -mu * Y / R**3), (R, (X * U + Y * W) / R)]
        return show(change(h, rates) == 0)


@theorem
def decoupled_zero_set_is_exactly_the_parabolic_set():
    """(NEW, sharpened) g = |P|^4 |Q|^2/4 - mu^2 = R^2 (|P|^2/2 - mu/R)(|P|^2/2 + mu/R).
    The second factor is strictly positive (|P|^2 >= 0, mu/R > 0, R > 0), so {g = 0} is
    EXACTLY {h_out = 0}, the parabolic set.  Hence V = {g = 0} is an invariant real algebraic
    hypersurface equal to the parabolic set: the lemma is FALSE without the coupling."""
    K = U**2 + W**2
    with given(R > 0, mu > 0, R**2 == X**2 + Y**2):
        g = K**2 * (X**2 + Y**2) / 4 - mu**2
        factor = R**2 * (K / 2 - mu / R) * (K / 2 + mu / R)
        second_factor_strictly_positive = R**2 * (K / 2 + mu / R) > 0
        return show(g == factor) and show(second_factor_strictly_positive)


@theorem
def the_barrier_identity():
    """Assemble the decoupled barrier: {h_out = 0} invariant, and equal to {g = 0}."""
    return decoupled_outer_kepler_energy_is_kept() and decoupled_zero_set_is_exactly_the_parabolic_set()


# ------------------------------------------------------ Part IV (r71): the axial slice


G, m, m3, x, a2, rho, e_abs = (unknown(s) for s in ("G", "m", "m3", "x", "a2", "rho", "Eabs"))
v_ax, w_ax = unknown("vax"), unknown("wax")


@theorem
def restricted_axial_slice_carries_a_parabolic_escape():
    """(NEW) The spatial axial slice (rotation by pi about the axis with the swap of equal
    masses m1 = m2 = m) is, with the third body on the axis and the pair a horizontal Kepler
    pair, the (finite-mass) Sitnikov configuration.  In the restricted model (third body of
    zero mass, pair circular, half-separation rho_c) the axial energy
    E3 = Ldot^2/2 - 2 G m / sqrt(rho_c^2 + L^2) is kept, and its zero is the parabolic escape:
    with w = sqrt(rho_c^2 + L^2), E3 = 0 at v^2 = 4 G m / w.  So the slice meets Sigma; the
    planar-slice mechanism (slice disjoint from W) does NOT extend to it.  (NI-axial.)"""
    with given(
        G > 0,
        m > 0,
        w_ax > 0,
        v_ax**2 * w_ax == 4 * G * m,
        example=[G == 1, m == 1, v_ax == 2, w_ax == 1],
    ):
        return show(v_ax**2 * w_ax / 2 - 2 * G * m == 0)


@theorem
def axial_slice_escape_threshold_is_positive():
    """The critical axial speed is positive and finite: v*^2 = 4 G m / w with w > 0."""
    with given(G > 0, m > 0, w_ax > 0):
        return show(4 * G * m / w_ax > 0)


@theorem
def the_axial_spatial_slice_is_not_covered():
    """NI-axial (open in full, resolved for the restricted model here): the axial slice
    carries a parabolic escape, so it is not disjoint from W and the r2-g5 planar-slice
    argument does not reach it.  It is closed only by HC over its own labels (the Sitnikov
    homoclinic tangle), which is not proven here."""
    return (
        restricted_axial_slice_carries_a_parabolic_escape()
        and sorry("NI-axial: HC over the axial slice's labels (the Sitnikov channel); not proven")
    )


# ------------------------------------------------------------ planar symmetry slices (r2-g5 Thm 2)


@theorem
def planar_isosceles_slice_has_an_inward_push():
    """r2-g5 Theorem 1.  q1 = (x,y), q2 = (-x,y), q3 = (0,z), rho^2 = x^2 + (z-y)^2 >= x^2.
    x'' = -G m/(4x^2) - G m3 x/rho^3 < 0 and U <= G m (m/2 + 2 m3)/x."""
    with given(x > 0, a2 >= 0, rho > 0, rho**2 == x**2 + a2, G > 0, m > 0, m3 > 0, e_abs > 0):
        first = show(rho >= x)
        xdd = -G * m / (4 * x**2) - G * m3 * x / rho**3
        second = show(xdd < 0)
        u_bound = G * m * m / (2 * x) + 2 * G * m * m3 / rho
        third = show(u_bound <= G * m * (m / 2 + 2 * m3) / x)
    return first and second and third


@theorem
def planar_inversion_slice_is_bounded_at_negative_energy():
    """r2-g5 row 4.  q2 = -q1, q3 = 0, s = |q1|.  U = G m^2/(2s) + 2 G m m3/s >= |E| gives
    s <= G m (m/2 + 2 m3)/|E|.  Nobody leaves."""
    s = unknown("s")
    with given(s > 0, G > 0, m > 0, m3 > 0, e_abs > 0, G * m * (m / 2 + 2 * m3) >= e_abs * s):
        return show(s * e_abs <= G * m * (m / 2 + 2 * m3)) and show(
            G * m * m / (2 * s) + 2 * G * m * m3 / s == G * m * (m / 2 + 2 * m3) / s
        )


@theorem
def homographic_orbits_are_bounded_at_negative_energy():
    """r2-g5 row 5.  A homographic motion has fixed shape, U = u0/rad with u0 > 0; U >= |E|
    gives rad <= u0/|E|.  All distances bounded, nobody leaves."""
    u0, rad, e_abs2 = unknown("u0"), unknown("rad"), unknown("Eabs2")
    with given(u0 > 0, rad > 0, e_abs2 > 0, u0 >= e_abs2 * rad):
        return show(rad <= u0 / e_abs2)


@theorem
def planar_proper_symmetry_slices_hold_no_sigma():
    """r2-g5 Theorem 2, on the list J10 (hand, unchecked against a source): collinear, isosceles,
    central and homographic proper planar slices carry no Sigma at E < 0."""
    return (
        planar_isosceles_slice_has_an_inward_push()
        and planar_inversion_slice_is_bounded_at_negative_energy()
        and homographic_orbits_are_bounded_at_negative_energy()
        and sorry("J10: the finite-order isometry-with-permutation list; collinear row (r2-g5 Theorem 2, row 1)")
    )


# ============================================================================ the assembly


@theorem
def the_certificate_half_toolkit():
    """The two S2 tools and what each needs.  Part I (monotonicity, sign corrected) uses only
    notes 15 and 16 and the hand joins K-H, K-C, K1.  Part II (fibre saturation) uses J1, J9,
    J11, J12, J15, L5' Theorem 1 and, for the GMPS corollary, J13, J14, J16.  Independent."""
    return (
        margin_M1_radial_acceleration_bounds_survive_the_push()
        and section_four_error_budget_still_fits_one_sixteenth()
        and fibre_saturation()
        and homoclinic_exclusion()
    )


@theorem
def the_open_remainder_is_rate_c1eps_hc_ni_axial():
    """What the certificate half leaves open: RATE-Theta and C1-eps (Part I, the rate /
    smoothness in eps); HC (a channel outside the GMPS regime, Part II / the axial slice);
    and the review of notes 15 and 16 that Part I's (A) and (B) rest on."""
    return (
        the_rate_one_sided_bound_is_weaker_than_c1_eps()
        and the_eps_c1_bootstrap_is_the_only_missing_smoothness_step()
        and homoclinic_crossing_outside_the_known_regime()
        and the_axial_spatial_slice_is_not_covered()
    )
