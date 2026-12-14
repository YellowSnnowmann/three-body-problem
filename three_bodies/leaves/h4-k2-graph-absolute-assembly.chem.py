"""Scalar steps of leaf h4-k2-graph-absolute-assembly (round 4, k2-graph).

The .md file assembles the shear chart from seven named inputs (the task's five,
with the graph split into existence and error and the density into C^0 and C^4).
This program checks the arithmetic of that assembly, not the inputs:

  * the chart slope, the preimage bound 0.251, the ends beyond 2, the image in U,
    and (H4) from |e1| <= 1/100;
  * the choice eps0 = eps_rho = e: N <= 1/420, delta <= eps_rho <= 1/150,
    C4(6)(2e) <= cH;
  * the C^1 total of Lemma C at kappa = 6, N = 1/420, delta = 1/150, zero flux;
  * the twist-free relative bound 0.037;
  * the old 17/2 ledger and the sharper return-comparison ledger: 7/2
    (twist-free), 19/2 (M^4), 103/2 (M^32), with the H6 cutoff;
  * the note 185 margin b0 - a(B+J+10) implies b0 > aB and b0 > a;
  * the lower-bound obstruction (L) is incompatible with zero flux.

Joins by reading, not checked here (see the .md file): the chart claims (a), (b)
and the formula for F; Lemma F and Lemma C of the decision leaf; the centred
chart identification; the fixed Herman threshold; and the analytic comparison
estimates. Textbook: mean value and intermediate value theorems, inverse function
theorem, Faa di Bruno, Stokes, the mean distance 1/4, exp beats a power.

Sorries: the seven inputs (GRAPH), (ERR), (TW), (DEN0), (DEN4), (FLUX), (C4F).
The graph input remains open: the sibling's lambda-independent graph class is
not invariant under a lambda-dependent comparison error. No float run is used.
All numbers are exact fractions.
"""

from chemlean import *

# ---------------------------------------------------------------- the chart, claims (a) and (b)


@theorem
def the_chart_slope_is_at_least_ten():
    """m >= 11 and 0 <= N <= 1/420 give m - N >= 11 - 1/420 = 4619/420 > 10."""
    m, n = unknown("m"), unknown("N")
    with given(m >= 11, n >= 0, n <= 1 / 420):
        return show(m - n >= 10)


@theorem
def the_preimage_of_the_strip_is_within_0_251():
    """|r| <= 2, |r(lambda, 7/2)| <= 51/100, and |r_j| >= 10 give
    (m - N) h <= 251/100, so h <= 251/1000."""
    h, mn, prod = unknown("h"), unknown("m minus N"), unknown("m minus N h")
    with given(h >= 0, mn >= 10, prod == mn * h, prod <= 251 / 100, prod >= 10 * h):
        return show(h <= 251 / 1000)


@theorem
def the_chart_ends_reach_beyond_two():
    """At |j - 7/2| = 2/5 the increase is at least 10 * 2/5 = 4, and the offset is
    at most 51/100, so both ends are beyond 2 in modulus with opposite signs."""
    mn, r0 = unknown("m minus N"), unknown("r0")
    with given(mn >= 10, r0 >= -51 / 100, r0 <= 51 / 100):
        return show(mn * (2 / 5) - r0 >= 2)


@theorem
def the_graph_maps_the_strip_into_the_chart():
    """h <= 251/1000 and |e2| <= N <= 1/420 give |j + e2 - 7/2| <= 5321/21000 < 2/5."""
    h, n = unknown("h"), unknown("N")
    with given(h <= 251 / 1000, n >= 0, n <= 1 / 420):
        return show(h + n < 2 / 5)


@theorem
def the_offset_hypothesis_is_automatic():
    """Choose n nearest to omega0(7/2) - gamma0. Then |r(lambda, 7/2)| <= 1/2 + sup|e1|
    <= 51/100, uniformly in d."""
    ne = unknown("sup|e1|")
    with given(ne >= 0, ne <= 1 / 100):
        return show(1 / 2 + ne <= 51 / 100)


# ---------------------------------------------------------------- the choice of eps0 and eps_rho


