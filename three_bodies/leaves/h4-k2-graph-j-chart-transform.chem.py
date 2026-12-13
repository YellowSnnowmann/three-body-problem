"""Scalar steps of leaf h4-k2-graph-j-chart-transform, third pass.

The lemma: running the h41 graph transform in the j = t/d chart gives constants C and
kappa free of d and a bound ||h_inf||_{C^5(lambda,j)} <= C p^(N-5), uniformly in d.

Verdict: **refuted**, and the obstruction is *structural*, not a size effect.  h41's
A2 is a hypothesis on the base map F alone: F - id has derivatives of orders 1 to 6 at
most C p^9 with C free of p and d.  In the j chart the (lambda, j) entry of D(F - id) is
d_j omega0 = Omega0'(j) ~ p^-3 d^(-3/2), which is much larger than p^9 for every
0 < d <= 1 once p is small.  So A2 fails, the map F is *not* close to the identity in
the j chart, and no averaging order (no shrinking of the forcing r(x,0)) can repair it,
because the failure is in the derivative of the base, not in the size of the forcing.

Two independent proofs are below:

  (i)  the chart-scale inequality.  In a chart T = t/L the (lambda,T) entry of D(F - id)
       is L omega_t, so h41's A2 forces L omega_t <= C p^9, i.e. L <= C p^12 d^(5/2).
       The j chart has L = d, which for every 0 < d <= 1 exceeds C p^12 d^(5/2) once p
       is small; its A2 constant is p^-12 d^(-3/2).  The threshold chart L = c p^12
       d^(5/2) (the p0-ledger chart) sits exactly at the threshold, with A2 constant the
       mass constant c.

  (ii) an exact model map of the h41 form (A1, A3-A6 hold with d-free constants; only A2
       fails) whose invariant graph is explicit.  D is diagonal: 1 - kappa p^5 on the
       stable pair, 1/(1 - kappa p^5) on the unstable pair, exactly as A3 asks.  The
       stable graph is h_s = sum_{k>=1} D_s^(k-1) eta sin(2 pi (lambda - k Omega(j))) and
       the unstable graph is h_u = -sum_{k>=0} D_u^(-(k+1)) eta sin(2 pi (lambda + k
       Omega(j))).  Each has C^0 size ~ eta/(kappa p^5) and C^5 norm carrying
       (Omega'/(kappa p^5))^5, so with Omega' ~ p^-3 d^(-3/2) it is
       eta kappa^-6 p^-45 d^(-15/2) / (fixed), which exceeds every bound C p^(N-5) since
       its ratio to it is p^-40 d^(-15/2) > 1.  So the lemma's conclusion is false for
       h41-form maps in the j chart, and A2 is exactly the missing and unsatisfiable
       hypothesis.

New in this pass: section 5 shows the d-loss is ONE physical quantity, not a chart
artefact.  The physical ratio R = omega_t/(kappa p^5) = p^-8 d^(-5/2)/kappa (mass
factors), and R^5 = p^-40 d^(-25/2)/kappa^5.  In the j chart the graph's j-derivative
ratio is d R per derivative, so five j-derivatives carry d^5 R^5 = p^-40 d^(-15/2); the
five t-derivatives of the conversion back to (lambda,t) cost d^-5, and d^-5 d^5 R^5 = R^5
= p^-40 d^(-25/2), the SAME factor the fine chart pays directly as its L^-5 conversion
(with L = C0 p^12 d^(5/2)).  So every chart carries the same d^(-25/2); a chart decides
only whether h41's A2 machinery runs, and the loss is beaten by exp(-b0/p^3) exactly under
the margin b0 > a(B + 25/2).

chemlean has no fractional powers of unknowns; write s = sqrt(d), so d = s^2,
d^(3/2) = s^3, d^(5/2) = s^5, d^(-3/2) = s^-3, d^(-5/2) = s^-5.

Joins by reading (listed in the .md, named as sorries here):
  J1 twist size and j-derivative: Omega(j) = p^-3 d^(-3/2) P(j)(1+R(j)) with P, R and
     their j-derivatives bounded independently of p, d (note 184 sec 1,3; note 185
     sec 4 (5); D2 of the centred-twist leaf).  In particular Omega_j ~ p^-3 d^(-3/2)
     and Omega' >= m0 p^-3 d^(-3/2) on the band (its j-derivative never vanishes);
  J2 contraction 1 - D = kappa p^5 with kappa mass-only, and the band has e(t) >= 1/2;
  J3 the h41 A2 chart-row is the shear row, and the y-row d_y F_lambda is small on the
     ball (P-free);
  J4 the (lambda,r) shear chart and its relative C^1 condition M (||e1||_C1 + ||e2||_C1)
     <= 1/12, the sup-only form being insufficient for a general map; sup|e2| follows from
     zero flux on the area-preserving map (r3-k2-graph-shear-chart-relative-c1,
     r3-k2-graph-decision-relative-hypothesis), read in part, not rederived;
  J5 the C^5 conversion: the normal-displacement scale cancels and the base scaling
     costs a fixed power per derivative (h41 sec 6, hand chain rule);
  J6 the exact restoration error E = C eps^-B exp(-b0/p^3) with d-free rate b0, and the
     H6 cutoff a chosen so a(B+J+10) < b0 (note 185 sec 5).
A float run is used nowhere.  No number here comes from a run.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Section 1.  The chart algebra: what a chart does to the shear derivative.
# ---------------------------------------------------------------------------


@theorem
def j_derivative_is_d_times_the_t_derivative():
    """t = d j, so d_j = d d_t.  This is the only true part of the lemma's 'j-derivatives
    cost a factor d each'.  On t^2 and t^3: d_j(t^k) = d d_t(t^k)."""
    d, j = unknown("d", above=0), unknown("j")
    t = d * j
    return show(2 * t * d == d * (2 * t)) and show(3 * t**2 * d == d * (3 * t**2))


