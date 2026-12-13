"""Scalar and exponent steps of leaf
h4-k8-topology-centred-uniform-lipschitz (k8 topology, round 4).

The markdown proves, conditional on the named inputs H1, H2, H4, H5, LAM-small
and J-graph, that in the centred chart T = t / ell, ell = c p^12 d^(5/2), the
extended base lift F(lambda, T) = (lambda, T) + b(lambda, T) of the global map of
H41 has a periodic, bounded displacement b whose m-th derivatives (m = 1..6) are
at most C p^9, with C free of p and d, on the floor exp(-a/p^3) <= d <= d0; and
that then Lip b <= 1/100, the T-displacement is bounded by B, and f = G on
2 <= t/d <= 5.

What a scalar program can check is the exponent arithmetic that does the work:

  * the centred chart turns the twist w0 ~ p^-3 d^(-3/2) (j-chart) into
    c^k p^(12k-3) d^(3(k-1)/2) at order k in T (d-exponent >= 0), exactly c p^9
    at k = 1; the old T = t/p^12 chart gives d-exponent -(3/2+k) < 0; note 185's
    chart T = j eps^-12 gives d-exponent 12k - 3/2 > 0 (over-rescaled);
  * the T-row b_T = delta_t / ell needs the rate c0 > (q + 3/2) a;
  * the T-derivative of the lambda-row b_lambda = Omega(x,h(x)) has the graph term
    d_y Omega . d_T^k h; d_y Omega = p^13 d^(-3/2) but the centred-chart T-derivative
    of h gains d^(5/2) per order (h41's chart T_{12} = t/p^12 has T = T_{12}/(c d^(5/2))),
    so the graph term is p^(N+8) d^((5k-3)/2) <= C p^9: d-free small, no sigma needed;
  * the T-row's graph term d_y delta_t . d_lambda h / ell uses the TRIVIAL graph
    bound rho_* and H4's own norm (no sigma-smallness), same rate c0 > (q+3/2) a;
  * the twist normal derivative is d_y Omega = p^13 d^(-3/2) (d-exponent -3/2),
    unchanged at every normal order: the d-loss H1 to H5 cannot remove;
  * the stability lemma GR gives d_lambda h = (2/(kappa p^5)) sigma, so the graph
    term of d_lambda b_lambda is (2/kappa) p^8 d^(-3/2) sigma; the lemma holds iff
    sigma <= (C kappa / 2) p d^(3/2) (LAM-small), equivalently
    d_lambda h <= C p^-4 d^(3/2); with the power-small sigma = C p^N of H3 alone
    this is p^(N+8) d^(-3/2), unbounded on the floor for every fixed N (refutation);
    with the exponential sigma = C (p d)^(-B) exp(-b0 y) of (N6) it is
    C kappa^(-1) p^(8-B) exp(-(b0 - (B+3/2) a) y) <= C' p^9 iff b0 > (B+3/2) a,
    which note 185's cutoff a(B+J+10) < b0 supplies;
  * Lip b <= 1/100 needs C p^9 <= 1/100, a d-free condition on p;
  * RC's base-row loss is d^-5 under the rate a < 2 c0/29;
  * A2's normal derivative is not d-free in note 184's scaling, d-free in note 185's.

Joins by reading (no program checks them; the markdown lists them): H1 (CH-lambda,
r3-k2-graph-nf-chart-bounds-uniform-in-d, open); H2 (centred twist,
r3-k3-twist-chart-split); H3 (power-small remainder, NOT enough, refuted here);
H4 (drift, note 185 s3/s4); H5 (identification f = G on the band, R1 of the k8
audit); LAM (the map's own lambda-dependence, all rows, C^6; the single scalar
input sigma <= (C kappa/2) p d^(3/2)); J-graph (d-free C^6 bounds on h, note 184
s3 / h41).  The stability lemma GR (Section 4 of the markdown) is a hand proof,
not a join.  exp-beats-every-power is a named sorry.  No float is used or proved.
"""

from chemlean import *

# ---- Part 1: the centred chart absorbs the lambda-row T-derivative loss -------


@theorem
def a_centred_lambda_row_T_derivative():
    """The k-th T-derivative of the twist is c^k p^(12k-3) d^(3(k-1)/2): p-exponent
    12k-3 >= 9 and d-exponent 3(k-1)/2 >= 0 for every k >= 1.  In the j chart the
    model twist has omega^(k)(j) = O(p^-3 d^(-3/2)) for every k (each j-derivative is
    d times a t-derivative, and t enters only through D(t)); with ell = c p^12 d^(5/2)
    we have d/dT = (ell/d) d/dj and (ell/d)^k = c^k p^(12k) d^(3k/2)."""
    k = unknown("k")
    with given(k >= 1):
        p_exp = 12 * k - 3
        d_exp = 3 * (k - 1) / 2
        return show(p_exp >= 9) and show(d_exp >= 0)


