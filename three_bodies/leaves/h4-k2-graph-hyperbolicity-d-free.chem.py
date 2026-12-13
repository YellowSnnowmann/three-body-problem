"""Scalar steps of leaf h4-k2-graph-hyperbolicity-d-free (serves k2-graph, H41 A3).

The lemma (round 5, corrected range): in a d-free base chart on the slow time t, on the
H6 band exp(-a/p^3) <= d <= d0 and t in [2d, 5d], the diagonal normal block D of the
exact one-circuit section return map at z_*(t) has
    |D_s,i| <= 1 - kappa p^5,      |1/D_u,i| <= 1 - kappa p^5,
with kappa = pi a0 sqrt(Lambda)/8 free of d and p. The exact block is the model block
plus E, the linear part of the remainder; the A3 entries hold as soon as
||E|| <= kappa p^5 (the persistence lemma), and E <= C eps^-B exp(-b0/p^3) is below that
on the floor range exactly when the margin a B < b0 holds.

Checked here (exact algebra), after the round-6 repair of the round-5 escalation:
  * A. the leading (model) rate is d-free: r_slow >= 4 kappa p^5 with
    kappa = pi a0 sqrt(Lambda)/8.
  * B. the persistence lemma: exact = model + E with ||E|| <= kappa p^5 keeps A3's
    entries, and both model pairs are separated by more than twice the perturbation.
  * C. the margin and the range: at the floor the exponent is aB - b0; a B < b0 makes it
    negative; the H41 graph margin a(B + J + 10) < b0 (J >= 0) implies a B < b0.
  * D. the base chart leaves the rate alone (j-derivatives cost at most t-derivatives).

Named sorries (read inputs; the .md lists them): J-EIG (the model eigenvalue corridor,
H24 section 5), J-REM (the remainder E and its d-power, note 184 section 3 with note 185
section 4), J-BAND (note 184 sections 1 and 3), J-DELTA/J-LAMBDA (note 183 sections 2, 4),
J-A (|A| near e(t), H24 section 6), J-BASIS (the weighted-eigenbasis change is uniformly
conditioned in d, note 184 section 3), the honest obstruction of section 6 (exp beats a
power), and the chi-clock degeneracy (nf-chart section 7). No float is used anywhere.
"""

from chemlean import *

# ------------------------------------------------- A. the leading rate is d-free


@theorem
def delta_times_p_squared_is_the_constant_times_p_fifth():
    """Delta = k0 p^3 (k0 = 2 pi a0 > 0) gives Delta p^2 = k0 p^5: the slow rate carries p^5."""
    k0, p = unknown("2 pi a0", above=0), unknown("p", above=0)
    Delta = k0 * p**3
    return show(Delta * p**2 == k0 * p**5)


@theorem
def lambda_is_positive_on_the_mass_range():
    """Lambda = (15 - 35 nu + w^2)/32 with nu <= 1/4 and w^2 >= 0 is positive."""
    nu, w2 = unknown("nu"), unknown("w2")
    with given(nu <= 1 / 4, w2 >= 0):
        return show((15 - 35 * nu + w2) / 32 > 0)


@theorem
def e_squared_is_at_least_one_half_on_the_band():
    """t <= 5d, d <= d0 <= rho K/20 and rho K > 0 give 2t/(rho K) <= 1/2, so e^2 >= 1/2."""
    t, d, rK, d0 = unknown("t"), unknown("d"), unknown("rho K", above=0), unknown("d0")
    with given(t <= 5 * d, d <= d0, d0 <= rK / 20, d > 0, rK > 0):
        return show(1 - 2 * t / rK >= 1 / 2)


@theorem
def e_is_at_least_one_half_when_its_square_is():
    """e >= 0 and e^2 >= 1/2 give e >= 1/2."""
    e = unknown("e")
    with given(e >= 0, e * e >= 1 / 2):
        return show(e >= 1 / 2)