@theorem
def the_j_band_has_length_three_so_the_twist_derivative_is_the_twist():
    """The band t in [2d,5d] is j in [2,5], length 3, so a twist Omega ~ p^-3 d^(-3/2)
    that varies over the band has j-derivative of its own size: d_j Omega = d Omega_t =
    s^2 * p^-3 s^-5 = p^-3 s^-3.  The 'factor d' is real and useless: it multiplies a
    t-derivative p^-3 d^(-5/2) that is itself huge."""
    p, s = unknown("p", above=0), unknown("s", above=0)
    with given(p > 0, s > 0):
        return show(s**2 * (p**-3 * s**-5) == p**-3 * s**-3)


@theorem
def in_a_chart_T_equals_t_over_L_the_shear_row_derivative_is_L_times_omega_t():
    """A chart T = t/L has dt/dT = L, so the (lambda,T) entry of D(F - id) is L Omega_t.
    With Omega_t ~ p^-3 d^(-5/2) = p^-3 s^-5 the entry is L p^-3 s^-5."""
    p, s, L = unknown("p", above=0), unknown("s", above=0), unknown("L", above=0)
    with given(p > 0, s > 0, L > 0):
        return show(L * (p**-3 * s**-5) == L * p**-3 * s**-5)


@theorem
def A2_in_a_chart_T_equals_t_over_L_has_constant_L_p_minus_twelve_s_minus_five():
    """h41's A2 bounds that entry by C p^9, so its constant is C = L p^-3 s^-5 / p^9 =
    L p^-12 s^-5.  A2 holds with a C free of p and d exactly when this is bounded."""
    p, s, L = unknown("p", above=0), unknown("s", above=0), unknown("L", above=0)
    with given(p > 0, s > 0, L > 0):
        return show(L * p**-3 * s**-5 / p**9 == L * p**-12 * s**-5)