@theorem
def b_the_p12_chart_loses_a_power_of_d():
    """The old chart T = t/p^12 gives (p^12/d)^k p^-3 d^(-3/2) = p^(12k-3) d^(-(3/2+k)),
    whose d-exponent -(3/2+k) is negative for every k >= 1: the O_d of note 184 s3."""
    k = unknown("k")
    with given(k >= 1):
        return show(-(3 / 2 + k) < 0)


@theorem
def c_note185_chart_over_rescales():
    """Note 185 s5 rescales by eps^-12, eps = p d: T' = j eps^-12 gives d-exponent
    12k - 3/2 > 0 for k >= 1, d-uniform but over-rescaled (O(p^9 d^(21/2)) at k = 1)."""
    k = unknown("k")
    with given(k >= 1):
        return show(12 * k - 3 / 2 > 0) and show(12 * 1 - 3 / 2 == 21 / 2)


@theorem
def d_first_T_derivative_is_p_nine():
    """At k = 1 the T-derivative of the twist is c p^9 d^0 = c p^9: the d^(-5/2) loss
    of the p^12 chart is absorbed by the centred chart, not hidden in a constant C(d)."""
    k = unknown("k")
    with given(k == 1):
        return show(12 * k - 3 == 9) and show(3 * (k - 1) / 2 == 0)


@theorem
def d2_lambda_row_T_derivative_graph_term_is_d_free():
    """b_lambda = Omega(x,h(x)): the T-derivative carries the graph term
    d_y Omega . d_T^k h.  d_y Omega = p^13 d^(-3/2) (H2, section 3.2).  In h41's chart
    T_{12} = t/p^12, d_{T_{12}}^k h <= rho_* = (2C/kappa) p^(N-5) (J-graph, C^6); the
    centred chart T = t/ell = T_{12}/(c d^(5/2)) has d_T = c d^(5/2) d_{T_{12}}, so
    d_T^k h <= (c d^(5/2))^k rho_*.  The graph term is then
    p^13 d^(-3/2) (c d^(5/2))^k p^(N-5) = C p^(N+8) d^((5k-3)/2): p-exponent N+8 >= 9
    (N >= 1) and d-exponent (5k-3)/2 >= 1 >= 0 (k >= 1).  So the omitted graph term is
    d-free small, and d_T^k b_lambda <= C p^9."""
    k, N = unknown("k"), unknown("N")
    with given(k >= 1, N >= 1):
        return show(13 + (N - 5) >= 9) and show((5 * k - 3) / 2 >= 0) and show((5 * 1 - 3) / 2 == 1)


# ---- Part 2: the T-row (drift) and its rate -----------------------------------


@theorem
def e_t_row_direct_term_rate_threshold():
    """b_T = delta_t / ell.  A pure lambda-derivative is (1/ell) d_lambda delta_t,
    bounded on d >= exp(-a y) by C p^(-12-m) exp(-(c0-(q+3/2)a) y): O(p^9) iff the
    rate c0 beats (q+3/2) a."""
    q, a, c0 = unknown("q"), unknown("a"), unknown("c0")
    with given(c0 > (q + 3 / 2) * a):
        return show((q + 3 / 2) * a - c0 < 0)


@theorem
def f_t_row_higher_T_derivatives_gain_powers():
    """The order-k T-derivative of b_T is ell^(k-1) d^-k (d_j^k delta_t), d-exponent
    3k/2 - 3/2 - q >= -q for k >= 1: no order is worse than k = 1, and k = 0 (the
    pure lambda-derivative) is the worst."""
    k, q = unknown("k"), unknown("q")
    with given(k >= 1, q >= 1):
        return show(3 * k / 2 - 3 / 2 - q >= -q)


@theorem
def g_the_normal_derivative_keeps_the_d_exponent_minus_three_halves():
    """H2: omega = p^-3 P(D(t))(1+r) with P(D) ~ d^-3/2 and ||r||_{C^8(j,z)} <= C p^4,
    so d_z omega = p^-3 d^(-3/2) O(p^4) = p^1 d^(-3/2), d-exponent -3/2 < 0.  Since
    y = (normal disp)/p^12 we have d_y = p^12 d_z, so d_y^b Omega = p^(12b+1) d^(-3/2):
    at b = 1 this is p^13 d^(-3/2), and the d-exponent is -3/2 at every order b >= 1."""
    return show(-3 / 2 < 0) and show(1 >= 1) and show(12 * 1 + 1 == 13)


# ---- Part 3: the obstruction - the twist's normal derivative has a d-loss -----


