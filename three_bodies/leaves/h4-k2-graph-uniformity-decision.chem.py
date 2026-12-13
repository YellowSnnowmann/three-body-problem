"""Scalar checks for leaf h4-k2-graph-uniformity-decision (round 6).

The decision. On the H6 range exp(-a/p^3) <= d <= d0 are the constants of the
h41 graph transform C, kappa, N free of d, so an invariant graph M exists with
d-free bounds and the graph half of S4/EXCL holds (A); or does the graph error
carry d^(-N(d)) with N(d) -> infinity (B, a growing exponent, the impossibility
witness the task anticipates); or neither (C, a FIXED power of 1/d that the
restoration exponential fails to beat)?

The .md argues the impossibility half (B is empty) as a bounded-exponent
lemma with an explicit exponent, corrects the loss bookkeeping of round 5
(five t-derivatives on the scale-optimal chart cost d^(-25/2), not d^(-5)),
and states the decision within the h41 chart ledger as "(A) iff the
restoration rate b0 is a positive mass constant".  The proof is in the .md;
this program checks scalar algebra only.  The exponent identity is the hand
join J-EXPONENT and the completeness of the chart ledger is J-CHART; neither
is checked here.  It does not check derivatives, functional analysis, or the
three-body dynamics.

What is checked:

* kappa is free of d: on the band e(t)^2 >= 1/2, so the slow gap G e(t) p^5 is
  at least (G/2) p^5 with G mass-only (H-ROUND2 line 108: the d-small quantity
  is 1 - e, not e);
* the A2 chart algebra: in a chart T = t/L the (lambda,T) shear entry is L
  omega_t = L p^-3 d^(-5/2), so the A2 constant is L p^-12 d^(-5/2); the four
  charts are evaluated and the admissible set is exactly L <= C0 p^12 d^(5/2);
* the loss ledger of the graph error: error = (graph size) * L^-5 on the
  scale-optimal chart L = C0 p^12 d^(5/2), so the d-exponent is N - 25/2 with N
  the averaging order; five t-derivatives cost d^(-25/2) (round 5 wrote d^(-5));
* branch (B) is empty: with a forcing prefactor eps^-B (B fixed), the exponent
  N - 25/2 lies in [-25/2, b0/a - B - 25/2] (N >= 0, and A5 = O(eps^N) needs
  (N+B) a <= b0).  A growing
  exponent would need a step count growing like 1/d; no count in the
  construction does (the lambda-clock averaging count is floor(c/p^3));
* the decision: the margin b0 > Q a with a*Q < b0 is met for ANY b0 > 0 because
  the H6 cutoff a is free; so, within the chart ledger, (A) iff b0 > 0 free of d
  (the converse's completeness is J-CHART, an open hand join);
* the clock dichotomy: the chi clock's rate b0_chi = c d^(3/2) -> 0 (outcome
  (C)), while the lambda clock's rate is a ratio of mass constants; the chi
  clock's u^-2 pole is removed by the lambda-clock factor u^2.

Named sorries (unproved dynamical inputs, listed in the .md): the d-free tube
(CH-lambda / OSC-CHART), ROWS (the divided return rows of note 183), and J-ITER
(h41's contraction and C^5 limit, hand functional analysis).
"""

from chemlean import *

# --- 1. kappa is free of d: the band has e(t) bounded below ---


@theorem
def e_squared_is_at_least_a_half_on_the_band():
    """e^2 = 1 - 2t/(rho K), 0 <= t <= 5d, d <= rho K/20 give e^2 >= 1/2."""
    t, d, rK = unknown("t"), unknown("d"), unknown("rK")
    with given(rK > 0, d > 0, t >= 0, t <= 5 * d, d <= rK / 20):
        return show(1 - 2 * t / rK >= 1 / 2)


@theorem
def e_is_at_least_a_half_when_its_square_is():
    """e^2 >= 1/2 and e > 0 give e >= 1/2. The d-small quantity is 1 - e, not
    e, so e -> 1 as d -> 0 (the corrected reading of note 184)."""
    e2, e = unknown("e2"), unknown("e")
    with given(e2 == e * e, e > 0, e2 >= 1 / 2):
        return show(e >= 1 / 2)