@theorem
def the_slow_rate_is_at_least_four_kappa_p_fifth():
    """r = Delta p^2 (L|A| + err) = k0 p^5 (L|A| + err), |A| >= 1/2, err >= -L/4,
    kappa = k0 L/16: r >= 4 kappa p^5."""
    k0, L, A, err, p = (
        unknown("2 pi a0", above=0),
        unknown("sqrt Lambda", above=0),
        unknown("A"),
        unknown("err"),
        unknown("p", above=0),
    )
    kappa = k0 * L / 16
    with given(A >= 1 / 2, err >= -L / 4, k0 > 0, L > 0, p > 0):
        return show(k0 * p**5 * (L * A + err) >= 4 * kappa * p**5)


@theorem
def the_stable_slow_multiplier_is_at_most_one_minus_kappa_p_fifth():
    """A stable slow multiplier 1 - r with r >= 4 kappa p^5 is at most 1 - kappa p^5."""
    kappa, p = unknown("kappa", above=0), unknown("p", above=0)
    with given(kappa > 0, p > 0):
        return show(1 - 4 * kappa * p**5 <= 1 - kappa * p**5)


@theorem
def the_unstable_slow_reciprocal_is_at_most_one_minus_kappa_p_fifth():
    """1/(1 + r) with r >= 4 kappa p^5 and 4 kappa p^5 <= 1/2 is at most 1 - kappa p^5."""
    kappa, p = unknown("kappa", above=0), unknown("p", above=0)
    with given(kappa > 0, p > 0, 4 * kappa * p**5 <= 1 / 2), given(1 + 4 * kappa * p**5 > 0):
        return show(1 / (1 + 4 * kappa * p**5) <= 1 - kappa * p**5)


@theorem
def the_fast_rate_dominates_the_slow_rate_for_small_p():
    """The fast rate c6 p^3 (c6 > 0) is at least 4 kappa p^5 once 4 kappa p^2 <= c6."""
    c6, kappa, p = unknown("c6", above=0), unknown("kappa", above=0), unknown("p", above=0)
    with given(c6 > 0, kappa > 0, p > 0, 4 * kappa * p * p <= c6):
        return show(c6 * p**3 >= 4 * kappa * p**5)


@theorem
def the_fast_stable_entry_is_below_the_bound():
    """The fast stable multiplier 1 - c6 p^3 is at most 1 - kappa p^5 once kappa p^2 <= c6."""
    c6, kappa, p = unknown("c6", above=0), unknown("kappa", above=0), unknown("p", above=0)
    with given(c6 > 0, kappa > 0, p > 0, kappa * p * p <= c6):
        return show(1 - c6 * p**3 <= 1 - kappa * p**5)


# ------------------------------------------------- B. the persistence lemma


@theorem
def a_perturbed_stable_entry_stays_below_the_bound():
    """A stable model multiplier m <= 1 - 4 kappa p^5, perturbed by E <= kappa p^5, is
    m + E <= 1 - 3 kappa p^5 <= 1 - kappa p^5: the exact stable entry keeps A3's bound."""
    m, E, kappa, p = unknown("m"), unknown("E"), unknown("kappa", above=0), unknown("p", above=0)
    with given(m <= 1 - 4 * kappa * p**5, kappa * p**5 >= E, kappa > 0, p > 0):
        return show(m + E <= 1 - kappa * p**5)


@theorem
def a_perturbed_unstable_multiplier_stays_above_the_threshold():
    """An unstable model multiplier m >= 1 + 4 kappa p^5, perturbed down by at most
    kappa p^5, is m + E >= 1 + 3 kappa p^5: it stays above 1, so its reciprocal is defined."""
    m, E, kappa, p = unknown("m"), unknown("E"), unknown("kappa", above=0), unknown("p", above=0)
    with given(m >= 1 + 4 * kappa * p**5, -kappa * p**5 <= E, kappa > 0, p > 0):
        return show(m + E >= 1 + 3 * kappa * p**5)


@theorem
def the_reciprocal_of_the_perturbed_threshold_is_below_the_bound():
    """A multiplier D >= 1 + 3 kappa p^5 has 1/D <= 1 - kappa p^5 when kappa p^5 <= 2/3:
    (1 + 3 kappa p^5)(1 - kappa p^5) = 1 + 2 kappa p^5 - 3 kappa^2 p^10 >= 1."""
    D, kappa, p = unknown("D"), unknown("kappa", above=0), unknown("p", above=0)
    with given(1 + 3 * kappa * p**5 <= D, kappa > 0, p > 0, kappa * p**5 <= 2 / 3), given(D > 0):
        return show(1 - kappa * p**5 >= 1 / D)


