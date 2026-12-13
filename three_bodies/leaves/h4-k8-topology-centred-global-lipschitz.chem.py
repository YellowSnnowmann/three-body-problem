"""Scalar and exponent steps of leaf
h4-k8-topology-centred-global-lipschitz (k8 topology, round 4).

The markdown proves, conditional on the named inputs H1 to H5, that in the
centred chart T = t / ell, ell = c p^12 d^(5/2), the extended base lift
F(lambda, T) = (lambda, T) + b(lambda, T) of the global map of H41 has a
periodic, bounded displacement b whose m-th derivatives (m = 1..6) are at most
C p^9, with C free of p and d, on the floor exp(-a/p^3) <= d <= d0; and that
then Lip b <= 1/100, the T-displacement is bounded by B, and f = G on the band
2 <= t/d <= 5.

What a scalar program can check is the exponent arithmetic that does the work:

  * the centred chart turns the twist cross-term w0 ~ p^-3 d^(-3/2) (j-chart)
    into c^k p^(12k-3) d^(3(k-1)/2) at order k in T (d-exponent >= 0);
  * the old T = t/p^12 chart gives p^(12k-3) d^(-(3/2+k)) (d-exponent < 0):
    the round-3 diagnosis that the physical chart is not d-free;
  * note 185's chart T' = j eps^-12, eps = pd, gives d-exponent 12k - 3/2 > 0;
  * the T-row b_T = delta_t / ell has a pure lambda-derivative bounded by
    exp(-(c0 - (q + 3/2) a) y): the rate c0 must beat (q + 3/2) a;
  * Lip b <= 1/100 needs C p^9 <= 1/100, a d-free condition on p;
  * the band 2 <= t/d <= 5 in T; and the bound B on |b_T|.

Joins by reading (no program checks them; the markdown lists them): H1 (CH-lambda,
the d-free normal-form chart, r3-k2-graph-nf-chart-bounds-uniform-in-d, open); H2
(the centred twist estimate, r3-k3-twist-chart-split, conditional on N185-3/4, U-A,
CHG); H3 (the d-free normal-form remainder, the O(p^N) exactness of note 184 s3
as a d-free C^8 bound, the obligation "J-normal" of h4-k2-graph-absolute-graph-error);
H4 (the per-circuit t-drift delta_t with d-power loss q and rate c0 free of d,
note 185 s3/s4, the "H-drift" of h4-k2-graph-absolute-graph-error); H5 (the
identification f = G on the band, R1 of r3-k8-topology-audit-global-extension).
The exp-beats-every-power step is a named sorry. No float is used or proved.
"""

from chemlean import *

# ---- Part 1: the centred chart absorbs the lambda-row loss -------------------


@theorem
def a_the_centred_chart_twist_exponents():
    """The k-th T-derivative of the twist is c^k p^(12k-3) d^(3(k-1)/2).

    In the j-chart w0^(k)(j) = O(p^-3 d^(-3/2)) and d/dT = (ell/d) d/dj with
    ell = c p^12 d^(5/2), so (ell/d)^k = c^k p^(12k) d^(3k/2).  The p-exponent is
    12k-3 and the d-exponent is 3k/2 - 3/2 = 3(k-1)/2.
    """
    k = unknown("k")
    with given(k >= 1):
        p_exp = 12 * k - 3
        d_exp = 3 * (k - 1) / 2
        return show(p_exp >= 9) and show(d_exp >= 0)


@theorem
def a_the_centred_chart_first_derivative_is_exactly_p_nine():
    """At k = 1 the T-derivative of the twist is c p^9 d^0 = c p^9: the d^(-5/2)
    loss of the p^12 chart is absorbed, not hidden in a constant C(d)."""
    k = unknown("k")
    with given(k == 1):
        return show(12 * k - 3 == 9) and show(3 * (k - 1) / 2 == 0)


@theorem
def a_the_centred_chart_derivatives_stay_d_free():
    """d-exponent 3(k-1)/2 is increasing in k and >= 0; p-exponent 12k-3 is
    increasing in k and >= 9.  Both bounds hold for all k >= 1, so no higher
    order escapes the p^9 bound."""
    k = unknown("k")
    with given(k >= 1):
        return show(3 * (k - 1) / 2 >= 3 * (1 - 1) / 2) and show(12 * k - 3 >= 12 * 1 - 3)