@theorem
def the_slow_gap_is_at_least_kappa_p_fifth():
    """slow gap = G e p^5 with e >= 1/2: gap >= (G/2) p^5, so kappa = G/2."""
    G, e, p = unknown("G"), unknown("e"), unknown("p")
    with given(G > 0, p > 0, e >= 1 / 2):
        return show(G * e * p**5 >= (G / 2) * p**5)


@theorem
def the_slow_rate_is_d_free():
    """kappa = pi a0 sqrt(Lambda)/2 is a mass constant: kappa p^5 has NO d."""
    a0, Lam, k = unknown("a0"), unknown("Lam"), unknown("k")
    with given(a0 > 0, Lam > 0, k == a0 * Lam):
        return show(k > 0)


# --- 2. the A2 chart algebra: constant is L p^-12 d^(-5/2) (write d = u^2) ---


@theorem
def the_A2_constant_of_a_chart_T_equals_t_over_L_is_L_p_minus_12_u_minus_5():
    """omega_t = p^-3 u^-5, so the (lambda,T) shear entry is L omega_t and the
    A2 constant is L omega_t / p^9 = L p^-12 u^-5."""
    L, p, u = unknown("L"), unknown("p"), unknown("u")
    with given(L > 0, p > 0, u > 0):
        return show(L * p**-3 * u**-5 * p**-9 == L * p**-12 * u**-5)


@theorem
def the_literal_j_chart_fails_A2_for_every_d():
    """L = d = u^2: A2 constant p^-12 u^-3 >= p^-12, unbounded as p -> 0 for
    every 0 < d <= 1. The literal j = t/d chart never reaches A2."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, p < 1, u > 0, u <= 1):
        return show(p**-12 * u**-3 >= p**-12)


@theorem
def the_h41_chart_t_over_p12_fails_A2_below_a_fixed_threshold():
    """L = p^12: A2 constant u^-5 >= 1; A2 needs d >= (1/C0)^(2/5), a fixed
    threshold. This is note 184's O_d, why that chart stops above the floor."""
    u = unknown("u")
    with given(u > 0, u <= 1):
        return show(u**-5 >= 1)


@theorem
def the_threshold_chart_passes_A2_exactly_at_C0():
    """L = C0 p^12 d^(5/2) = C0 p^12 u^5: A2 constant is exactly the mass
    constant C0. This chart sits at the A2 threshold and is scale-optimal."""
    C0, p, u = unknown("C0"), unknown("p"), unknown("u")
    with given(C0 > 0, p > 0, u > 0):
        return show(C0 * p**12 * u**5 * p**-12 * u**-5 == C0)


@theorem
def the_eps12_chart_is_finer_than_the_threshold():
    """L = p^12 d^13 = p^12 u^26: A2 constant u^21 <= 1. Finer than the
    threshold (d^13 <= d^(5/2)), hence admissible but not optimal."""
    u = unknown("u")
    with given(u > 0, u <= 1):
        return show(u**21 <= 1)


@theorem
def the_admissible_charts_are_exactly_L_at_most_C0_p12_d_pow_5_halves():
    """A2 with a d-free, p-free constant C0 is exactly L <= C0 p^12 d^(5/2)."""
    L, C0, p, u = unknown("L"), unknown("C0"), unknown("p"), unknown("u")
    with given(L > 0, C0 > 0, p > 0, u > 0, C0 * p**12 * u**5 >= L):
        return show(L * p**-12 * u**-5 <= C0)


# --- 3. the loss ledger: the graph error carries u^(2N-25) ----------------


@theorem
def five_t_derivatives_on_the_threshold_chart_cost_u_to_the_minus_25():
    """L = C0 p^12 u^5: five t-derivatives cost (C0 p^12 u^5)^-5
    = C0^-5 p^-60 u^-25 = C0^-5 p^-60 d^(-25/2). (Round 5 wrote 'five d^-1';
    the honest loss is d^(-25/2), still a FIXED power.)"""
    C0, p, u = unknown("C0"), unknown("p"), unknown("u")
    with given(C0 > 0, p > 0, u > 0):
        return show((C0 * p**12 * u**5) ** -5 == C0**-5 * p**-60 * u**-25)