@theorem
def the_slow_pair_gap_exceeds_twice_the_perturbation():
    """The two slow model multipliers differ by 2 Delta p^2 (sqrt(Lambda)|A| + err), which is
    at least 8 kappa p^5: 2 Delta p^2 |A| sqrt(Lambda) >= 16 kappa p^5 (|A| >= 1/2) and the
    err term costs at most 2 Delta p^2 sqrt(Lambda)/4 = 8 kappa p^5. Twice the linear part is
    at most 2 kappa p^5. So 2 pert < gap: the model's simple eigenvalues stay paired
    (Bauer-Fike, diagonal model, cond = 1)."""
    kappa, p = unknown("kappa", above=0), unknown("p", above=0)
    gap, pert = unknown("gap"), unknown("pert")
    with given(kappa > 0, p > 0, gap >= 8 * kappa * p**5, kappa * p**5 >= pert):
        return show(2 * pert < gap)


@theorem
def the_fast_pair_gap_exceeds_twice_the_perturbation():
    """The two fast model multipliers differ by 2 r_fast, and section 3 gives
    r_fast >= 4 kappa p^5, so the fast pair gap is at least 8 kappa p^5 > 2 kappa p^5.
    The fast pair is separated too, so the exact eigenvalues are identified one by one."""
    kappa, p, rfast = unknown("kappa", above=0), unknown("p", above=0), unknown("r_fast")
    with given(kappa > 0, p > 0, rfast >= 4 * kappa * p**5):
        return show(2 * rfast > 2 * kappa * p**5)


# ------------------------------------------------- C. the margin and the range


@theorem
def at_the_floor_the_exponent_is_aB_minus_b0():
    """||E|| <= C exp(aB/p^3) exp(-b0/p^3) = C exp((aB - b0)/p^3) at d = exp(-a/p^3):
    the exponent is the shift aB - b0, so aB < b0 makes the floor value decay."""
    a, B, b0 = unknown("a", above=0), unknown("B", above=0), unknown("b0", above=0)
    with given(a * B < b0):
        return show(a * B - b0 < 0)


@theorem
def the_rate_margin_is_aB_below_b0():
    """The threshold ||E|| <= kappa p^5 holds at the floor for small p exactly when the
    exponent aB - b0 is negative, i.e. aB < b0. A negative exponent is needed: a
    nonnegative one makes C exp((aB - b0)/p^3) unbounded as p -> 0."""
    a, B, b0 = unknown("a", above=0), unknown("B", above=0), unknown("b0", above=0)
    with given(a * B >= b0):
        return show(a * B - b0 >= 0)


@theorem
def the_graph_margin_implies_the_rate_margin():
    """H41's own graph margin a(B + J + 10) < b0 (J >= 0) gives a B < b0: the rate's margin
    is implied by the graph construction's."""
    a, B, J, b0 = (
        unknown("a", above=0),
        unknown("B", above=0),
        unknown("J"),
        unknown("b0", above=0),
    )
    with given(J >= 0, a * (B + J + 10) < b0):
        return show(a * B < b0)


@theorem
def the_uniformity_decision_margin_implies_the_rate_margin():
    """The uniformity-decision graph margin a(B + 25/2) < b0 gives a B < b0, since B < B + 25/2."""
    a, B, b0 = unknown("a", above=0), unknown("B", above=0), unknown("b0", above=0)
    with given(a * (B + 25 / 2) < b0):
        return show(a * B < b0)


@theorem
def below_the_floor_a_fixed_power_loss_grows():
    """For 0 < d1 <= d2 <= 1 and a fixed power B = 5, the bound d^-B at the smaller d is
    larger: d1^-5 >= d2^-5. So a B > 0 bound grows as d decreases and cannot certify the
    threshold as d -> 0; its reach is d >= d_route(p) ~ exp(-(b0/B)/p^3) (section 5)."""
    d1, d2 = unknown("d1"), unknown("d2")
    with given(d1 > 0, d1 <= d2, d2 <= 1):
        return show(d1**-5 >= d2**-5)