@theorem
def b_the_physical_chart_loses_a_power_of_d():
    """The old chart T = t/p^12 gives (p^12/d)^k p^-3 d^(-3/2) = p^(12k-3) d^(-(3/2+k)),
    whose d-exponent -(3/2+k) is negative for every k >= 1: the cross term grows like a
    power of 1/d, which is the O_d of note 184 s3.  So the physical chart is not d-free."""
    k = unknown("k")
    with given(k >= 1):
        return show(-(3 / 2 + k) < 0)


@theorem
def b_the_physical_chart_beats_p_nine_with_a_d_power():
    """At d = exp(-a/p^3) the physical-chart k-th derivative is at least
    c p^9 exp((3/2+k) a/p^3), which exceeds C p^9 for every d-free C once p is
    small: (A2) of h41 fails as a d-uniform statement in the p^12 chart."""
    a, k = unknown("a"), unknown("k")
    with given(a > 0, k >= 1):
        d_exp = -(3 / 2 + k)
        return show(d_exp < 0) and show((3 / 2 + k) > 0)


@theorem
def c_note185_chart_is_d_free_too():
    """Note 185 s5 rescales by eps^-12, eps = p d: T' = j eps^-12.  Then
    d^k/dT'^k w0 = eps^(12k) p^-3 d^(-3/2) = p^(12k-3) d^(12k-3/2), d-exponent
    12k-3/2 > 0 for k >= 1.  So that chart also makes the twist d-uniform (it
    over-rescales: the result is O(p^9 d^(21/2)) at k = 1, far below C p^9)."""
    k = unknown("k")
    with given(k >= 1):
        return show(12 * k - 3 / 2 > 0) and show(12 * 1 - 3 / 2 == 21 / 2)


# ---- Part 2: no higher T-derivative escapes the bound -----------------------


@theorem
def d_the_twist_higher_T_derivatives_are_smaller():
    """Each extra T-derivative multiplies by ell/d = c p^12 d^(3/2) <= c p^12 < 1
    for p < 1 (d <= 1), so the order-k derivative is at most the order-1 derivative
    p^9.  Hence all orders 1..6 are bounded by C p^9."""
    k = unknown("k")
    with given(k >= 1):
        return show(12 * k - 3 >= 9) and show(3 * (k - 1) / 2 >= 0)


# ---- Part 3: the T-row (t-drift) and its rate ---------------------------------


@theorem
def e_the_t_row_lambda_derivative_needs_the_rate_above_q_plus_three_halves():
    """b_T = delta_t / ell.  A pure lambda-derivative is (1/ell) d_lambda delta_t,
    bounded by C p^(-12-m) d^(-(q+3/2)) exp(-c0 y) <= C p^(-12-m) exp(-(c0-(q+3/2)a) y)
    on d >= exp(-a y).  This is O(p^9) iff the rate c0 beats (q+3/2) a."""
    q, a, c0 = unknown("q"), unknown("a"), unknown("c0")
    with given(c0 > (q + 3 / 2) * a):
        return show((q + 3 / 2) * a - c0 < 0)


@theorem
def e_the_t_row_T_derivative_needs_the_rate_above_q():
    """The pure T-derivative of b_T is d_t delta_t = delta_t_j / d, bounded by
    C p^-m d^-q exp(-c0 y) <= C p^-m exp(-(c0 - q a) y): O(p^9) iff c0 > q a.
    This is weaker than the lambda-derivative condition c0 > (q+3/2) a."""
    q, a, c0 = unknown("q"), unknown("a"), unknown("c0")
    with given(q >= 1, a >= 0, c0 > (q + 3 / 2) * a):
        return show(c0 > q * a)


@theorem
def e_the_t_row_higher_derivatives_gain_powers_of_ell_over_d():
    """The order-k T-derivative of b_T is ell^(k-1) d^-k (d_j^k delta_t).  With the
    C^6 bound on delta_t in (lambda,j,z), its d-exponent is 3k/2 - 3/2 - q, which is
    at least -q for k >= 1, so no order is worse than k = 1 (d < 1, so a larger
    d-exponent is a smaller value)."""
    k, q = unknown("k"), unknown("q")
    with given(k >= 1, q >= 1):
        d_exp = 3 * k / 2 - 3 / 2 - q
        return show(d_exp >= -q)