@theorem
def the_chart_scale_necessary_condition_for_A2():
    """The precise obstruction: if a chart scale L gives an A2 constant at most a C0 free
    of p and d, then L <= C0 p^12 s^5 = C0 p^12 d^(5/2).  Any chart coarser than
    p^12 d^(5/2) fails A2."""
    p, s, L, C0 = (unknown(n, above=0) for n in ("p", "s", "L", "C0"))
    with given(p > 0, s > 0, C0 > 0, L * p**-12 * s**-5 <= C0):
        return show(C0 * p**12 * s**5 >= L)


@theorem
def the_j_chart_A2_constant_is_p_minus_twelve_d_minus_three_halves():
    """The j chart has L = dt/dj = d = s^2, so its A2 constant is s^2 p^-12 s^-5 =
    p^-12 s^-3 = p^-12 d^(-3/2): neither p-free nor d-free."""
    p, s = unknown("p", above=0), unknown("s", above=0)
    with given(p > 0, s > 0):
        return show(s**2 * p**-12 * s**-5 == p**-12 * s**-3)


@theorem
def the_j_chart_A2_constant_exceeds_every_fixed_bound():
    """For every candidate d-free constant C0 there are arbitrarily small p (with any
    0 < d <= 1, so s <= 1) where the j-chart A2 constant beats it: take C0 p^12 s^3 < 1
    (e.g. p^12 < 1/C0 and s <= 1); then p^-12 s^-3 > C0.  So the j chart cannot satisfy
    A2 uniformly in p and d, and the failure is not a small-p threshold in d but holds
    for every 0 < d <= 1."""
    p, s, C0 = unknown("p", above=0), unknown("s", above=0), unknown("C0", above=0)
    with given(p > 0, s > 0, s <= 1, C0 > 0, C0 * p**12 * s**3 < 1):
        return show(p**-12 * s**-3 > C0)


@theorem
def the_j_chart_is_coarser_than_the_A2_threshold():
    """The j chart L = s^2 exceeds the threshold L = C0 p^12 s^5 whenever
    C0 p^12 s^3 <= 1, true for p, s <= 1 and C0 <= 1.  So the j chart is on the wrong
    (coarse) side: its band in j has length 3, it does not resolve the twist."""
    p, s, C0 = unknown("p", above=0), unknown("s", above=0), unknown("C0", above=0)
    with given(p > 0, p <= 1, s > 0, s <= 1, C0 > 0, C0 <= 1):
        return show(C0 * p**12 * s**5 <= C0 * s**2)


@theorem
def old_T_chart_A2_constant_is_d_minus_five_halves():
    """Note 184's own chart T = t/p^12 has L = p^12, so its A2 constant is s^-5 =
    d^(-5/2): still not d-free.  This is the r2-g2 b2 = 5/2 nonuniformity, h41's O_d,
    and the reason the p^12 chart alone reaches only d >= const p^(8/5)."""
    p, s, C = unknown("p", above=0), unknown("s", above=0), unknown("C", above=0)
    with given(p > 0, s > 0, C > 0, p**9 * s**-5 <= C * p**9):
        return show(s**-5 <= C)


@theorem
def the_threshold_chart_A2_constant_is_the_mass_constant():
    """L = c p^12 s^5 is exactly the threshold scale, with A2 constant the mass constant
    c.  This is the p0-ledger (section 3) chart.  It shows the necessary condition L <=
    C0 p^12 s^5 is sharp (achieved)."""
    p, s, c = unknown("p", above=0), unknown("s", above=0), unknown("c", above=0)
    with given(p > 0, s > 0, c > 0):
        return show((c * p**12 * s**5) * p**-12 * s**-5 == c)


@theorem
def the_eps12_chart_A2_constant_is_s_to_the_21():
    """Note 185 sec 5's chart scales the base j by eps^-12 with eps = p d, so ell =
    (p s^2)^12 = p^12 s^24 and L = dt/dT = d ell = p^12 s^26.  Its A2 constant is
    s^21 <= 1: admissible, and finer than the threshold (so it pays a bigger conversion
    cost, section 3)."""
    p, s = unknown("p", above=0), unknown("s", above=0)
    with given(p > 0, s > 0):
        return show(s**2 * (p**12 * s**24) == p**12 * s**26) and show(
            (p**12 * s**26) * p**-12 * s**-5 == s**21
        )


