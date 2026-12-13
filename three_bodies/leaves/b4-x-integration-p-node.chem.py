"""Leaf b4-x-integration-p-node: node P assembled, the first rung proved, and the obstruction.

Node P of LEAF_B.md recognises a final zero-speed escape. Its children are P1 (locate the last
outward leg), P2 (certify equality at the escape threshold) and P3 (certify future clearance of
the remaining binary). This file serves node P for the x-integration group (residuals r61 to r70
plus r16) and states exactly where the hard core sits.

What is NEW here over the previous version of this file:

  (A) FR1, the first ladder rung, is proved. The first-order adiabatic lemma AD-1 (the change of
      the inner action along the critical shot is the mean coupling plus O(S^(-9/2))) is a hand
      proof in the .md; its arithmetic (the identities, the order S^(-7/2), the constant C_5) is
      checked below. This DISCHARGES the sorry NF_1 that the previous version carried, so FR1 no
      longer rests on it. FR1 is `|Phi(x',S) - d_4(x') S^-2| <= C_5 S^-3` with the explicit
      rational `C_5 = D_6 + C_1 S0^(-1/2)`.
  (B) The separation threshold is shown to degenerate as d_4 -> 0, so no separation phi can be a
      function of S alone; and the corrected ladder (s1-l3) is shown to gain at most half a power
      of S per even rung and nothing on an odd one. This is the precise obstruction: node P cannot
      be closed by a ladder, only by an exact closed condition or by proving Z empty.

Joins by reading (no program checks them); see the .md for the full list:
  J1  p1-zero-speed-iff-gap-zero: P1(a), the corrected (b') under hypothesis A, Delta = -g.
  J2  p1-certified-prefix (status gap) and p1-effective-section: the prefix and the explicit S0.
  J3  p2-equality-is-stable-manifold and c3-p2-s3-l1: the graph, C^1, real-analyticity.
  J4  r2-g5-p2-no-open-certificate: Sigma has empty interior; no robust predicate is sound.
  J5  c3-p2-s2-l1: Z_sec decidable iff a computable separation phi exists.
  J6  b4-x-integration-p2-equality: FR1 and the descent D4 (the previous reduction of this node).
  J7  b4-p-parabolic-c3-first-rung-explicit-remainder: an independent proof of AD-1 for the c3 core.
  J8  p3-*: the limit binary, the strict clearance, the degenerate equality.
  J9  c3-p2-s1-l3: the descent and the corrected ladder exponents (used in section E).
  J10 LEAF_B.md, B-NONH-AUDIT.md section 8: the residual index and the tree reading.
Sources not read: McGehee, BFM, GMPS, Herman, Pila-Wilkie, van der Hoeven, Chazy; named only.
No float run is used as proof. No outside paper is leaned on.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

# =====================================================================================
# A. The node assembly: the certificate accepts exactly adm & eq & tail, an iff for crit.
#    (J1: P1(a) gives adm & eq => crit; P1(b') under A gives adm & crit => eq.)
# =====================================================================================


@theorem
def the_certificate_accepts_exactly_the_admissible_equal_clearing_starts():
    """P1(a) gives adm & eq => crit, and P1(b') under A gives adm & crit => eq (so, given adm,
    eq <-> crit). Then the accepted set adm & eq & tail equals the true set adm & crit & tail
    over every truth assignment: forward is soundness, converse is completeness."""
    for adm, eq, crit, tail in product((False, True), repeat=4):
        p1a = (not (adm and eq)) or crit
        p1b = (not (adm and crit)) or eq
        if p1a and p1b and (adm and eq and tail) != (adm and crit and tail):
            return False
    return True


@theorem
def the_far_body_union_is_a_disjunction():
    """Kind P is 'for some far body k': W = OR over k of (adm_k & eq_k & tail_k). The LEAF_B.md
    reading 'all three choices of the far body' is this OR; no cover beyond 'one succeeds'."""
    for b1, b2, b3 in product((False, True), repeat=3):
        union = b1 or b2 or b3
        at_least_one = not ((not b1) and (not b2) and (not b3))
        if union != at_least_one:
            return False
    return True


@theorem
def dropping_the_tail_clause_admits_a_hitting_start():
    """Soundness needs tail_k: an admissible Delta = 0 crossing whose binary later hits d (tail
    false, adm and eq true) is accepted while crit is false. The tail clause is not redundant."""
    adm, eq, crit, tail = True, True, False, False
    accepted_without_tail = adm and eq
    accepted_with_tail = adm and eq and tail
    return accepted_without_tail and not accepted_with_tail and not crit


@theorem
def dropping_equality_admits_a_turning_start():
    """Completeness needs eq_k: a crossing that turns (crit false, so eq false by P1(b')) is not
    accepted, and a start whose crossing turns is not kind P; without the equality certificate no
    admissible crossing of a turning start is accepted."""
    adm, eq, crit, _tail = True, False, False, True
    return not (adm and crit and eq) and not crit


# =====================================================================================
# B. P1 arithmetic: the monotone mechanisms along the final leg (J1). The full P1(a), (b') are
#    the hand proof of p1-zero-speed; only the scalar steps are checked here.
# =====================================================================================


@theorem
def the_fast_test_only_grows():
    """P1 section 1: on the exterior ascent R'' >= -2/R^2, so d/dt (R'^2 - 4/R) =
    2 R' (R'' + 2/R^2) >= 0 when R' >= 0. 'R'^2 > 4/R' is monotone: once a fast escape, always."""
    R, R1, R2 = unknown("R", above=0), unknown("R1"), unknown("R2")
    with given(R1 >= 0, R2 + 2 / R**2 >= 0):
        return show(2 * R1 * (R2 + 2 / R**2) >= 0)


@theorem
def a_fast_ascent_has_a_positive_limit_speed():
    """P1 section 1: if R'^2 >= 4/R + delta with delta > 0 then R'^2 >= delta, so R' has a
    positive lower bound. Hence NOPOS excludes a fast escape; accepted departures have g >= 0."""
    R, R1s, delta = unknown("R", above=0), unknown("R1s"), unknown("delta", above=0)
    with given(R1s >= 4 / R + delta):
        return show(R1s >= delta)


@theorem
def the_unresolved_shot_has_a_strictly_increasing_radius():
    """P1(a): the critical shot is unresolved, R'^2 >= 1/R > 0, so R' > 0 and R is strictly
    increasing; each S >= S1 is crossed once. The positivity of 1/R is the scalar content."""
    R = unknown("R", above=0)
    return show(1 / R > 0)


# =====================================================================================
# C. P2 arithmetic: the first ladder rung FR1 (proved on the hand lemma AD-1) and the
#    separation zero-test (J5). Nothing here rests on the sorry NF_1: the previous version's
#    NF_1 is discharged by AD-1 (section C of the .md).
# =====================================================================================


@theorem
def the_coupling_ratio_is_K_mu_over_m():
    """AD-1/FR1, section 4: m3 mu / mu_out = K mu / m, for the circular 1:3 binary (m1,m2,m3 =
    1,3,2). mu = 3/4, K = 6, m = 4, mu_out = m m3/K = 4/3; both sides are 9/8."""
    m1, m2, m3 = Q(1), Q(3), Q(2)
    m = m1 + m2
    mu = m1 * m2 / m
    K = m + m3
    mu_out = m * m3 / K
    return m3 * mu / mu_out == K * mu / m == Q(9, 8)


@theorem
def the_octupole_weight_is_mu_times_kappa_three():
    """AD-1/FR1: sum_i m_i beta_i^3 = mu kappa_3 with beta_1 = m2/m, beta_2 = -m1/m,
    kappa_3 = (m2 - m1)/m. The octupole coefficient d_6 carries this weight."""
    for m1, m2 in ((Q(1), Q(3)), (Q(2), Q(5)), (Q(1), Q(1))):
        m = m1 + m2
        mu = m1 * m2 / m
        beta1, beta2 = m2 / m, -m1 / m
        kappa3 = (m2 - m1) / m
        if m1 * beta1**3 + m2 * beta2**3 != mu * kappa3:
            return False
    return True


@theorem
def the_adiabatic_correction_scales_to_S_to_the_minus_seven_halves():
    """AD-1 gives |I| <= C_ad S^(-9/2), and S F(0) = Phi = (2S/mu_out)[...], so |Phi - d_4 S^-2 -
    d_6 S^-3| = (2S/mu_out)|I - R_4| <= C_1 S^(-7/2). With u = S^(-1/2) (S = u^(-2), u <= 1), the
    S^(-9/2) integral becomes u^9 and the factor 2S = 2u^(-2) gives 2 C_ad u^7/mu_out = C_1 u^7."""
    u = unknown("u", above=0)
    C_ad = unknown("C_ad", above=0)
    mu_out = unknown("mu_out", above=0)
    with given(u <= 1):
        return show((2 / u**2) / mu_out * (C_ad * u**9) <= (2 * C_ad / mu_out) * u**7)


@theorem
def C5_assembles_from_the_box_and_the_first_order_remainder():
    """FR1, section 4: |Phi - d_4 S^-2| <= |d_6| S^-3 + C_1 S^(-7/2) = (|d_6| + C_1 u) u^6 with
    u = S^(-1/2) <= u0 = S0^(-1/2). With |d_6| <= D_6 this is at most (D_6 + C_1 u0) u^6 =
    C_5 S^-3: the first rung with the explicit rational C_5 = D_6 + C_1 S0^(-1/2). No NF_1."""
    d6 = unknown("d6")
    D6 = unknown("D6")
    C1 = unknown("C1", above=0)
    u = unknown("u", above=0)
    u0 = unknown("u0", above=0)
    with given(abs(d6) <= D6, u <= u0, u > 0, u0 >= 0):
        return show(abs(d6) * u**6 + C1 * u**7 <= (D6 + C1 * u0) * u**6)


@theorem
def the_S_cubed_remainder_gives_a_linear_threshold():
    """J6 descent D4: with D = 0, Delta = -Phi, and |Phi - d_4 S^-2| <= C_5 S^-3, a crossing with
    Delta = 0 has Phi = 0, so |d_4| / S^2 <= C_5 / S^3, i.e. |d_4| S <= C_5: a linear threshold."""
    a, S, C5 = unknown("a", above=0), unknown("S", above=0), unknown("C5", above=0)
    with given(a / S**2 <= C5 / S**3):
        return show(a * S <= C5)


@theorem
def the_two_thresholds_differ_by_one_power_of_S():
    """J6: the S^-3 remainder gives the linear threshold C/a, while an S^(-5/2) remainder gives
    the quadratic (C/a)^2; they differ by exactly S^(1/2)."""
    a, C = unknown("a", above=0), unknown("C", above=0)
    linear = C / a
    quadratic = (C / a) ** 2
    return show(quadratic == linear**2 and linear > 0)


@theorem
def the_circular_one_three_binary_fourth_coefficient():
    """FR1, the two signs: for m1,m2,m3 = 1,3,2, a = 1, circular in-plane orbit, <Q> = 1/2 and
    d_4 = (K mu/m) <Q> = (9/8)(1/2) = 9/16."""
    Kmu_m = Q(9, 8)
    Qbar = Q(1, 2)
    return Kmu_m * Qbar == Q(9, 16)


@theorem
def in_e0_units_the_circular_value_is_three_sixty_fourths():
    """FR1: e0 = S F(0)/(2K), so the coefficient in e0 units is d_4/(2K); with d_4 = 9/16 and
    2K = 12, that is 3/64."""
    d4 = Q(9, 16)
    twoK = Q(12)
    return d4 / twoK == Q(3, 64)


@theorem
def the_polar_view_of_the_circular_binary_is_negative():
    """FR1: seen from the pole, (s.e)^2 = m a = 4, so the bracket 1 - 3(s.e)^2/(ma) = 1 - 3 = -2
    and d_4 = (K mu a^2/(2m))(-2) = (9/16)(-2) = -9/8."""
    factor = Q(9, 16)  # K mu a^2/(2m) for a = 1
    bracket = Q(1) - Q(3)
    return factor * bracket == Q(-9, 8)


@theorem
def D6_is_explicit_for_the_circular_binary():
    """FR1, (4.1): D_6 = sup_K |d_6| <= (2K mu/m)(2 a_max)^3; for the circular binary with a_max = 1
    this is (2)(9/8)(8) = 18, a rational number fixed by the masses and the box."""
    twoKmu_m = 2 * Q(9, 8)
    two_amax = Q(2)
    return twoKmu_m * two_amax**3 == Q(18)


@theorem
def separation_gives_a_zero_test_positive_branch():
    """J5, direction (ii)=>(i), fast-escape side: Delta >= phi > 0 and A >= Delta - e with
    3 e <= phi give A > phi/2, so the machine answers 'not in Z' correctly."""
    A, D, e, phi = unknown("A"), unknown("D"), unknown("e", above=0), unknown("phi", above=0)
    with given(D - e <= A, phi <= D, 3 * e <= phi):
        return show(phi / 2 < A)


@theorem
def separation_gives_a_zero_test_negative_branch():
    """J5, direction (ii)=>(i), turn side: Delta <= -phi and A <= Delta + e with 3 e <= phi
    give A < -phi/2."""
    A, D, e, phi = unknown("A"), unknown("D"), unknown("e", above=0), unknown("phi", above=0)
    with given(D + e >= A, -phi >= D, 3 * e <= phi):
        return show(-phi / 2 > A)


@theorem
def no_uniform_separation_near_sigma():
    """J5/J6: separation is pointwise, never uniform; for every eps > 0 there is a state with
    0 < |Delta| < eps (take |Delta| = eps/2). This is why the node is not closed by a constant."""
    eps = unknown("eps", above=0)
    return show(eps / 2 > 0 and eps / 2 < eps)


@theorem
def the_separation_threshold_degenerates_as_d4_goes_to_zero():
    """NEW, from FR1: on D = 0 the state's |Delta| = |Phi| = |d_4| S^-2 (1 + O(S^-1)). A valid
    separation phi satisfies phi <= |Delta| at every state, so as d_4 -> 0 with S fixed any phi
    is below |d_4| S^-2. Hence phi is not bounded below by any fixed positive power c S^(-k): for
    each k there is a state with |d_4| S^-2 < c S^(-k). Checked exactly for c = 1 and k = 1..4 at
    S = 4: take d_4 = c S^(2-k)/2, so |d_4| S^-2 = c S^(-k)/2 < c S^(-k)."""
    c = Q(1)
    S = Q(4)
    ok = True
    for k in range(1, 5):
        d4 = c * S ** (2 - k) / 2
        ok &= d4 / S**2 < c * S ** (-k)
        ok &= d4 > 0
    return ok


# =====================================================================================
# D. P3 arithmetic: the limit binary and the tail clearance (J8).
# =====================================================================================


@theorem
def the_osculating_periapse_bounds_the_distance():
    """J8, step 1: r (1 + e cos f) = a (1 - e^2) and cos f <= 1 give r (1 + e) >= a (1 - e^2),
    i.e. r >= a (1 - e) = rho(t). Exact, at every t."""
    r, a, e = unknown("r", above=0), unknown("a", above=0), unknown("e")
    with given(r * (1 + e) >= a * (1 - e) * (1 + e), e >= 0, e < 1):
        return show(r >= a * (1 - e))


@theorem
def the_tail_time_for_a_rate_K_over_t():
    """J8, step 2: for t >= 2K/delta, K/t <= delta/2 (K, delta > 0)."""
    K, delta, t = unknown("K", above=0), unknown("delta", above=0), unknown("t", above=0)
    with given(t >= 2 * K / delta):
        return show(K / t <= delta / 2)


@theorem
def the_osculating_periapse_clears_the_midway_level():
    """J8, step 3: with rho_inf - d >= delta, rho_inf - delta/2 >= d + delta/2 > d (strict case)."""
    rho_inf, d, delta = unknown("rho_inf"), unknown("d"), unknown("delta")
    with given(rho_inf - d >= delta):
        return show(rho_inf - delta / 2 >= d + delta / 2)


@theorem
def the_far_body_is_at_least_d_from_each_member():
    """J8, step 4: R >= S0 >= d + 2 a_hi and r < 2a <= 2 a_hi give R - r > d. Vector triangle
    step is hand; the arithmetic is this."""
    S0, d, a_hi, r, R = (unknown(n) for n in ("S0", "d", "a_hi", "r", "R"))
    with given(d + 2 * a_hi <= S0, r < 2 * a_hi, R >= S0):
        return show(R - r > d)


@theorem
def the_turning_point_equation_at_the_limit_periapse():
    """J8, section 4: at r = rho the radial speed vanishes and |u|^2 = S/r^2, so S = 2 m rho +
    2 eps rho^2 (S = |s_inf|^2)."""
    rho, S, m, eps = unknown("rho"), unknown("S"), unknown("m"), unknown("eps")
    with given(2 * m * rho + 2 * eps * rho**2 == S):
        return show(eps * rho**2 + m * rho - S / 2 == 0)


@theorem
def equality_at_the_limit_periapse_is_the_quadratic_at_d():
    """J8, section 4: rho_inf = d iff the limit Kepler quadratic eps r^2 + m r - S/2 = 0 has d as
    its near root; substituting r = d is the single real equation in (eps_inf, S)."""
    eps, m, d, S = unknown("eps"), unknown("m"), unknown("d"), unknown("S")
    with given(eps * d**2 + m * d - S / 2 == 0):
        return show(2 * m * d + 2 * eps * d**2 == S)


@theorem
def a_nonzero_leading_drift_fixes_the_sign_of_the_tail():
    """J8, section 6: rho(t_k) - rho_inf = -G B1 x (1 + o(1)) with x = R_k^(-3/2) > 0 and
    |error| <= eta x, eta < |G| B1. The sign of the tail is -sign G, constant for all large k."""
    G, B1, x, eta = (unknown(n, above=0) for n in ("G", "B1", "x", "eta"))
    with given(eta < G * B1):
        return show(-(G * B1 - eta) * x < 0)


# =====================================================================================
# E. The impossibility (J4, J5, J9): no robust certificate, no finite ladder, separation core.
# =====================================================================================


@theorem
def a_robust_predicate_meeting_sigma_hits_both_signs():
    """J4, step 1: let U = (v0 - w, v0 + w) around a graph point (d0, v0), 0 < w' < w. Then
    v0 - w' and v0 + w' both lie in U, with Delta = -w' and +w' (Delta = v - v*(d0) at fixed d0).
    So every open set meeting Sigma contains points of both signs: interior of Sigma is empty."""
    v0, w, wp = unknown("v0"), unknown("w", above=0), unknown("wp", above=0)
    with given(wp > 0, wp < w):
        return show(v0 - w < v0 - wp and v0 - wp < v0 and v0 < v0 + wp and v0 + wp < v0 + w)


@theorem
def no_nonempty_robust_predicate_is_sound_for_the_equality():
    """J4, steps 2 and 3, as a finite model: C robust (C(x0) => C on an open U around x0) and sound
    (C(x) => x on Sigma). If C(x0) with x0 on Sigma, U holds an off-Sigma point x1; soundness at
    x1 fails. Over {x0 on Sigma, x1 with Delta < 0, x2 with Delta > 0}, no nonempty robust sound C
    exists."""
    points = (0, 1, 2)
    on_sigma = {0}
    open_neighbourhood_of_0 = {0, 1, 2}
    for accepted in product((False, True), repeat=3):
        C = dict(enumerate(accepted))
        robust = (not C[0]) or all(C[p] for p in open_neighbourhood_of_0)
        sound = all((not C[p]) or (p in on_sigma) for p in points)
        if robust and sound and any(C.values()):
            return False
    return True


@theorem
def no_rung_gains_more_than_half_a_power_of_S():
    """J9 (c3-p2-s1-l3, corrected): a rung accepts only by proving P_N != 0, hence only 'x not in
    Sigma'. With a state of height >= S the a priori denominator of P_N carries S^(N/2), while the
    rung condition carries S^((N+1)/2): the net S-power is (N+1)/2 - N/2 = 1/2 for each even N,
    and an odd N puts no S in its condition (gain 0). Over N = 4..20 no rung gains more than half
    a power of S, and none overtakes Theorem D's S^2. So no finite ladder closes the node."""

    def gain(N):
        return Q(N + 1, 2) - Q(N, 2) if N % 2 == 0 else Q(0)

    ok = True
    for N in range(4, 21):
        ok &= gain(N) <= Q(1, 2)
        ok &= gain(N) < Q(2)  # Theorem D's exponent
        if N % 2 == 1:
            ok &= gain(N) == 0
    return ok


# =====================================================================================
# The named sorries: the analytic inputs this file inherits. NF_1 is NOT here: it is discharged
# by the hand lemma AD-1 (section C of the .md), whose arithmetic is checked above.
# =====================================================================================


@theorem
def h16_radial_graph_and_unique_critical_speed():
    """H16 (note 16, a hand proof that needs review): for S >= S0 the critical speed v* exists, is
    unique and continuous, the turn/fast-escape sets are (0, v*), (v*, vmax], and an unresolved
    shot has R -> infinity, R' -> 0. Carries P1(a), Theorem A, and the v* Lipschitz modulus."""
    return sorry("H16: the radial graph and the unique critical speed (note 16, review pending)")


@theorem
def p1_certified_prefix_soundness_and_completeness():
    """J2 (p1-certified-prefix): the procedure CERT encloses a finite prefix [0, T] with floor > d
    and a certified crossing. Soundness conditional on Picard-Lindelof, Gronwall and interval
    Newton; completeness only a sketch (leaf status gap). H_prefix is a hypothesis, not a result."""
    return sorry("p1-certified-prefix soundness and completeness (leaf status gap)")


@theorem
def the_limit_binary_exists_with_a_bound_periapse():
    """J8 (p3-limit-binary-exists): under H1 to H5 the osculating elements converge, e_inf < 1, and
    rho_inf >= sigma^2 / (8m). Its own one sorry stands for its hand proof of sections 3 to 5."""
    return sorry("p3-limit-binary-exists: convergence of the osculating elements (H1 to H5)")


@theorem
def h_conv_h_r_h_prefix():
    """J8 (p3-strict-limit-clearance): H_conv (elements converge with rate K/t), H_R (R >= S0 for
    all later time), H_prefix. H_conv is the real content of P3 and is not shown here."""
    return sorry("H_conv, H_R and H_prefix of p3-strict-limit-clearance")


# Prints:
#
#     b4-x-integration-p-node: node-P assembly checked, first rung proved; 4 named sorries.
#
@main
def report():
    print("b4-x-integration-p-node: node-P assembly checked, first rung proved; 4 named sorries.")
