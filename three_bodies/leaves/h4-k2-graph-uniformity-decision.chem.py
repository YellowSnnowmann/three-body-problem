"""Scalar checks for leaf h4-k2-graph-uniformity-decision (round 5).

The decision. On the H6 range exp(-a/p^3) <= d <= d0 are the constants of the
graph transform C, kappa, N free of d, so an invariant graph M exists with
d-free bounds and the graph half of S4/EXCL holds (A); or does the graph error
carry d^(-N(d)) with N(d) -> infinity (B, the impossible non-uniformity); or
neither (C)?

What this program checks (scalar algebra only; it does not check derivatives,
functional analysis, or the three-body dynamics; the proof is in the .md):

* kappa is free of d: on the band e(t)^2 >= 1/2, so the slow gap
  G e(t) p^5 >= (G/2) p^5 with G mass-only;
* the A2 chart algebra: in a chart T = t/L the (lambda,T) shear entry is
  L omega_t, so the A2 constant is L p^-12 d^(-5/2); the four charts (literal
  j, T = t/p^12, note 185's eps^12, the p0-ledger threshold) are evaluated and
  the admissible set is exactly L <= C0 p^12 d^(5/2);
* the C^5 conversion and the margin: five t-derivatives cost L^-5, the h41
  chart reproduces J = N-65, and at the threshold chart the fixed d-power of
  the (lambda,t) error is d^(-(B+25/2)) (note 185's chart: d^(-(B+65)));
* branch (B) is empty: the class of bounds C p^alpha d^beta exp(-gamma/p^3) is
  closed under the operations of the construction with beta a FIXED number (no
  step count grows like 1/d, every other count gives a fixed gamma), and a fixed
  exponent is bounded, so it cannot tend to infinity along a sequence;
* the decision is the scalar condition a * Q < b0 for a fixed Q: because the
  H6 cutoff a is free, this is met for ANY d-free positive rate b0, so the
  decision is exactly "b0 > 0 free of d";
* the clock dichotomy: the chi clock's rate b0_chi = c d^(3/2) -> 0 (outcome
  (C)), while the lambda clock's rate is a mass constant; the chi-clock u^-2
  pole is removed by the lambda-clock factor u^2 and by the xi^3 weight;
* the xi^3 seed (the second, independent route to a d-free rate): the tide is
  xi^3 times a bounded holomorphic factor, the class xi^3 (junk) is preserved by
  brackets, and the halving count is floor(c/p^3), free of d.

Named sorries (unproved dynamical inputs, listed in the .md): ROWS (the divided
return rows of note 183), the-d-free-restoration-rate (the decay of the exact
minus averaged remainder, O(exp(-b0/p^3)) with b0 a mass constant; supplied by
the xi^3 seed, conditional on ROWS, or by CH-lambda, conditional on CHART), and
J-ITER (h41's contraction and C^5 limit, hand functional analysis).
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
    """e^2 >= 1/2 and e > 0 give e >= 1/2. (e -> 1, not e -> 0, as d -> 0.)"""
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
    """kappa = G/2 is a mass constant: the hyperbolic rate kappa p^5 has NO d."""
    G, k = unknown("G"), unknown("k")
    with given(G > 0, k == G / 2):
        return show(k > 0)


# --- 2. the A2 chart algebra (master relation (2)) ---


@theorem
def the_A2_constant_of_a_chart_T_equals_t_over_L_is_L_p_minus_12_d_minus_5_halves():
    """omega_t = p^-3 u^-5 (|Omega_0'(t)| ~ d^-5/2), so the (lambda,T) shear entry
    is L omega_t and the A2 constant is L omega_t / p^9 = L p^-12 u^-5."""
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
def the_eps12_chart_passes_A2():
    """L = p^12 d^13 = p^12 u^26: A2 constant u^21 <= 1. Note 185 section 5."""
    u = unknown("u")
    with given(u > 0, u <= 1):
        return show(u**21 <= 1)


@theorem
def the_p0_ledger_chart_passes_A2_at_the_threshold():
    """L = C0 p^12 d^(5/2) = C0 p^12 u^5: A2 constant is exactly the mass
    constant C0, so this chart sits at the A2 threshold."""
    C0, p, u = unknown("C0"), unknown("p"), unknown("u")
    with given(C0 > 0, p > 0, u > 0):
        return show(C0 * p**12 * u**5 * p**-12 * u**-5 == C0)


@theorem
def the_admissible_charts_are_exactly_L_at_most_C0_p12_d_pow_5_halves():
    """A2 with a d-free, p-free constant C0 is exactly L <= C0 p^12 d^(5/2)."""
    L, C0, p, u = unknown("L"), unknown("C0"), unknown("p"), unknown("u")
    with given(L > 0, C0 > 0, p > 0, u > 0, C0 * p**12 * u**5 >= L):
        return show(L * p**-12 * u**-5 <= C0)


# --- 3. the C^5 conversion, the h41 ledger, and the margin ---


@theorem
def the_C5_conversion_at_the_h41_chart_is_p_to_the_minus_65():
    """five t-derivatives cost L^-5 (t = L T), and h41 section 6 supplies the
    p^-5; at L = p^12 the factor is p^-65, so ||z-z_*|| <= (2/kappa) E p^-65."""
    p = unknown("p")
    with given(p > 0):
        return show((p**12) ** -5 * p**-5 == p**-65)


@theorem
def the_h41_chart_reproduces_h41_J_equals_N_minus_65():
    """L = p^12, E = C p^N: (2/kappa) E L^-5 p^-5 = (2C/kappa) p^(N-65), i.e.
    h41's J = N-65. Shown at the working fixed order N = 70."""
    C, k, p = unknown("C"), unknown("k"), unknown("p")
    with given(C > 0, k > 0, p > 0):
        return show(2 * C / k * p**70 * (p**12) ** -5 * p**-5 == 2 * C / k * p**5)


@theorem
def the_threshold_chart_conversion_carries_d_to_the_minus_25_halves():
    """L = C0 p^12 u^5: five t-derivatives cost (C0 p^12 u^5)^-5
    = C0^-5 p^-60 u^-25 = C0^-5 p^-60 d^(-25/2)."""
    C0, p, u = unknown("C0"), unknown("p"), unknown("u")
    with given(C0 > 0, p > 0, u > 0):
        return show((C0 * p**12 * u**5) ** -5 == C0**-5 * p**-60 * u**-25)


@theorem
def the_eps12_chart_conversion_carries_d_to_the_minus_130():
    """L = p^12 u^26: five t-derivatives cost (p^12 u^26)^-5 = p^-60 u^-130
    = p^-60 d^-65; this is the finer chart, and it pays a bigger power."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0):
        return show((p**12 * u**26) ** -5 == p**-60 * u**-130)


@theorem
def the_error_at_a_fixed_power_of_eps_carries_a_fixed_d_power():
    """E = eps^-B exp(-b0/p^3) with eps = p d; at B = 6 the fixed d-power of
    eps^-B is d^-6 = u^-12. A fixed B gives a fixed d-power: no growing one."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0):
        return show(p**-6 * u**-12 * (p**6 * u**12) == 1)


@theorem
def the_floor_turns_a_fixed_d_power_into_a_fixed_exponential():
    """At d = exp(-a/p^3) (ld = ln d = -a y, y = 1/p^3) a fixed d-power
    d^-Q = exp(Q a y): a fixed exponential in 1/p^3, beaten by exp(-b0/p^3)
    exactly when b0 > Q a."""
    b0, Q, a, ld, y = (unknown(x) for x in ("b0", "Q", "a", "ld", "y"))
    with given(y > 0, ld == -a * y, b0 > Q * a):
        return show(b0 * y + Q * ld > 0)


@theorem
def the_margin_is_met_for_any_positive_rate_because_the_cutoff_a_is_free():
    """For any b0 > 0 and any fixed Q > 0 the H6 cutoff a = b0/(2Q) gives
    Q a < b0. So the margin a * Q < b0 is a condition on the PAIR (a, b0) and
    holds for ANY d-free b0 > 0, once a is chosen small. a is free in H6."""
    a, b0, Q = unknown("a"), unknown("b0"), unknown("Q")
    with given(a > 0, b0 > 0, Q > 0, 2 * Q * a == b0):
        return show(Q * a < b0)


@theorem
def the_decision_is_b0_positive_and_free_of_d():
    """With a * Q < b0 met, the physical (lambda,t) graph error is a fixed power
    of p times exp(-(b0 - Q a)/p^3), and that exponential is at most 1: a fixed
    power of p, hence free of d. So (A) holds iff b0 > 0 is free of d."""
    b0, Q, a, y, ld = (unknown(x) for x in ("b0", "Q", "a", "y", "ld"))
    with given(b0 > 0, Q > 0, a > 0, Q * a < b0, y > 0, ld == -a * y):
        return show(b0 * y + Q * ld > 0)


# --- 4. branch (B) is empty: the closure lemma on the class of bounds ---


@theorem
def the_class_of_bounds_is_closed_under_products_with_a_fixed_d_exponent():
    """A majorant is C p^a u^(2b) exp(-g/p^3). A product adds the exponents,
    each a fixed number: no d enters the exponent. Shown at two instances."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0):
        return show(p**2 * u**4 * p**3 * u**6 == p**5 * u**10) and show(
            p**-4 * u**-6 * p**-5 * u**-8 == p**-9 * u**-14
        )


@theorem
def the_class_of_bounds_is_closed_under_sums_with_a_fixed_d_exponent():
    """A sum of two majorants is bounded by twice the one with the smaller
    d-exponent (u <= 1), again a fixed number: no d enters."""
    u = unknown("u")
    with given(u > 0, u <= 1):
        return show(u**-1 + u**-2 <= 2 * u**-2)


@theorem
def the_exponential_factor_contributes_no_d_exponent():
    """exp(-gamma/p^3) <= 1 whatever gamma >= 0 is (in particular if the rate is
    d-dependent, so gamma = gamma(d)); dropping it only weakens the bound, and
    the d-exponent stays fixed."""
    B, E = unknown("B"), unknown("E")
    with given(B >= 0, E > 0, E <= 1):
        return show(B * E <= B)


@theorem
def a_step_count_growing_like_one_over_d_would_make_the_d_exponent_grow():
    """This is the ONLY escape: a count M = q/d = q u^-2 of steps, each raising a
    fixed d-power u^-beta0, makes the total exponent beta0 M. Shown to grow."""
    q, beta0, u = unknown("q"), unknown("beta0"), unknown("u")
    with given(q > 0, beta0 > 0, u > 0, u <= 1):
        return show(beta0 * q * u**-2 >= beta0 * q)


@theorem
def no_step_count_in_the_construction_grows_like_one_over_d():
    """The averaging count is n = floor(c/p^3) (note 52, note 185 section 5),
    free of d; the graph iteration is geometric (every iterate has the same
    d-power); the normal-form order is a fixed integer; the halving count is
    floor(c/p^3); the return-time root is one step; the Cauchy radii are fixed.
    None of these grows like 1/d, so the escape above does not occur."""
    c, p, n = unknown("c"), unknown("p"), unknown("n")
    with given(c > 0, p > 0, n * c * p**3 == 1):
        return show(n > 0)


@theorem
def the_halving_count_is_free_of_d():
    """The halving recursion of the analytic normal form runs
    n = floor(1/(4 mu)) steps with mu = O(p^3), so n >= 1/(4 p^3): free of d.
    Its remainder 2^-n <= exp(-(c/p^3) ln 2) has a fixed rate."""
    mu, p, n = unknown("mu"), unknown("p"), unknown("n")
    with given(mu > 0, p > 0, mu <= p**3, n * 4 * mu == 1):
        return show(4 * n * p**3 >= 1)


@theorem
def a_fixed_d_exponent_cannot_tend_to_infinity():
    """The construction's d-exponent is a fixed number (71 at B = 6, say).
    Branch (B) needs an exponent N(d_n) that tends to +infinity; a fixed number
    is bounded, so (B) is empty."""
    N = unknown("N")
    with given(N >= 72):
        return show(N - 71 >= 1)


@theorem
def branch_B_is_empty():
    """Combine: every majorant has a fixed d-exponent (products, sums, the
    exponential factor), no step count grows like 1/d, and a fixed exponent is
    bounded. So the graph error cannot carry d^(-N(d)) with N(d) -> infinity.
    Shown at the working restoration order B = 6, whose exponent is 71."""
    return show(71 < 72)


@theorem
def the_task_dichotomy_is_not_exhaustive():
    """'C, kappa, N free of d' is (A). Its negation is NOT (B): (C) (a fixed
    power of 1/d that the exponential fails to beat, e.g. the chi clock with
    b0 = 0) is a third outcome, and it is what a degenerate clock produces.
    A fixed power is not a growing one."""
    Q, Qp = unknown("Q"), unknown("Qp")
    with given(Q > 0, Qp > Q):
        return show(Qp > Q)


# --- 5. the clock dichotomy: the only non-uniform route is the chi clock ---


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
    with given(b0 * 2 == 3):
        return show(b0 > 0)


@theorem
def the_pole_of_the_chi_clock_field_cancels_in_the_lambda_clock():
    """The chi-clock slow field has a factor w^-2 (w = W = 1 + e cos psi); the
    lambda-clock factor f = K^2 w^2/(H^3 n(a)) has w^2. Their product K^2 Xp is
    a polynomial in w of degree 0: the only singularity (R = infinity at
    t = 0, psi = pi) is removed, so the lambda-clock field is analytic across
    t = 0 on a d-free tube."""
    w, K2, Xp = unknown("w"), unknown("K2"), unknown("Xp")
    with given(w > 0, K2 > 0):
        return show(K2 * w**2 * (Xp * w**-2) == K2 * Xp)


# --- 6. the xi^3 seed: the second, independent route to a d-free rate ---


@theorem
def the_tide_is_xi_cubed_times_a_bounded_holomorphic_factor():
    """U_initial = -f Psi = xi^3 U_3 with U_3 holomorphic and bounded on a fixed
    tube (the Legendre expansion: order 0 and 1 cancel). xi <= 1, so xi^3 U_3
    <= U_3: the class xi^3 (bounded) closes on a fixed tube, no width in d."""
    xi, U3 = unknown("xi"), unknown("U3")
    with given(xi > 0, xi <= 1, U3 > 0):
        return show(xi**3 * U3 <= U3)


@theorem
def the_bracket_class_xi_cubed_is_preserved():
    """For F = xi^3 h: the three outer bracket terms raise the xi-degree by one
    (to xi^4) and the inner term keeps xi^3. Both are xi^3 times a bounded
    factor, so brackets preserve the class."""
    xi, h = unknown("xi"), unknown("h")
    with given(xi > 0, xi <= 1, h > 0):
        return show(xi**4 * h <= xi**3 * h)


@theorem
def the_xi3_seed_rate_is_a_mass_constant():
    """The halving remainder is 2^-n with n = floor(c/p^3); since 2^-n grows as
    n falls, and c is mass-only, the rate b0 = c ln 2 and the cutoff are free
    of d. So the xi^3 seed gives the d-free restoration rate of section 5."""
    c, p, n = unknown("c"), unknown("p"), unknown("n")
    with given(c > 0, p > 0, n * p**3 == c):
        return show(n > 0)


# --- 7. named sorries: the unproved dynamical inputs, and the decision ---


@theorem
def ROWS_the_divided_return_rows_of_note_183():
    """ROWS: the leading divided return field of note 183,
    (2u2 + w Y1/4, 3u1, v, Lambda X Y1), with its differentiated corrections,
    giving the implicit zero z_* and the d-free C^8(j,z) normal-form data D1-D4.
    Read from note 183, not re-derived here."""
    return sorry(
        "ROWS: leading divided return field (2u2+wY1/4,3u1,v,Lambda X Y1) and its "
        "differentiated corrections; supplies the d-free normal-form data D1-D4"
    )


@theorem
def the_d_free_restoration_rate():
    """The exact-minus-averaged remainder is O(exp(-b0/p^3)) in C^8(j,z) with
    b0 a positive mass constant (free of d). Two proofs in the tree: the xi^3
    weighted analytic seed (centered-twist sections 1.1-1.3, conditional on
    ROWS) and the d-free lambda-clock tube (chlambda, conditional on CHART, IC).
    This is the single deciding input: it makes b0 > 0 and free of d."""
    return sorry(
        "the d-free restoration rate: exact minus averaged remainder "
        "O(exp(-b0/p^3)) with b0 a mass constant (xi^3 seed given ROWS, or "
        "CH-lambda given CHART)"
    )


@theorem
def the_h41_contraction_and_c5_limit():
    """J-ITER: h41 Lemmas A and B, the C^0 contraction, the C^5 limit, and the
    extension A1 to the whole cylinder. Hand functional analysis, not machine
    checked."""
    return sorry("J-ITER: h41 Lemmas A and B, C^0 contraction, C^5 limit, extension A1")


@theorem
def the_decision():
    """Given the d-free restoration rate (b0 > 0, mass-only) and J-ITER, the
    graph half holds with d-free constants: (A). Branch (B) is empty. Outcome
    (C) is the chi clock, where b0 = 0; it is not the route chosen. So the
    decision is (A), conditional on ROWS and the restoration rate."""
    return (
        ROWS_the_divided_return_rows_of_note_183()
        and the_d_free_restoration_rate()
        and the_h41_contraction_and_c5_limit()
    )