@theorem
def the_C5_bound_gives_N_at_most_one_420():
    """With the C^5 norm a sum over orders 0..5 of both components, N <= 2 eps0.
    eps0 <= 1/840 gives N <= 1/420."""
    e0, n = unknown("eps0"), unknown("N")
    with given(e0 >= 0, e0 <= 1 / 840, n >= 0, n <= 2 * e0):
        return show(n <= 1 / 420)


@theorem
def the_density_bound_gives_delta_at_most_one_150():
    """DEN4 includes C^0, so delta = sup(rho/rho_min-1) <= eps_rho <= 1/450 < 1/150."""
    er, delta = unknown("eps_rho"), unknown("delta")
    with given(er >= 0, er <= 1 / 450, delta >= 0, delta <= er):
        return show(delta <= 1 / 150)


@theorem
def the_epsilon_bound_closes():
    """e = cH/(4(1+C4)) gives C4 * (2e) = C4 cH/(2(1+C4)) <= cH, for C4 > 0."""
    c4, ch, e, q = unknown("C4"), unknown("cH"), unknown("e"), unknown("q")
    with given(
        c4 > 0,
        ch > 0,
        e > 0,
        e * (4 * (1 + c4)) == ch,
        q * 2 * (1 + c4) == c4 * ch,
    ):
        return show(q <= ch)


@theorem
def the_numeric_windows_are_consistent():
    """1/840 <= 1/100, 1/450 <= 1/100, 1/420 <= 1/100; 2/840 = 1/420; 3/450 = 1/150."""
    return (
        show(1 / 840 <= 1 / 100)
        and show(1 / 450 <= 1 / 100)
        and show(1 / 420 <= 1 / 100)
        and show(2 * (1 / 840) == 1 / 420)
        and show(3 * (1 / 450) == 1 / 150)
    )


# -------------------------------------------------------------- the C^1 total, Lemma C at kappa 6


@theorem
def the_C1_total_is_below_a_quarter_at_kappa_six():
    """The Lemma C chain with q <= 6.006, N <= 1/420, delta <= 1/150, phi_f = 0:

    X = qN <= 1001/60000, Y = q delta <= 1001/25000,
    ME <= (Y + 2.01 X)/2,
    C0 <= ME + 2N,
    PR <= ME/10.99 + X + N + 2.01 N/10.99,
    T  <= N (delta + 2.01 N) <= (1/420)(1/150 + 2.01/420),
    U  <= N PR <= PR/420,
    PL <= Y + 2.01 X + 2.01 N + T/10.99 + U,
    C0 + PR + PL <= 1/4.
    """
    x, y, n, delta, me, c0, pr, t, u, pl = (
        unknown(z) for z in ("X", "Y", "N", "delta", "ME", "C0", "PR", "T", "U", "PL")
    )
    with given(
        x >= 0,
        y >= 0,
        n >= 0,
        delta >= 0,
        x <= 1001 / 60000,
        y <= 1001 / 25000,
        n <= 1 / 420,
        delta <= 1 / 150,
        me >= 0,
        me <= (y + 201 / 100 * x) / 2,
        c0 >= 0,
        c0 <= me + 2 * n,
        pr >= 0,
        pr <= me * 100 / 1099 + x + n + 201 / 100 * n * 100 / 1099,
        t >= 0,
        t <= (1 / 420) * (1 / 150 + 201 / 100 / 420),
        u >= 0,
        u <= pr / 420,
        pl >= 0,
        pl <= y + 201 / 100 * x + 201 / 100 * n + t * 100 / 1099 + u,
    ):
        return show(c0 + pr + pl <= 1 / 4) and show(c0 + pr + pl <= 3 / 20)


@theorem
def the_zero_flux_relative_bound_is_below_37_1000():
    """For an exact map, Lemma F with N <= 1/420, delta <= 1/150 gives
    M sup|e2| <= (Y + 2.01 X)/2 <= 37/1000 < 1/12."""
    x, y, me = unknown("X"), unknown("Y"), unknown("ME")
    with given(
        x >= 0,
        y >= 0,
        x <= 1001 / 60000,
        y <= 1001 / 25000,
        me >= 0,
        me <= (y + 201 / 100 * x) / 2,
    ):
        return show(me <= 37 / 1000) and show(me < 1 / 12)