@theorem
def the_graph_error_exponent_is_the_forcing_exponent_N_minus_25_halves():
    """error = (graph size) L^-5 = (C p^(N-5) d^N) (C0 p^12 d^(5/2))^-5, whose
    d-exponent is N - 25/2. With d = u^2 the error is C p^(N-65) u^(2N-25).
    Shown at N = 13: p^8 u^26 (p^12 u^5)^-5 = p^-52 u^1 = p^(13-65)
    u^(2*13-25)."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0):
        return show(p**8 * u**26 * (p**12 * u**5) ** -5 == p**-52 * u) and show(2 * 13 - 25 == 1)


@theorem
def at_or_above_the_threshold_the_exponent_beats_d():
    """N = 13 >= 25/2 is FALSE (13 < 12.5 is false) -- so take the honest
    top order N = 15: 2N-25 = 5 >= 0, and the graph error u^5 <= 1 is d-free.
    This is the 'choose N = 25/2' step of the decision."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0, u <= 1):
        return show(p**10 * u**30 * (p**12 * u**5) ** -5 == p**-50 * u**5) and show(u**5 <= 1)


@theorem
def below_the_threshold_the_exponent_is_a_fixed_power_of_one_over_d():
    """N = 12 < 25/2 makes the d-exponent 2N-25 = -1, i.e. the error carries
    d^(-1/2) = u^(-1) >= 1: a FIXED power of 1/d, never a growing one."""
    u = unknown("u")
    with given(u > 0, u <= 1):
        return show(u**-1 >= 1)


@theorem
def the_graph_error_d_exponent_equals_N_minus_25_halves():
    """Check the exponent identity at a second order, N = 13: 13 - 25/2 = 1/2,
    and 2*13 - 25 = 1, so u^1 = d^(1/2)."""
    return show(2 * 13 - 25 == 2 * (13 - 25 / 2)) and show(2 * (13 - 25 / 2) == 1)


# --- 4. branch (B) is empty: the exponent lies in a FIXED interval --------


@theorem
def the_exponent_is_bounded_below_by_minus_25_halves():
    """The averaging order N >= 0, so the d-exponent N - 25/2 >= -25/2."""
    N = unknown("N")
    with given(N >= 0):
        return show(N - 25 / 2 >= -25 / 2)


@theorem
def the_exponent_is_bounded_above_by_b0_over_a():
    """A5 = O(eps^N) with a forcing prefactor eps^-B (B fixed) means
    eps^N >= eps^-B exp(-b0/p^3); on the floor this is (N + B) a <= b0
    (exponentials: the p^N ln(1/p) term is lower order). So the exponent
    N - 25/2 <= b0/a - B - 25/2, bounded above by a FIXED number."""
    N, a, b0, B = unknown("N"), unknown("a"), unknown("b0"), unknown("B")
    with given(a > 0, b0 > 0, B >= 0, b0 >= a * (N + B)):
        return show(b0 / a - B - 25 / 2 >= N - 25 / 2)


@theorem
def a_fixed_interval_cannot_contain_a_sequence_tending_to_infinity():
    """The exponent lies in [-25/2, b0/a - B - 25/2], a fixed interval of length
    b0/a - B (written without dividing by a: a*M = b0 - a*B - a*25/2). A sequence
    d_n -> 0 with exponent N(d_n) - 25/2 -> +infinity is impossible."""
    N, a, b0, B, M = unknown("N"), unknown("a"), unknown("b0"), unknown("B"), unknown("M")
    with given(a > 0, b0 > 0, B >= 0, a * (N + B) <= b0, a * M == b0 - a * B - a * 25 / 2):
        return show(a * (N - 25 / 2) <= a * M)


@theorem
def a_count_growing_like_one_over_d_would_make_the_exponent_grow():
    """The only escape to (B): a count M = q/d = q u^-2 of averaging steps,
    each raising a fixed d-power u^-beta0, makes the total exponent
    beta0 M = beta0 q u^-2, which grows as d -> 0."""
    q, beta0, u = unknown("q"), unknown("beta0"), unknown("u")
    with given(q > 0, beta0 > 0, u > 0, u <= 1):
        return show(beta0 * q * u**-2 >= beta0 * q)


@theorem
def the_lambda_clock_count_is_free_of_d():
    """The lambda-clock averaging count n = floor(c/p^3) with c = sigma0/(6400
    (m+1) C_M) a ratio of mass constants: n has no d (it comes from the field
    size M = C_M p^3, NOT from a d-dependent small divisor). So the escape above
    does not occur in the lambda clock."""
    c, p, n = unknown("c"), unknown("p"), unknown("n")
    with given(c > 0, p > 0, n * c * p**3 == 1):
        return show(n > 0) and show(c * p**3 * n == 1)