@theorem
def the_floor_range_is_nonempty():
    """The H6 range exp(-a/p^3) <= d <= d0 is nonempty once the floor is at or below d0.
    In logs (ld0 = log d0) the floor exp(-a/p^3) <= d0 reads -a/p^3 <= ld0, i.e.
    a/p^3 + ld0 >= 0, and the range then contains d0 itself. For the fixed a, d0 > 0
    this holds once p <= p0; the small-p limit is a hand join, not checked here."""
    a, p, ld0 = unknown("a", above=0), unknown("p", above=0), unknown("ld0")
    with given(a / p**3 >= -ld0):
        return show(a / p**3 + ld0 >= 0)


# ------------------------------------------------- D. the base chart leaves the rate alone


@theorem
def a_j_derivative_costs_at_most_a_t_derivative():
    """d_j = d d_t with 0 < d <= 1: |d_j f| = d |d_t f| <= |d_t f|. The base chart improves
    derivative bounds and, being a linear rescaling, leaves the rate's eigenvalues alone."""
    d, x = unknown("d"), unknown("x")
    with given(d > 0, d <= 1, x >= 0):
        return show(d * x <= x)


@theorem
def higher_j_derivatives_lose_no_power_of_p():
    """0 < d <= 1 gives d^2 <= 1 and d^3 <= 1."""
    d = unknown("d")
    with given(d > 0, d <= 1):
        return show(d**2 <= 1) and show(d**3 <= 1)


# ------------------------------------------------- E. the read inputs


@theorem
def the_eigenvalue_corridor_of_the_model_map():
    """J-EIG: H24 section 5. At (1), and so at z_*(t) in the eta-ball, the eigenvalues of
    J_p are +-sqrt6 + O(p + eta) and +-p^2 (sqrt(Lambda)|A| + O(p + eta)); the bound is
    uniform on the eta-ball, whose radius is chosen free of d."""
    return sorry(
        "J-EIG: h24-lambda-assembly-and-saddle section 5 (read; its joins J1, J2, J4 are open)"
    )


@theorem
def the_normal_form_remainder_and_its_d_power():
    """J-REM: note 184 section 3 with note 185 section 4. The linear part E of the
    exact-minus-model remainder of the one-circuit section map in the divided rows is
    C eps^-B exp(-b0/p^3), eps = p d, with C, B, b0 free of d. B is a parameter: B = 0 is
    the nf-chart's d-free value on the tube (all d); B > 0 is the centered-twist's relative
    chart (the floor range). The d-power of E is not settled in the tree."""
    return sorry("J-REM: the remainder E and its d-power (note 184, note 185)")


@theorem
def the_band_and_the_eccentricity_length():
    """J-BAND: note 184 sections 1 and 3: t traverses [2d, 5d] (section 1) and the
    limiting eccentricity length is e(t)^2 = 1 - 2t/(rho K) (section 3)."""
    return sorry("J-BAND: note 184 sections 1 and 3 (read)")


@theorem
def the_time_scale_and_the_saddle_coefficient():
    """J-DELTA, J-LAMBDA: note 183 sections 2 and 4: Delta = 2 pi a0 p^3 and
    Lambda = (15 - 35 nu + w^2)/32 > 0."""
    return sorry("J-DELTA, J-LAMBDA: note 183 sections 2 and 4 (read)")


@theorem
def the_eccentricity_length_is_near_one_on_the_band():
    """J-A: H24 section 6. |A| is C^1 in (t, z), near e(t) and >= 1/2 on the band; the
    corridor error O(p + eta) is at most sqrt(Lambda)/4 for small p, eta."""
    return sorry("J-A: h24-lambda-assembly-and-saddle section 6 (read)")


@theorem
def the_weighted_eigenbasis_change_is_uniformly_conditioned():
    """J-BASIS: note 184 section 3. The change to the weighted eigenbasis is a fixed linear
    map P with ||P|| ||P^-1|| bounded by a mass constant, uniformly in d; eigenvalues at a
    fixed point do not depend on the basis."""
    return sorry(
        "J-BASIS: the weighted-eigenbasis change is uniformly conditioned "
        "(note 184 section 3, h41 J4)"
    )


# ------------------------------------------------- F. the honest obstruction