# ---------------------------------------------------------------- the exponent ledger


@theorem
def the_twist_power_thresholds():
    """The sharper comparison loss is 7/2. Adding k times the twist loss 3/2 gives
    7/2, 19/2, 103/2 for k=0,4,32. The old 17/2 ledger gives 17/2,29/2,113/2."""
    return (
        show(7 / 2 + 3 * 0 / 2 == 7 / 2)
        and show(7 / 2 + 3 * 4 / 2 == 19 / 2)
        and show(7 / 2 + 3 * 32 / 2 == 103 / 2)
        and show(17 / 2 + 3 * 0 / 2 == 17 / 2)
        and show(17 / 2 + 3 * 4 / 2 == 29 / 2)
        and show(17 / 2 + 3 * 32 / 2 == 113 / 2)
        and show(2 / 7 > 2 / 19)
        and show(2 / 19 > 2 / 103)
        and show(2 / 7 > 2 / 17)
        and show(2 / 19 > 2 / 29)
        and show(2 / 103 > 2 / 113)
    )


@theorem
def the_H6_cutoff_meets_the_sharper_thresholds():
    """a = c0/NH with NH >= 18 gives c0 > 7a/2 and c0 > 19a/2, hence also the
    older requirements c0 > 17a/2 and c0 > 29a/2."""
    c0, nh, a = unknown("c0"), unknown("NH"), unknown("a")
    with given(c0 > 0, nh >= 18, a * nh == c0):
        return (
            show(c0 - 7 / 2 * a > 0)
            and show(c0 - 19 / 2 * a > 0)
            and show(c0 - 17 / 2 * a > 0)
            and show(c0 - 29 / 2 * a > 0)
        )


@theorem
def the_note185_margin_implies_the_comparison_and_unit_rates():
    """If b0 > a(B+J+10), with B,J nonnegative, then b0 > aB and b0 > a."""
    b0, a, big_b, big_j = (unknown(z) for z in ("b0", "a", "B", "J"))
    with given(
        b0 > 0,
        a >= 0,
        big_b >= 0,
        big_j >= 0,
        b0 > a * (big_b + big_j + 10),
    ):
        return show(b0 > a * big_b) and show(b0 > a)


@theorem
def the_obstruction_exponent_is_nonnegative_above_two_fifths():
    """a >= 2 b0/5 gives (5/2) a - b0 >= 0, so exp((5/2)a - b0) >= 1."""
    a, b0 = unknown("a"), unknown("b0")
    with given(a >= 2 * b0 / 5):
        return show(5 / 2 * a - b0 >= 0)


@theorem
def the_obstruction_product_beats_the_flux_bound():
    """With w = m0 L p^-8 exp((5/2)a - b0) >= m0 L p^-8 > 37/1000, (L) and (M) give
    M sup|e2| > 37/1000, contradicting the zero-flux bound."""
    w, wx, prod = unknown("w"), unknown("wX"), unknown("prod")
    with given(w > 37 / 1000, wx >= w, prod >= wx):
        return show(prod > 37 / 1000)


# ---------------------------------------------------------------- the seven open inputs


@theorem
def the_c5_invariant_graph_exists_on_the_whole_range():
    return sorry(
        "GRAPH: the exact section return has a C^5 invariant graph z = h(lambda,t), invariant "
        "under the exact map, with the A1 to A6 constants free of d and p. Direct A2 is refuted "
        "in the T=t/p^12 chart. The sibling graph-transform now proposes a lambda-independent "
        "normal-form contraction, but its class is not invariant once e2 depends on lambda: "
        "n(h)(lambda,j) contains h(j-e2(lambda,j)) and is generally lambda-dependent. Its "
        "valuewise contraction and unspecified Neumann correction do not supply the exact C^5 "
        "graph. Remaining inputs: Theorem L/L2, CH-lambda, RC and the missing lambda-dependent "
        "graph-transform estimate. Existence is not refuted."
    )