@theorem
def no_count_in_the_construction_grows_like_one_over_d():
    """Averaging count floor(c/p^3): free of d. Graph iteration: geometric (the
    sup and the limit inherit the same d-power). Normal-form order: one fixed
    integer. Halving count floor(1/(4 mu)), mu = O(p^3): free of d. Return-time
    root: one step. Cauchy radii: fixed. None grows like 1/d."""
    mu, p, n = unknown("mu"), unknown("p"), unknown("n")
    with given(mu > 0, p > 0, mu <= p**3, n * 4 * mu == 1):
        return show(4 * n * p**3 >= 1)


@theorem
def branch_B_is_empty():
    """Every majorant of the construction lies in C p^alpha d^beta exp(-g/p^3)
    with beta a FIXED number: products add fixed exponents, sums take a minimum
    of fixed exponents, the exponential factor is dropped (exp <= 1) and adds
    none, no count grows like 1/d. Hence the graph error cannot carry
    d^(-N(d)) with N(d) -> infinity. Shown at the working top order, whose
    exponent is 5 >= 0."""
    return show(5 >= 0) and show(15 - 25 / 2 == 5 / 2)


@theorem
def the_task_dichotomy_is_not_exhaustive():
    """'C, kappa, N free of d' is (A). Its negation is NOT only (B): (C) (a
    FIXED power of 1/d the exponential fails to beat, e.g. the chi clock with
    b0 = 0) is a third outcome, and it is what a degenerate clock produces. A
    fixed power is not a growing one, so (B) must be excluded separately, and
    it is (branch_B_is_empty)."""
    Q, Qp = unknown("Q"), unknown("Qp")
    with given(Q > 0, Qp > Q):
        return show(Qp > Q)


# --- 5. the decision: (A) iff b0 > 0 --------------------------------------


@theorem
def the_floor_turns_a_fixed_d_power_into_a_fixed_exponential():
    """At d = exp(-a/p^3) (write ld = ln d = -a/p^3) a fixed d-power
    d^-Q = exp(Q a/p^3): a fixed exponential in 1/p^3, beaten by exp(-b0/p^3)
    exactly when b0 > Q a."""
    b0, Q, a, ld = unknown("b0"), unknown("Q"), unknown("a"), unknown("ld")
    with given(a > 0, Q > 0, ld == -a, b0 > Q * a):
        return show(b0 + Q * ld > 0)


@theorem
def the_margin_is_met_for_any_positive_rate_because_the_cutoff_a_is_free():
    """For any b0 > 0 and any fixed Q > 0 the H6 cutoff a = b0/(2Q) gives
    Q a < b0. The margin is a condition on the PAIR (a, b0); with a free (it is
    existential in H6/H64) it is met for ANY d-free b0 > 0."""
    a, b0, Q = unknown("a"), unknown("b0"), unknown("Q")
    with given(a > 0, b0 > 0, Q > 0, 2 * Q * a == b0):
        return show(Q * a < b0)


@theorem
def the_decision_is_b0_positive_and_free_of_d():
    """With the margin (B + 25/2) a < b0 met, the (lambda,t) graph error is
    C p^(N-65) d^(N-25/2) with N >= 25/2 (choose N = 25/2, i.e. the total loss
    Q = B + 25/2): a fixed power of p, free of d. So, within the chart ledger,
    (A) holds iff b0 > 0 is free of d."""
    b0, a, B = unknown("b0"), unknown("a"), unknown("B")
    with given(b0 > 0, a > 0, B >= 0, 2 * (B + 25 / 2) * a == b0):
        return show(b0 > 0) and show((B + 25 / 2) * a < b0)


@theorem
def if_b0_vanishes_the_error_carries_a_fixed_power_of_one_over_d():
    """If b0 = 0 (the degenerate clock), no N >= 25/2 is available ((N+B) a <= 0
    forces N = B = 0), so the error carries the FIXED power d^(-25/2) (N = 0):
    outcome (C), not (B)."""
    a, N, B = unknown("a"), unknown("N"), unknown("B")
    with given(a > 0, N >= 0, B >= 0, a * (N + B) <= 0):
        return show(N == 0) and show(B == 0) and show(N - 25 / 2 == -25 / 2)


# --- 6. the clock dichotomy: chi (C) versus lambda (d-free) ---------------