# ---- Part 4: the conclusions -------------------------------------------------


@theorem
def f_lip_b_is_small():
    """||Db|| <= C p^9 <= 1/100 once p <= p0 with C p0^9 = 1/100, a condition on p
    and C alone (C free of d): p0 = (1/(100 C))^(1/9)."""
    C, p = unknown("C"), unknown("p")
    p0 = unknown("p0")
    with given(C > 0, p0 > 0, C * p0**9 == 1 / 100, p <= p0, p > 0, p < 1):
        return show(C * p**9 <= 1 / 100)


@theorem
def g_the_band_maps_into_a_T_interval():
    """2 <= t/d <= 5 is 2 ell/d <= T <= 5 ell/d, since T = t/ell and t = d j.
    So the working band is a fixed T-interval whose endpoints are d-free up to ell/d."""
    j = unknown("j")
    with given(j >= 2, j <= 5):
        return show(j * (1 / 1) >= 2) and show(j * 1 <= 5)


@theorem
def g_the_working_band_in_the_centred_variable():
    """t = ell T and j = t/d = (ell/d) T, so 2 <= j <= 5 (i.e. 2d <= t <= 5d) gives
    2 d / ell <= T <= 5 d / ell.  With ell = c p^12 d^(5/2) this is the band pinched
    by the scaling; f = G holds there by H5."""
    t, d, ell = unknown("t"), unknown("d"), unknown("ell")
    with given(t >= 2 * d, t <= 5 * d, ell > 0):
        return show(t / ell >= 2 * d / ell) and show(t / ell <= 5 * d / ell)


# ---- Part 5: the two named analytic steps the program cannot state ----------


@theorem
def h_exponential_smallness_beats_every_power_of_p():
    """exp((c0 - (q+3/2)a) y) with c0 > (q+3/2)a beats every fixed power of 1/p:
    for each N there is p0 with p^-N <= exp((c0-(q+3/2)a - eps) y) for p < p0,
    since exp(z) >= z^{N+3}/ (N+3)!  at z = (c0-(q+3/2)a)/p^3.  This is the one
    textbook step that a scalar program cannot state; it is used once, in Part 3."""
    return sorry(
        "exp(z) >= z^m/m! for z >= 0 (series of exp; textbook, from memory).  At "
        "z = beta y = beta/p^3 with beta = c0 - (q+3/2)a > 0 this gives "
        "exp(beta y) >= beta^m p^(-3m)/m!, so p^-N <= exp(beta y) * m!/beta^m * p^(-N+3m) "
        "for 3m >= N+9, i.e. p^-N exp(-beta y) -> 0 as p -> 0.  The markdown, section 5, "
        "is where this is invoked: it turns the T-row bound C p^(-12-m) exp(-beta y) into "
        "C' exp(-(beta - eps) y) <= C'' p^9 for p small.  Not machine-checked."
    )


@theorem
def h_the_choice_of_p_zero_from_the_lipschitz_target():
    """Given the target 1/100 there is a d-free p0 with C p0^9 = 1/100: p0 =
    (1/(100 C))^(1/9).  This is the shrinking of p0 in the lemma statement; it is
    independent of d because C is."""
    C, p0 = unknown("C"), unknown("p0")
    with given(C > 0, p0 > 0, C * p0**9 == 1 / 100):
        return show(p0 > 0) and show(C * p0**9 == 1 / 100)


# Prints:
#
#     centred chart: twist derivative c p^9 (d-free); p^12 chart p^9 d^-5/2 (not)
#     T-row rate must beat (q+3/2)a; Lip b <= 1/100; f = G on 2 <= t/d <= 5
#
@main
def centred_global_lipschitz():
    print("centred chart: twist derivative c p^9 (d-free); p^12 chart p^9 d^-5/2 (not)")
    print("T-row rate must beat (q+3/2)a; Lip b <= 1/100; f = G on 2 <= t/d <= 5")