@theorem
def the_graph_error_is_small_in_c5_absolutely():
    return sorry(
        "ERR: on the invariant graph, G(lambda,j) = (lambda + omega0(j) + e1, j + e2) with e in "
        "C^5, |e1| <= 1/100 as a real lift, ||e||_C5 <= eps0, and N <= 2 eps0, uniformly in d. "
        "Note 185 (6), read directly, gives the full C^8(j,z) comparison C eps^-B exp(-b0/p^3), "
        "conditional on P0 to P3/ND; aB < b0 gives ERR, and H6 uses a(B+J+10) < b0. The "
        "return-comparison sibling gives the sharper conditional bound C p^-6 d^-7/2 exp(-c0/p^3), "
        "so a < 2c0/7 suffices. These are exponential estimates. The identity e2 = delta t/d "
        "refutes a power-small t-drift argument, not every possible exponential-free proof."
    )


@theorem
def the_twist_ratio_is_at_most_six_uniformly_in_d():
    return sorry(
        "TW: M_tw <= 6 m and m >= 11, uniformly in d. The exact-twist-ratio sibling derives "
        "M_tw <= 64 B p^-3 d^-3/2 and M_tw/m <= 17/3 < 6 from the pole-free centred remainder. "
        "Its two remaining inputs are ND (the analytic normal-form data on a d-free tube) and "
        "ROWS (the explicit regular divided rows). The no-pole cancellation d/W_f <= 1/c is "
        "written there, but ND and ROWS are not proved."
    )


@theorem
def the_density_is_near_constant_uniformly_in_d():
    return sorry(
        "DEN0: G preserves rho dlambda^dj, min rho = 1, max rho <= 1 + delta, delta <= 1/150, "
        "uniformly in d. The invariant-density sibling derives the exact form and G^*mu = mu. "
        "Smallness is conditional on NFR (the d-free normal-form/section data) and S3 (ambient "
        "coefficients), and also needs the exact graph. The C^0 spread follows from DEN4 here; "
        "the scalar density spread alone is not used as a C^4 estimate."
    )


@theorem
def the_density_closeness_holds_in_c4():
    return sorry(
        "DEN4: ||rho/rho_min - 1||_C4 <= eps_rho, uniformly in d. This is the smallness part of "
        "the invariant-density sibling, conditional on NFR and S3. The quotient must be "
        "differentiated explicitly: derivatives of the variable rho_min occur, and a global "
        "minimum of a smooth family need not even be C^1. Thus the scalar spread delta does "
        "not bound the C^4 norm, and smooth rho alone does not make the quotient differentiable. "
        "The NFR estimate of eta must be carried through that quotient; completed bookkeeping "
        "is not supplied."
    )


@theorem
def the_flux_vanishes_on_every_circle_of_the_strip():
    return sorry(
        "FLUX: zero flux through every circle j = j0 with |j0 - 7/2| <= 251/1000. Supplied by the "
        "round-4 sibling h4-k2-graph-full-band-exactness (proved-conditional): the exact reduced "
        "return is exact on a domain containing every such circle, including the strip "
        "|r| <= 2 + 1/240, so the signed mu-flux is zero. Conditional on J7-graph (S4(EXCL)) and "
        "J-area."
    )


@theorem
def the_c4_norm_of_phi_is_free_of_the_twist():
    return sorry(
        "C4F: on |r| <= 2, ||phi||_C4 <= C4(6)(||e||_C5 + ||rho/rho_min - 1||_C4), with C4(6) the "
        "twist-free constant at kappa = 6. Supplied by the round-4 sibling "
        "h4-k2-graph-twist-free-c4 (conditional): with the pullback operators A = r_j^-1 d_j "
        "and B = d_l - (r_l/r_j) d_j it pins the lambda-derivatives of e2 to its j-derivatives "
        "through the differentiated Jacobian identity, so the twist M_tw never enters and the "
        "constant is C4(kappa), not C4 M_tw^4. Conditional on that leaf's joins J-area, J-flux, "
        "J-twist, J-small, J-range and the finite bookkeeping of its Lemmas 2 to 4."
    )


# Prints:
#
#     assembly conditional: 7 inputs; sharper ledgers checked; strict closure not reached
#
@main
def report():
    print("assembly conditional: 7 inputs; sharper ledgers checked; strict closure not reached")