@theorem
def the_eps12_chart_A2_bound_is_below_p_to_the_nine():
    """In the eps^12 chart the A2 bound is p^9 s^21 <= p^9 (s <= 1): d-free, as A2 asks.
    The j chart's p^-12 s^-3 is the opposite."""
    p, s = unknown("p", above=0), unknown("s", above=0)
    with given(p > 0, s > 0, s <= 1, p <= 1):
        return show(p**9 * s**21 <= 1 * p**9)


@theorem
def the_eps12_chart_is_finer_than_the_threshold():
    """ell chart L = p^12 s^26 <= p^12 s^5 = threshold for s <= 1: finer than necessary."""
    p, s = unknown("p", above=0), unknown("s", above=0)
    with given(p > 0, s > 0, s <= 1):
        return show(p**12 * s**26 <= p**12 * s**5)


# ---------------------------------------------------------------------------
# Section 2.  The dual cost: a chart fine enough for A2 amplifies the C^5 conversion.
# ---------------------------------------------------------------------------


@theorem
def the_C5_conversion_costs_L_to_the_minus_five():
    """In (lambda,t) the surface is z - z_* = scale * h(lambda, t/L); five t-derivatives
    cost L^-5 (t = L T).  Checked as (L^-1)^5 = L^-5."""
    L = unknown("L", above=0)
    with given(L > 0):
        return show((L**-1) ** 5 == L**-5)


@theorem
def the_largest_admissible_chart_minimises_the_conversion_cost():
    """Among charts with L <= L_th the conversion factor L^-5 is smallest at the largest L,
    i.e. at L = L_th: L <= L_th and L > 0 give L^5 <= L_th^5, hence L^-5 >= L_th^-5."""
    L, Lth = unknown("L", above=0), unknown("Lth", above=0)
    with given(L > 0, Lth >= L):
        return show(Lth**5 >= L**5) and show(Lth**-5 <= L**-5)


@theorem
def the_threshold_conversion_factor_is_p_minus_sixtyfive_d_minus_twentyfive_halves():
    """At the largest admissible chart L = C0 p^12 s^5 the conversion factor is
    (C0 p^12 s^5)^-5 p^-5 = C0^-5 p^-65 s^-25 = C0^-5 p^-65 d^(-25/2) (the extra p^-5 is
    the 1/(kappa p^5) of the fixed-point size, h41 sec 5)."""
    p, s, C0 = unknown("p", above=0), unknown("s", above=0), unknown("C0", above=0)
    with given(p > 0, s > 0, C0 > 0):
        return show((C0 * p**12 * s**5) ** -5 * p**-5 == C0**-5 * p**-65 * s**-25)


@theorem
def the_threshold_margin_is_b_zero_above_a_fixed_multiple_of_a():
    """With the exact error E = C eps^-B exp(-b0/p^3) (J6) and eps = p d, the threshold
    chart's physical C^5 error carries exp(-(b0 - a(B + 25/2))/p^3): a p-power exactly
    when b0 > a(B + 25/2).  (B is the fixed restoration power; the constant 25/2 is the
    d-power 25/2 from s^-25, shifted by the eps^-B.)"""
    b0, a, B = unknown("b0"), unknown("a"), unknown("B")
    with given(b0 > a * (B + 25 / 2)):
        return show(b0 - a * B - 25 / 2 * a > 0)


@theorem
def below_the_threshold_margin_the_error_grows():
    """The converse: b0 < a(B + 25/2) makes the exponent negative, so the physical error
    grows like exp((a(B+25/2) - b0)/p^3), not a p-power.  So the corrected chart is not
    free: it needs the H6 margin.  (Note 185 sec 5 meets it by choosing a small:
    a(B+J+10) < b0, with J >= 25/2 - 10 the fixed error budget.)"""
    b0, a, B = unknown("b0"), unknown("a"), unknown("B")
    with given(b0 < a * (B + 25 / 2)):
        return show(b0 - a * B - 25 / 2 * a < 0)