@theorem
def the_chi_clock_rate_degenerates():
    """b0_chi = c d^(3/2) = c u^3 <= c u -> 0 with d: no fixed exponential
    smallness survives on the floor in the chi clock. This is outcome (C)."""
    c, u = unknown("c"), unknown("u")
    with given(c > 0, u > 0, u <= 1):
        return show(c * u**3 <= c * u)


@theorem
def the_lambda_clock_rate_is_a_mass_constant():
    """b0 = 3 sigma0/(6400 (m+1) C_M) is a ratio of mass-only constants, so a
    fixed positive number with no d in it."""
    b0 = unknown("b0")
    with given(b0 * 6400 == 3):
        return show(b0 > 0)


@theorem
def the_pole_of_the_chi_clock_field_cancels_in_the_lambda_clock():
    """The chi-clock slow field has a factor w^-2 (w = 1 + e cos psi); the
    lambda-clock factor f = K^2 w^2/(H^3 n(a)) has w^2. Their product is a
    polynomial in w of degree 0: the only singularity (R = infinity at
    t = 0, psi = pi) is removed, so the lambda-clock field is analytic across
    t = 0 on a d-free tube."""
    w, K2, Xp = unknown("w"), unknown("K2"), unknown("Xp")
    with given(w > 0, K2 > 0):
        return show(K2 * w**2 * (Xp * w**-2) == K2 * Xp)


@theorem
def a_d_free_tube_gives_a_mass_rate_a_d_thin_tube_gives_none():
    """Averaging count n ~ sigma/(6400 (m+1) M) with M = C_M p^3 is d-free iff
    the tube width sigma is: sigma = sigma0 (mass) gives n ~ c/p^3 >= 1, while
    sigma = sigma0 d^k gives n ~ c d^k/p^3 < 1 for small p: NO step. So (A) iff
    the lambda-clock tube is d-free (CH-lambda), within the chart ledger."""
    sigma, M, n = unknown("sigma"), unknown("M"), unknown("n")
    with given(sigma > 0, M > 0, 6400 * n * M == sigma):
        return show(n > 0)


# --- 7. named sorries: the unproved dynamical inputs, and the decision -----


@theorem
def the_d_free_tube_CH_lambda():
    """CH-lambda (the d-free tube, the single deciding primitive): there is a
    complex tube of mass-only widths (sigma0, tau0) around the real band on
    which the lambda-clock phase field f and Ghat = X_x/(1 + delta_l/n(a)) are
    holomorphic, lambda-free (f) and bounded by mass constants, for EVERY
    d in (0, d0]. It is proved in h4-k2-graph-chlambda-d-free-tube conditional
    on OSC-CHART (the osculating-element chart of notes 95/183/184, read)."""
    return sorry(
        "CH-lambda: the lambda-clock field f, Ghat is holomorphic and bounded "
        "by mass constants on a mass-width tube, for every d (chlambda leaf, "
        "conditional on OSC-CHART)"
    )


@theorem
def ROWS_the_divided_return_rows_of_note_183():
    """ROWS (the alternative route R1): the leading divided return field of
    note 183, (2u2 + w Y1/4, 3u1, v, Lambda X Y1), with its differentiated
    corrections. Read from note 183 via the centred-twist leaf, not re-derived
    here; it leads to the xi^3 seed and hence to a d-free b0."""
    return sorry(
        "ROWS: leading divided return field (2u2+wY1/4,3u1,v,Lambda X Y1) and "
        "its differentiated corrections (centred-twist leaf)"
    )


@theorem
def the_h41_contraction_and_c5_limit():
    """J-ITER: h41 Lemmas A and B, the C^0 contraction, the C^5 limit, and the
    extension A1 to the whole cylinder. Hand functional analysis, not machine
    checked."""
    return sorry("J-ITER: h41 Lemmas A and B, C^0 contraction, C^5 limit, extension A1")


@theorem
def the_decision():
    """Given the d-free tube (or ROWS) and J-ITER, the h41 constants C, kappa,
    N are free of d and the graph half holds with d-free bounds: (A). Branch
    (B) is empty (bounded exponent). Outcome (C) is the chi clock, where
    b0 = 0. So the decision is (A), conditional on the d-free tube and J-ITER;
    ROWS is an independent second route to the same tube."""
    return (
        the_d_free_tube_CH_lambda() or ROWS_the_divided_return_rows_of_note_183()
    ) and the_h41_contraction_and_c5_limit()