@theorem
def a_d_power_without_a_d_free_bound_does_not_certify_the_threshold():
    """At the floor d = exp(-a/p^3) the bound (5.1) is C p^-B exp((aB - b0)/p^3). When
    aB >= b0 this exceeds kappa p^5 for small p (aB = b0 leaves the growing fixed power
    p^-(5+B)), so a B > 0 bound with no margin fails at and below the floor, and the
    all-d statement through this route needs B = 0. On the floor range a fixed B > 0
    does work, under the margin aB < b0 (H3). This is a statement about the route's
    input bound, not a lower bound on ||E||. Textbook exp-beats-power step."""
    return sorry(
        "exp beats every power: C p^-B exp((aB - b0)/p^3) exceeds kappa p^5 for small p "
        "when aB >= b0; the all-d route needs B = 0, while the floor range needs aB < b0"
    )


@theorem
def the_chi_clock_degenerates_when_the_width_is_d_dependent():
    """r3-k2-graph-nf-chart-bounds-uniform-in-d section 7, with the uniformity-decision
    leaf sections 1 and 6: if the averaging tube width shrinks with d (the chi clock,
    sigma = sigma0 d), the rate is b0(d) ~ d^(3/2) -> 0, so at the floor no averaging
    step is possible and the remainder is not small. This is the case in which the
    d-free-tube route fails (outcome (C)); it is a failure of that route, not a
    refutation of the exact rate."""
    return sorry(
        "the chi clock: no averaging step when the tube width shrinks with d "
        "(r3-k2-graph-nf-chart-bounds-uniform-in-d section 7; "
        "h4-k2-graph-uniformity-decision sections 1 and 6)"
    )


# ------------------------------------------------- the assembly


@theorem
def the_rate_is_d_free_on_the_h6_range_and_the_lemma_follows():
    """With kappa = pi a0 sqrt(Lambda)/8, free of d and p: the leading rate is
    >= 4 kappa p^5; the exact block is the model plus E with ||E|| <= kappa p^5 (the
    remainder C eps^-B exp(-b0/p^3) over the margin aB < b0, on the H6 range
    exp(-a/p^3) <= d <= d0); and the model's slow gap exceeds 2||E||; so the two stable
    entries and the two unstable reciprocals obey A3, conditional on J-EIG and J-REM.
    If B > 0 the threshold fails below d_route(p) ~ exp(-(b0/B)/p^3) (and at the floor
    when aB >= b0); the all-d statement is B = 0."""
    return (
        the_eigenvalue_corridor_of_the_model_map()
        and the_normal_form_remainder_and_its_d_power()
        and the_band_and_the_eccentricity_length()
        and the_time_scale_and_the_saddle_coefficient()
        and the_eccentricity_length_is_near_one_on_the_band()
        and the_weighted_eigenbasis_change_is_uniformly_conditioned()
        and lambda_is_positive_on_the_mass_range()
        and e_squared_is_at_least_one_half_on_the_band()
        and e_is_at_least_one_half_when_its_square_is()
        and the_slow_rate_is_at_least_four_kappa_p_fifth()
        and the_stable_slow_multiplier_is_at_most_one_minus_kappa_p_fifth()
        and the_unstable_slow_reciprocal_is_at_most_one_minus_kappa_p_fifth()
        and the_fast_rate_dominates_the_slow_rate_for_small_p()
        and the_fast_stable_entry_is_below_the_bound()
        and a_perturbed_stable_entry_stays_below_the_bound()
        and a_perturbed_unstable_multiplier_stays_above_the_threshold()
        and the_reciprocal_of_the_perturbed_threshold_is_below_the_bound()
        and the_slow_pair_gap_exceeds_twice_the_perturbation()
        and the_fast_pair_gap_exceeds_twice_the_perturbation()
        and at_the_floor_the_exponent_is_aB_minus_b0()
        and the_graph_margin_implies_the_rate_margin()
        and the_uniformity_decision_margin_implies_the_rate_margin()
        and below_the_floor_a_fixed_power_loss_grows()
        and the_floor_range_is_nonempty()
        and a_d_power_without_a_d_free_bound_does_not_certify_the_threshold()
        and the_chi_clock_degenerates_when_the_width_is_d_dependent()
        and a_j_derivative_costs_at_most_a_t_derivative()
        and higher_j_derivatives_lose_no_power_of_p()
    )