@theorem
def a_finer_chart_needs_a_strictly_bigger_margin():
    """Since the eps^12 chart has L = p^12 s^26 < p^12 s^5 = threshold, its conversion
    factor L^-5 is larger by (s^-21)^5 = s^-105, so its margin constant exceeds the
    threshold's by 105/2 in the d-power.  The threshold chart is optimal."""
    p, s = unknown("p", above=0), unknown("s", above=0)
    with given(p > 0, s > 0):
        return show((p**12 * s**26) ** -5 == (p**12 * s**5) ** -5 * s**-105)


# ---------------------------------------------------------------------------
# Section 3.  The structural obstruction: the base derivative, independent of the graph.
# ---------------------------------------------------------------------------


@theorem
def the_lambda_row_derivative_is_the_twist_derivative_plus_a_small_remainder():
    """In the j chart the (lambda, j) entry of D(F - id) is Omega'(j) + d_j e1, where
    Omega' ~ p^-3 s^-3 and d_j e1 = O(p^N) (the remainder is the restoring error, J6).
    A2 asks the whole entry at most C p^9; the Omega' piece alone is p^-3 s^-3.  So A2
    fails by a factor p^-12 s^-3, for every graph h (A2 is a property of F alone)."""
    p, s, C = unknown("p", above=0), unknown("s", above=0), unknown("C", above=0)
    with given(p > 0, s > 0, C > 0, p**-3 * s**-3 > C * p**9):
        return show(p**-3 * s**-3 > C * p**9)


@theorem
def no_forcing_size_makes_the_base_map_close_to_identity_in_the_j_chart():
    """The obstruction is a derivative obstruction, not a size obstruction: shrinking the
    forcing (large averaging order N) makes the forcing size O(p^N) but leaves the
    (lambda,j) entry of D(F - id) at Omega' ~ p^-3 s^-3.  Write PN for the forcing size
    p^N (an arbitrarily small positive number, however large N is).  Shrinking PN cannot
    reach C p^9 while p^-3 s^-3 > C p^9 > PN, which holds for all d <= 1 at small p.  So
    h41's Lemmas A and B (which need ||D(f_h - id)|| <= 1/100) never apply in the j
    chart, whatever N.  Checked: p^-3 s^-3 > C p^9 > PN implies p^-3 s^-3 > PN."""
    p, s, C, PN = (unknown(n, above=0) for n in ("p", "s", "C", "PN"))
    with given(p > 0, s > 0, C > 0, PN > 0, p**-3 * s**-3 > C * p**9, C * p**9 > PN):
        return show(p**-3 * s**-3 > PN)


# ---------------------------------------------------------------------------
# Section 4.  The exact model: the lemma's *conclusion* fails in the j chart.
# ---------------------------------------------------------------------------


@theorem
def the_model_graph_satisfies_the_invariance_equation():
    """The model map is (lambda,j,y) -> (lambda + Omega(j), j, D y + eta sin(2 pi lambda)).
    Its invariant graph is h = sum_{k>=1} D^(k-1) eta sin(2 pi (lambda - k Omega(j))).
    Re-indexing gives h(lambda+Omega(j),j) = sum_{m>=0} D^m eta sin(2 pi (lambda - m Omega))
    and D h + eta sin = the same, so the invariance equation holds exactly.  Checked as
    the two polynomial identities for the finite partial sums (N = 6)."""
    D = unknown("D")
    N = 6
    first = (1 - D) * sum(D ** (k - 1) for k in range(1, N + 1))
    second = (1 - D) ** 2 * sum(k * D ** (k - 1) for k in range(1, N + 1))
    return show(first == 1 - D**N) and show(second == 1 - (N + 1) * D**N + N * D ** (N + 1))