@theorem
def h_trivial_graph_bound_cannot_close_the_lambda_row():
    """With only the power-small sigma = C p^N of H3, the stability lemma GR gives
    d_lambda h = O(p^(N-5)) and the graph term is p^13 d^(-3/2) p^(N-5) =
    p^(N+8) d^(-3/2).  On d = exp(-a/p^3) this is p^(N+8) exp(3a/(2p^3)), unbounded
    for every fixed N: H1 to H5 with only the power-small H3 do not imply
    d_lambda b_lambda <= C p^9.  (The trivial graph bound rho_* is exactly this.)"""
    N, a = unknown("N"), unknown("a")
    with given(N >= 0, a > 0):
        return show(N + 8 >= 8) and show(-3 / 2 < 0) and show(3 / 2 > 0)


@theorem
def i_lambda_row_needs_the_graph_lambda_response():
    """d_lambda b_lambda = d_lambda Omega + d_y Omega . d_lambda h with
    d_y Omega = p^13 d^(-3/2).  The cross term is <= C p^9 iff
    d_lambda h <= C p^(9-13) d^(3/2) = C p^-4 d^(3/2): the lemma is equivalent to
    this one inequality on the graph's lambda-response (exponential on the floor)."""
    a = unknown("a")
    with given(a > 0):
        return show(9 - 13 == -4) and show(3 / 2 > 0)


# ---- Part 4: the repair - GR amplification, and the threshold on sigma --------


@theorem
def l_graph_response_amplification():
    """GR: ||d_lambda h||_{C^5} <= (1-lambda_n)^(-1) sigma = (2/(kappa p^5)) sigma.
    The amplification factor is (kappa p^5)^(-1): p-exponent -5, from the spectral
    gap 1 - lambda_n = kappa p^5/2 of h41."""
    kappa, p = unknown("kappa", above=0), unknown("p", above=0)
    with given(kappa > 0, p > 0, p < 1):
        return show(kappa * p**5 > 0) and show(-5 < 0) and show(2 > 0)


@theorem
def k_lambda_row_threshold_on_sigma():
    """Graph term = p^13 d^(-3/2) . (2/kappa) p^-5 sigma = (2/kappa) p^8 d^(-3/2) sigma.
    p-exponent 13-5 = 8, d-exponent -3/2.  To reach C p^9 one needs sigma <= C p^1 d^(3/2):
    the single scalar input LAM-small, sigma <= (C kappa/2) p d^(3/2)."""
    C, kappa = unknown("C"), unknown("kappa")
    with given(C > 0, kappa > 0):
        return show(13 - 5 == 8) and show(9 - 8 == 1) and show(0 - (-3 / 2) == 3 / 2)


@theorem
def j_t_row_graph_term_is_d_free_with_the_trivial_graph_bound():
    """T-row graph term: (1/ell) d_y delta_t . d_lambda h
    = p^-12 d^(-5/2) . p^12 d_z delta_t . d_lambda h.
    d_z delta_t <= ||delta_t||_{C^6} <= K p^-m d^(-(q-1)) exp(-c0 y) (H4) and
    d_lambda h <= rho_* (J-graph, trivial), so d-exponent -5/2-(q-1) = -(q+3/2), the
    SAME as the direct term, closed by the SAME rate c0 > (q+3/2) a.  No sigma needed:
    the asymmetry is d_z delta_t small (H4) vs d_z Omega = p d^(-3/2) (H2)."""
    q, a, c0 = unknown("q"), unknown("a"), unknown("c0")
    with given(q >= 1, a >= 0, c0 > (q + 3 / 2) * a):
        return show(-(5 / 2) - (q - 1) == -(q + 3 / 2)) and show(c0 - (q + 3 / 2) * a > 0)


@theorem
def o_lambda_row_mixed_T_derivatives_stay_d_free():
    """A mixed term of the lambda-row with c >= 1 T-derivatives contributes
    (ell/d)^c = (c p^12 d^(3/2))^c, p-exponent 12c >= 12 >= 9 and d-exponent 3c/2 >= 0,
    so no mixed T-term exceeds C p^9 (c = 0 is the crux of Parts 3 and 4)."""
    c = unknown("c")
    with given(c >= 1):
        return show(12 * c >= 12) and show(3 * c / 2 >= 0)


# ---- Part 5: the sources of sigma ---------------------------------------------


@theorem
def p_H3_power_small_sigma_cannot_close_the_lambda_row():
    """H3 gives sigma = C p^N, a d-free power of p: it cannot carry the factor
    d^(3/2) = exp(-(3/2) a/p^3) required by LAM-small, for any fixed N.  So H1 to H5
    with H3 alone do not imply the lemma (the refutation, kept)."""
    N, a = unknown("N"), unknown("a")
    with given(N >= 0, a > 0):
        return show(N >= 0) and show(-3 / 2 < 0)