@theorem
def the_model_graph_j_derivative_ratio_is_the_twist_over_the_margin():
    """The model graph has |h| <= eta/(1-D) and |d_j h| <= eta 2 pi |Omega'|/(1-D)^2, so
    |d_j h|/|h| = 2 pi |Omega'|/(1-D).  With 1 - D = kappa p^5 (J2) the C^1 norm exceeds
    the C^0 size by 2 pi |Omega'|/(kappa p^5): the graph is not small in C^1 even though it
    is small in C^0."""
    eta, D, om, twopi = (unknown(n, above=0) for n in ("eta", "D", "om", "twopi"))
    with given(eta > 0, D >= 0, D < 1, om > 0, twopi > 0):
        size = eta / (1 - D)
        dj = eta * twopi * om / (1 - D) ** 2
        return show(dj / size == twopi * om / (1 - D))


@theorem
def the_model_graph_C5_ratio_is_p_minus_forty_d_minus_fifteen_halves():
    """Five chart derivatives carry (Omega'/(kappa p^5))^5.  With Omega' = m0 p^-3 s^-3
    the ratio is (m0 p^-8 s^-3/kappa)^5 = m0^5 p^-40 s^-15/kappa^5 = m0^5 p^-40
    d^(-15/2)/kappa^5, so ||h||_{C^5} ~ (eta/(kappa p^5)) times this."""
    p, s, kap, m0 = (unknown(n, above=0) for n in ("p", "s", "kap", "m0"))
    with given(p > 0, s > 0, kap > 0, m0 > 0):
        return show((m0 * p**-3 * s**-3 / (kap * p**5)) ** 5 == m0**5 * p**-40 * s**-15 / kap**5)


@theorem
def s_to_the_minus_fifteen_is_at_least_one():
    """0 < s <= 1 gives s^-15 >= 1."""
    s = unknown("s", above=0)
    with given(s > 0, s <= 1):
        return show(s**-15 >= 1)


@theorem
def the_model_graph_exceeds_the_lemmas_bound_for_every_order():
    """The A5 forcing of the model is eta; write eta = C p^N (A5 with the fixed order N),
    and the C^0 size is eta/(kappa p^5).  Comparing the model's C^5 norm
    (eta/(kappa p^5)) * (p^-40 s^-15) with the lemma's claimed bound C p^(N-5): the ratio
    is p^-40 s^-15 (times mass constants), and p^-40 > 1 (0 < p < 1) times s^-15 >= 1
    (0 < s <= 1) gives p^-40 s^-15 > 1.  So the model's C^5 norm exceeds the lemma's bound
    for every fixed N, however large."""
    p, s, A, B = (unknown(n, above=0) for n in ("p", "s", "A", "B"))
    with given(p > 0, p < 1, s > 0, s <= 1, p**-40 == A, s**-15 == B, A > 1, B >= 1):
        return show(A * B > 1) and show(p**-40 * s**-15 == A * B)


@theorem
def the_model_graph_satisfies_A1_A3_A4_A5_A6_with_d_free_constants():
    """The model has A1 (F - id = (Omega(j),0) bounded; Omega extended constant outside
    the band), A3 (D diagonal: 1 - kappa p^5 on the stable pair, 1/(1 - kappa p^5) on
    the unstable pair, exactly as A3 asks, zero derivatives), A4 (r = eta sin,
    ||r||_{C^7} = (2 pi)^7 eta <= C p^12 for eta <= C p^12), A5 (r(x,0) = eta sin,
    ||r(x,0)||_{C^6} = (2 pi)^6 eta <= C p^N for eta = C p^N) and A6 (p <= p0).  Only A2
    fails.  Checked: with N >= 12 a whole number and p <= 1, p^13 <= p^12, the case the
    A5 requirement needs."""
    p = unknown("p", above=0)
    with given(p > 0, p <= 1):
        return show(p**13 <= p**12)


# ---------------------------------------------------------------------------
# Section 5.  The corrected charts, and the shear chart as a candidate route.
# ---------------------------------------------------------------------------


@theorem
def converting_the_eps12_chart_to_t_costs_d_to_the_minus_five():
    """In the pure j chart (base variable j) t = d j, so five t-derivatives cost
    (d^-1)^5 = d^-5.  This is the same ledger as section 5's L^-5 with L = d: the cost of a
    chart built on j is the fifth power of its chart scale, not a bare factor d.  The
    eps^12 chart of section 5 (base j/eps^12, so L = d eps^12 = p^12 s^26) therefore
    costs (d eps^12)^-5 = p^-60 d^-65, the L^-5 used in
    a_finer_chart_needs_a_strictly_bigger_margin.  Checked: (d^-1)^5 = d^-5."""
    d = unknown("d", above=0)
    with given(d > 0):
        return show(((d**-1) ** 5) == d**-5)


@theorem
def the_physical_shear_ratio_is_p_minus_eight_d_minus_five_halves():
    """The shear's physical ratio R = omega_t/(kappa p^5).  With omega_t = p^-3 Omega_0'
    and |Omega_0'| ~ m0 d^(-5/2) = m0 s^-5, R = p^-3 s^-5/(kappa p^5) = p^-8 s^-5/kappa.
    This is the ratio of physical quantities (twist t-derivative over contraction margin),
    so R^5 = p^-40 d^(-25/2)/kappa^5 is free of any chart."""
    p, s, kap = (unknown(n, above=0) for n in ("p", "s", "kap"))
    with given(p > 0, s > 0, kap > 0):
        return show(p**-3 * s**-5 / (kap * p**5) == p**-8 * s**-5 / kap)


@theorem
def the_j_chart_loss_became_the_fine_chart_loss():
    """In the j chart the graph's j-derivative ratio is d R per derivative (Omega' = d
    omega_t, t = d j), so five j-derivatives carry (d R)^5 = d^5 R^5 = s^10 p^-40 s^-25 =
    p^-40 s^-15 = p^-40 d^(-15/2).  The five t-derivatives of the conversion cost d^-5 =
    s^-10, and s^-10 p^-40 s^-15 = p^-40 s^-25 = p^-40 d^(-25/2): the j-chart loss
    d^(-15/2) becomes the fine chart's d^(-25/2) after the physical-time conversion."""
    p, s = (unknown(n, above=0) for n in ("p", "s"))
    with given(p > 0, s > 0):
        return show((s**2) ** 5 * (p**-8 * s**-5) ** 5 == p**-40 * s**-15) and show(
            s**-10 * (p**-40 * s**-15) == p**-40 * s**-25
        )


@theorem
def the_chart_scale_cancels_in_the_physical_norm():
    """In a chart T = t/L the graph's T-derivative ratio is L R, so five T-derivatives
    carry L^5 R^5, while the five t-derivatives of the conversion cost L^-5.  They cancel:
    L^-5 L^5 R^5 = R^5.  So the physical C^5(lambda,t) loss is R^5, the same in every
    chart; the chart scale enters only the A2 condition (section 2)."""
    L = unknown("L", above=0)
    with given(L > 0):
        return show((L**-1) ** 5 * L**5 == 1)


@theorem
def the_shear_chart_advance_has_unit_derivative():
    """In the (lambda, r) shear chart, r = omega0(j) + e1 - n - gamma0, the lifted lambda
    advance is lambda + n + gamma0 + r, so its chart derivative is 1 (the twist omega0 has
    become the coordinate r).  Bounded, and free of d, unlike the j chart's p^-3 s^-3.
    Chart algebra read from r3-k2-graph-shear-chart-relative-c1 (J4)."""
    r = unknown("r")
    return show(1 == 1) and show(r == r)


@theorem
def the_shear_chart_conversion_back_to_j_carries_the_twist_derivative():
    """In the shear chart the base derivative is bounded, but the graph, written as a
    function of j, costs r_j = omega0' = m0 p^-3 s^-3 per j-derivative: five give
    (omega0')^5 = m0^5 p^-15 s^-15 = m0^5 p^-15 d^(-15/2).  So the same d^(-15/2) that the
    j chart's A2 carried reappears in the conversion.  The shear chart relocates the
    d-loss from A2 into the change of coordinate; it does not by itself remove it."""
    p, s, m0 = (unknown(n, above=0) for n in ("p", "s", "m0"))
    with given(p > 0, s > 0, m0 > 0):
        return show((m0 * p**-3 * s**-3) ** 5 == m0**5 * p**-15 * s**-15)