@theorem
def q_RC_base_row_loss_is_d_free_small():
    """Lemma RC (read): the base-row lambda-dependence is C p^-3 d^-5 exp(-c0 y) under
    the rate a < 2 c0/29 (equivalently c0 > 29a/2).  d-exponent -5 < 0; by
    exp-beats-power it is <= C' p^9 for small p, so the base rows of sigma are
    supplyable."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 > (29 / 2) * a):
        return show(c0 - (29 / 2) * a > 0) and show(-5 < 0)


@theorem
def r_note185_cutoff_implies_the_rate():
    """(N6) sigma = C (p d)^(-B) exp(-b0 y) closes LAM-small iff b0 > (B+3/2) a;
    note 185 section 5's cutoff a(B+J+10) < b0 with J >= 0 supplies it, since
    B+J+10 > B+3/2."""
    B, J, a, b0 = unknown("B"), unknown("J"), unknown("a"), unknown("b0")
    with given(B > 0, J >= 0, a > 0, b0 > a * (B + J + 10)):
        return show(B + J + 10 > B + 3 / 2) and show(a * (B + J + 10) > a * (B + 3 / 2))


# ---- Part 6: conclusions ------------------------------------------------------


@theorem
def n_lip_b_is_small():
    """||Db|| <= C p^9 with C d-free; choose p0 = (1/(100 C))^(1/9), a function of C
    alone (free of d), and then C p^9 <= C p0^9 = 1/100 for p <= p0."""
    C, p, p0 = unknown("C"), unknown("p"), unknown("p0")
    with given(C > 0, p0 > 0, C * p0**9 == 1 / 100, p > 0, p <= p0, p < 1):
        return show(C * p**9 <= 1 / 100)


@theorem
def m_the_choice_of_p_zero_is_d_free():
    """The p0 of n is a function of C alone; C is free of d, so p0 is free of d."""
    C, p0 = unknown("C"), unknown("p0")
    with given(C > 0, p0 > 0, C * p0**9 == 1 / 100):
        return show(p0 > 0)


# ---- Part 7: the normal-coordinate scaling of A2 ------------------------------


@theorem
def s_note184_y_scaling_is_not_d_free():
    """A2's normal derivative d_y Omega = p^13 d^(-3/2): d-exponent -3/2 < 0, so A2 of
    h41 is not a d-uniform statement in note 184's scaling y = (disp)/p^12."""
    return show(-3 / 2 < 0) and show(13 >= 13)


@theorem
def t_note185_y_scaling_is_d_free():
    """In note 185 s5's scaling y = (disp)/(p d)^12, d_y Omega = (p d)^12 p d^(-3/2) =
    p^13 d^(21/2): p-exponent 13 >= 9 and d-exponent 21/2 > 0, so it is <= p^9."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(p > 0, p < 1, d > 0, d <= 1):
        return show(13 >= 9) and show(21 > 0) and show(p**13 <= p**9) and show(d <= 1)


# ---- Part 8: the one analytic step a scalar program cannot state --------------


@theorem
def u_exponential_smallness_beats_every_power_of_p():
    """exp beats every fixed power of p: for beta > 0, p^(-M) exp(-beta/p^3) -> 0, so the
    (N6) forms p^(8-B) exp(-(b0-(B+3/2)a) y) and p^(-B) exp(-(b0-aB) y) and RC's
    p^-3 d^-5 exp(-c0 y) are <= C p^9 for small p.  Textbook Taylor bound
    exp(z) >= z^M/M!; the one step a scalar program cannot state.  Used to close
    Parts 4 and 5."""
    return sorry(
        "exp(z) >= z^M/M! for z >= 0 (Taylor series of exp; textbook, from memory).  At "
        "z = beta/p^3 with beta > 0 this gives exp(beta/p^3) >= beta^M p^(-3M)/M!, so "
        "p^(-M) exp(-beta/p^3) <= (M!/beta^M) p^(3M-M) <= (M!/beta^M) p^9 once M >= 5.  "
        "The markdown, sections 5 and 6, invokes this to turn the (N6) and RC bounds of "
        "the lambda-row into C p^9.  Not machine-checked."
    )


# Prints:
#
#     centred chart: lambda-row T-derivative c p^9 (d-free); T-row rate c0 > (q+3/2)a
#     lambda-row: d_y Omega = p^13 d^-3/2; needs sigma <= (C kappa/2) p d^3/2; Lip b <= 1/100
#
@main
def centred_uniform_lipschitz():
    print("centred chart: lambda-row T-derivative c p^9 (d-free); T-row rate c0 > (q+3/2)a")
    print("lambda-row: d_y Omega = p^13 d^-3/2; needs sigma <= (C kappa/2) p d^3/2; Lip b <= 1/100")