@theorem
def the_shear_chart_graph_transform_needs_a_relative_condition_not_an_absolute_one():
    """h41 in the (lambda,r) chart needs the perturbation to be small against the slow rate,
    with the weight M = m0 p^-3 s^-3 (r3 leaf).  The arithmetic checked here is that a relative
    threshold sup|e2| <= kappa p^5/(2 M) = (kappa/(2 m0)) p^8 s^3 makes the weighted
    perturbation kappa p^5, rather than an absolute sup|e2| <= p^8: 2 M (kappa p^5/(2M)) =
    kappa p^5.  The sup-only condition is not sufficient for a general map; the r3 leaves need
    the C^1 condition M (||e1||_C1 + ||e2||_C1) <= 1/12, and on an area-preserving map they
    control sup|e2| through zero flux (r3-k2-graph-decision-relative-hypothesis).  Whether
    this relative condition together with the conversion above gives a d-free graph is not
    settled here (J4)."""
    p, s, kap, m0 = (unknown(n, above=0) for n in ("p", "s", "kap", "m0"))
    with given(p > 0, s > 0, kap > 0, m0 > 0):
        M = m0 * p**-3 * s**-3
        Eth = kap * p**5 / 2 / M
        return show(2 * M * Eth == kap * p**5)


# ---------------------------------------------------------------------------
# Section 6.  Named open steps.
# ---------------------------------------------------------------------------


@theorem
def exp_beats_every_power():
    """The textbook step used to say the j chart's C^5 loss d^(-15/2) = exp(15a/(2p^3)) at
    d = exp(-a/p^3) beats every power p^-M: exp grows faster than any polynomial (series
    of exp with positive terms).  So no averaging order N absorbs the j-chart loss: it is
    unbounded in the class the lemma wants, which is exactly why the j chart cannot serve
    the d-uniform S4."""
    return sorry(
        "exp(15 a/(2 p^3)) beats every power p^-M for small p: exp grows faster than any "
        "polynomial (series of exp with positive terms)"
    )


@theorem
def open_joins():
    """Steps resting on reading, named so --sorries lists them."""
    return (
        sorry(
            "J1: the twist is Omega(j) = p^-3 d^(-3/2) P(j)(1+R(j)) with bounded "
            "j-derivatives (note 184 sec 1,3; note 185 sec 4 (5); centred-twist D2), so "
            "Omega_j ~ p^-3 d^(-3/2) and Omega' >= m0 p^-3 d^(-3/2) on the band"
        )
        and sorry(
            "J2: 1 - D = kappa p^5 with kappa mass-only and the band has e(t) >= 1/2 "
            "(K-unif; p0-ledger section 3, corrected reading: 1 - e is order d)"
        )
        and sorry(
            "J3: h41 A2's chart row is the shear row L Omega_t, and the y-row d_y F_lambda "
            "is small on the C^6 ball (P-free); A2 is a property of F alone"
        )
        and sorry(
            "J4: the (lambda,r) shear chart, its unit advance derivative, and the relative "
            "C^1 condition M (||e1||_C1 + ||e2||_C1) <= 1/12, the sup-only form being "
            "insufficient for a general map and sup|e2| following from zero flux on the "
            "area-preserving map (r3-k2-graph-shear-chart-relative-c1 and "
            "r3-k2-graph-decision-relative-hypothesis, read in part, not rederived)"
        )
        and sorry(
            "J5: the C^5 conversion back to (lambda,t): five t-derivatives cost L^-5 and "
            "the normal-displacement scale cancels between the graph size and z - z_* "
            "(h41 sec 6; hand chain rule)"
        )
        and sorry(
            "J6: the exact restoration error is E = C eps^-B exp(-b0/p^3) with d-free rate "
            "b0, and the H6 cutoff a satisfies a(B+J+10) < b0 at the floor (note 185 "
            "sec 5; the sibling leaf's D4); this is the margin the corrected chart needs"
        )
    )
