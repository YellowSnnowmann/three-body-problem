"""Scalar steps of leaf h4-k2-graph-chart-flux-assembly (k2-graph, flux route).

The .md file proves one implication and one obstruction. The setting is the exact
reduced return on the d-uniform invariant graph M, written in the shear chart as

    G(lambda,j) = (lambda + omega0(j) + e1, j + e2),   r = omega0 + e1 - n - gamma0,
    phi = F o Psi^-1,   Psi = (lambda,r),   F = omega0(j+e2) - omega0(j) + e1(G) - e1.

The five inputs are the leaves named by the task:

  (FLUX)  h4-k2-graph-flux-full-band       zero signed rho-flux through every chart
          circle of the full |r| <= 2 band,
  (AREA)  h4-k2-graph-area-density-d-uniform  G preserves rho dlambda^dj with
          delta <= 1/(25 kappa) and Delta = ||rho/rho_min - 1||_C4 <= C p^J', d-free,
  (ERR)   h4-k2-graph-absolute-error-c1    N <= 1/(60 kappa + 60) AND, read at PROOF
          level, N_5 = ||e||_C5 <= 1/(60 kappa + 60) too (its (CMP-q) is a C^5 bound),
  (C4F)   h4-k2-graph-twist-free-c4        ||phi||_C4 <= C4(kappa)(N_5 + Delta),
  (TW)    h4-k2-graph-exact-twist-ratio    kappa = M_tw/m <= 6, m >= 11.

They give claims (a)-(d) of the shear chart for every d in exp(-a/p^3) <= d <= d0.

This pass goes beyond the previous reduction in five ways, all requested by the
independent verdict.

1. The C^5 budget is supplied by the task's own leaf (ERR) = absolute-error-c1, read
   at PROOF level: its hypothesis (CMP-q) is a max-norm bound on ||e||_C5, and its step
   4 concludes the SUM bound N <= 1/420 and, at the same p1, the MAX bound
   ||e||_C5 <= 1/2520. The second repair round also separates the two norm conventions:
   (ERR)'s max norm and (C4F)'s recursive norm differ by the order constant 63, so
   (C4F)'s (H2) is met through the small-p budget, not through 1/420 <= 1/100.
2. (C4F)'s own hypotheses (H1)-(H6) are checked with the leaf's actual labels, and its
   real extra condition (H6) eps + ||eta||_C0 <= 1/2 is checked, not the wrong `< 1`.
   The orientation in (H4), det DG = +rho/rho(G), is declared J-orientation (true for
   the real symplectic Poincare map) and is NOT claimed to follow from (AREA) alone.
3. (AREA)'s Delta is used in its true d-free p-power form, so the joint C^4 budget
   C4(6)(N_5 + Delta) <= cH closes for small p instead of needing a fixed window. The
   vanishing form follows from (AREA)'s (1.1) ||eta||_C4 <= C p^J' and its section-8
   identity (J-Delta); (AREA)'s STATED (1.2) is only the fixed 1/(25 kappa) ratio.
4. Provenance is switched to the task's named leaves.
5. The obstruction is sharpened: not only does the C^1 norm fail to control the C^4
   chart norm, but the ratio ||phi||_C4/||e||_C1 is unbounded on the model family.

This program checks the arithmetic of the assembly and of the model, not the five
inputs and not the analysis. Requests checked:

  * the chart slope, the preimage bound 0.251, the ends beyond 2, the image in U, and
    the automatic offset;
  * the kappa = 6 windows 1/420 and 1/150, and the Lemma C products;
  * the exact C^1 total of Lemma C, in general kappa and at kappa = 6;
  * the zero-flux relative drift M sup|e2| <= 37/1000 < 1/12;
  * that (ERR) supplies the SUM bound N <= 1/420 and, at the same p1, the MAX bound
    ||e||_C5 <= 1/2520;
  * the norm conventions: N is the sum of the six sups (N_max <= N), and (C4F)'s
    recursive C^5 norm is at most 63 times (ERR)'s max norm, so (C4F)'s (H2) is met by
    shrinking p1 (max <= 1/6300) rather than by the bare 1/420 <= 1/100;
  * that the 1/840 is a max-norm small-p choice, distinct from the sum record 1/420;
  * that Delta <= C p^J' follows from (AREA)'s (1.1) ||eta||_C4 <= C p^J' by its
    section-8 identity, not from the stated fixed (1.2) (J-Delta);
  * that (C4F)'s hypothesis (H6) eps + ||eta||_C0 <= 1/2 holds;
  * the epsilon budget that puts the C^4 norm below the Herman threshold;
  * the model: det DG = 1, kappa = 1, N <= 1/120 (= the (ERR) threshold at kappa = 1),
    ||phi||_C1 <= 1/4 (claim (c) holds), ||phi||_C4 > 1/4 (claim (d) fails),
    ||e||_C5 > 1/4, ||phi||_C4 > 100 ||e||_C1, and ||phi||_C4 > 100000 ||e||_C1 at a
    higher frequency (ratio unbounded);
  * that no displayed bound carries M_tw or d.

Joins by reading, not checked here (see the .md file): the chart algebra of
r3-k2-graph-shear-chart-relative-c1 (claims (a), (b)); Lemma F and Lemma C of
r3-k2-graph-decision-relative-hypothesis (with their LARGEST-of-six N convention);
the abstract theorem of h4-k2-graph-twist-free-c4 (with its RECURSIVE C^k norm);
the note that h4-k2-graph-absolute-error-c1's proof yields the sum N <= 1/420 and the
max ||e||_C5 <= 1/2520 (J-ERR); the relation ||f||_Ck^rec <= (2^{k+1}-1)||f||_Ck^max
(J-norms); the orientation det DG = +rho/rho(G) of the real symplectic Poincare map
(J-orientation); the derivation of Delta <= C p^J' from (AREA)'s (1.1) by its
section-8 identity (J-Delta); the model's flux integral (mean of sin and of
sin*cos over a period is 0) and the formula phi = M a psi(lambda+r+c); and textbook
mean value, intermediate value, inverse function theorem, Stokes, "exp beats every
fixed power", and K^4/(1+K) -> infinity.

Sorries: the five inputs above. The graph M and its error e are taken as given (the
route task says to take them so); their existence is a separate obligation. No float
run is used as proof. All numbers are exact fractions.
"""

from chemlean import *

# ---------------------------------------------------------------- the chart, claims (a) and (b)


@theorem
def the_chart_slope_is_at_least_ten():
    """m >= 11 and 0 <= N <= 1/420 give m - N >= 11 - 1/420 = 4619/420 > 10.
    The bound uses only kappa <= 6's worst-case N; the general (ERR) bound
    N <= 1/(60 kappa + 60) <= 1/120 for kappa >= 1 also gives m - N > 10."""
    m, n = unknown("m"), unknown("N")
    with given(m >= 11, n >= 0, n <= 1 / 100):
        return show(m - n >= 10)


@theorem
def the_preimage_of_the_strip_is_within_0_251():
    """|r| <= 2, |r(lambda, 7/2)| <= 51/100, and |r_j| >= 10 give (m - N) h <= 251/100,
    so h <= 251/1000."""
    h, mn, prod = unknown("h"), unknown("m minus N"), unknown("m minus N h")
    with given(h >= 0, mn >= 10, prod == mn * h, prod <= 251 / 100, prod >= 10 * h):
        return show(h <= 251 / 1000)


@theorem
def the_chart_ends_reach_beyond_two():
    """At |j - 7/2| = 2/5 the increase is at least 10 * 2/5 = 4; the offset is at most
    51/100, so both ends are beyond 2 in modulus with opposite signs."""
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


# ---------------------------------------------------------------- the kappa = 6 specialization


@theorem
def the_kappa_six_windows():
    """kappa <= 6 sends 1/(60 kappa + 60) to at worst 1/420 and 1/(25 kappa) to at
    worst 1/150. The product constants are q <= (1001/1000) kappa."""
    return (
        show(60 * 6 + 60 == 420)
        and show(25 * 6 == 150)
        and show(1 / 420 <= 1 / 100)
        and show(1 / 150 <= 1 / 25)
        and show(1001 / 1000 * 6 == 6006 / 1000)
    )


@theorem
def the_products_are_small():
    """q <= (1001/1000) kappa, kappa >= 1, N (60 kappa + 60) <= 1, 25 kappa delta <= 1:
    q N <= 1001/60000, q delta <= 1001/25000, N <= 1/120, delta <= 1/25."""
    q, kap, n, delta = (unknown(x) for x in ("q", "kappa", "N", "delta"))
    with given(
        kap >= 1,
        q >= 0,
        n >= 0,
        delta >= 0,
        q <= 1001 / 1000 * kap,
        n * (60 * kap + 60) <= 1,
        25 * kap * delta <= 1,
    ):
        return (
            show(q * n <= 1001 / 60000)
            and show(q * delta <= 1001 / 25000)
            and show(n <= 1 / 120)
            and show(delta <= 1 / 25)
        )


@theorem
def q_is_at_most_a_thousandth_above_kappa():
    """q = M_tw / (m - N) with M_tw <= kappa m, m >= 11, 0 <= N <= 1/100:
    q <= (1001/1000) kappa, because 1001 N <= m. This is the only place M_tw enters,
    and it enters only through kappa."""
    q, kap, small, n, big = (unknown(x) for x in ("q", "kappa", "m", "N", "M"))
    with given(
        kap >= 1,
        small >= 11,
        n >= 0,
        n <= 1 / 100,
        big <= kap * small,
        q >= 0,
        q * (small - n) == big,
    ):
        return show(q * (small - n) <= 1001 / 1000 * kap * (small - n)) and show(small - n > 0)


@theorem
def q_times_m_minus_n_bound_gives_q_bound():
    """From q (m - N) <= c (m - N) and m - N > 0: q <= c."""
    q, c, g = unknown("q"), unknown("c"), unknown("m minus N")
    with given(g > 0, q * g <= c * g):
        return show(q <= c)


# ---------------------------------------------------------------- the C^1 total, Lemma C


@theorem
def the_c1_total_is_below_a_quarter():
    """X = q N, Y = q delta, phi_f = M_tw |Fl| / rho_min (0 for a zero-flux map).
    Pointwise (Lemma C of the decision leaf):
      M_tw E <= 2 phi_f + (Y + 2.01 X)/2,
      |phi|    <= M_tw E + 2 N,
      |phi_r|  <= M_tw E/10.99 + X + N + 2.01 N/10.99,
      |phi_l|  <= Y + 2.01 X + 2.01 N + N (delta + 2.01 N)/10.99 + N |phi_r|.
    With X <= 1001/60000, Y <= 1001/25000, N <= 1/120, delta <= 1/25, phi_f <= 1/40 the
    sum is <= 1/4. This is the general-kappa Lemma C; it needs no value of M_tw."""
    x, y, n, delta, pf, me, c0, pr, pl = (
        unknown(z) for z in ("X", "Y", "N", "delta", "phi_f", "ME", "C0", "PR", "PL")
    )
    with given(
        x >= 0,
        y >= 0,
        n >= 0,
        delta >= 0,
        pf >= 0,
        x <= 1001 / 60000,
        y <= 1001 / 25000,
        n <= 1 / 120,
        delta <= 1 / 25,
        pf <= 1 / 40,
        me <= 2 * pf + (y + 201 / 100 * x) / 2,
        c0 <= me + 2 * n,
        pr >= 0,
        pr <= me * 100 / 1099 + x + n + 201 / 100 * n * 100 / 1099,
        pl
        <= y
        + 201 / 100 * x
        + 201 / 100 * n
        + (1 / 120) * (1 / 25 + 201 / 100 / 120) * 100 / 1099
        + pr / 120,
    ):
        return show(c0 + pr + pl <= 1 / 4)


@theorem
def the_c1_total_at_kappa_six_is_below_three_twentieths():
    """At kappa = 6 the windows tighten to N <= 1/420, delta <= 1/150 and phi_f = 0.
    The same Lemma C chain then gives <= 3/20 < 1/4. This is the sharper bookkeeping the
    tighter input allows; the implication needs only the <= 1/4 of the general case."""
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
        return show(c0 + pr + pl <= 3 / 20) and show(c0 + pr + pl <= 1 / 4)


@theorem
def the_zero_flux_relative_bound_is_below_37_1000():
    """For a zero-flux map (Fl = 0), Lemma F gives M_tw sup|e2| <= (Y + 2.01 X)/2
    <= 37/1000 < 1/12. The relative hypothesis is a consequence, not an input."""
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


# ---------------------------------------------------------- the C^4 claim (d), and the interface


@theorem
def the_c4_bound_subsumes_the_c1_bound():
    """The recursive C^4 norm dominates the C^1 norm, so ||phi||_C1 <= ||phi||_C4. With
    ||phi||_C4 <= cH and cH <= 1/4, claim (c) holds: (d) implies (c). Then the Lemma F /
    Lemma C chain is only needed for a (c) that does not come with (d)."""
    p1, p4, ch = unknown("||phi||_C1"), unknown("||phi||_C4"), unknown("cH")
    with given(p1 >= 0, p1 <= p4, p4 <= ch, ch <= 1 / 4):
        return show(p1 <= 1 / 4)


@theorem
def the_error_leaf_supplies_both_norms():
    """The task's (ERR) leaf h4-k2-graph-absolute-error-c1 bounds the SUM N of the six
    sups by 6 b, where b = ||e||_C5^max is its max-over-orders norm; its step 4 chooses
    one p1 so that 6 b <= 1/420. Then N <= 1/420 and b <= 1/2520, both from the same
    hypothesis. So (ERR) supplies the C^1 chart input and the C^5 budget at once, and no
    sixth leaf is needed for (d). The pair (N, b) is not (1/420, 1/420): the factor 6 sits
    in the choice of p1, and b is six times smaller."""
    n, b = unknown("N"), unknown("b")
    with given(n >= 0, b >= 0, n <= 6 * b, 6 * b <= 1 / 420):
        return (
            show(n <= 1 / 420) and show(b <= 1 / 2520) and show(b <= 1 / 420) and show(n <= 1 / 100)
        )


@theorem
def the_norm_conventions_meet_the_c4f_threshold():
    """(ERR) uses the max-over-orders C^5 norm; (C4F) uses the RECURSIVE norm
    ||f||_Ck^rec = sup|f| + sum_i ||d_i f||_{C(k-1)}^rec. At k = 5 the expansion has
    1 + 2 + 4 + 8 + 16 + 32 = 2^6 - 1 = 63 terms, each a sup of a derivative of order at
    most five, so ||f||_C5^rec <= 63 ||f||_C5^max. The bare (ERR) record 1/2520 gives only
    63/2520 = 1/40 > 1/100, so at a fixed threshold the max bound does NOT transfer. It
    transfers asymptotically: if the max bound is <= 1/6300 then the recursive norm is
    <= 63/6300 = 1/100. (ERR)'s bound is exponential in p, so such a smaller p1 exists."""
    mx, b = unknown("max"), unknown("b")
    with given(mx >= 0, b >= 0, mx <= b, b <= 1 / 6300):
        return (
            show(63 * mx <= 1 / 100)
            and show(1 + 2 + 4 + 8 + 16 + 32 == 63)
            and show(63 * (1 / 2520) == 1 / 40)
            and show(1 / 40 > 1 / 100)
        )


@theorem
def the_max_norm_is_at_most_the_sum_norm():
    """The assembly's N is the SUM of the six sups (the convention of (ERR) and of the
    section-7 model); Lemma F and Lemma C of the decision leaf use the LARGEST of the six.
    Each term is nonnegative, so the largest is at most the sum: every bound on N is a
    bound on the largest, and the sum is the quantity in N <= 6 ||e||_C5^max."""
    a1, a2, a3, a4, a5, a6, s = (unknown(z) for z in ("a1", "a2", "a3", "a4", "a5", "a6", "s"))
    with given(
        a1 >= 0,
        a2 >= 0,
        a3 >= 0,
        a4 >= 0,
        a5 >= 0,
        a6 >= 0,
        s == a1 + a2 + a3 + a4 + a5 + a6,
    ):
        return (
            show(a1 <= s)
            and show(a2 <= s)
            and show(a3 <= s)
            and show(a4 <= s)
            and show(a5 <= s)
            and show(a6 <= s)
        )


@theorem
def the_sum_norm_needs_the_sharper_c5_choice():
    """The (ERR) record 1/420 is a SUM bound and already contains the factor 6 (its p1
    makes 6 b <= 1/420). Six times that record would be 1/70 > 1/100, which does NOT meet
    the (a),(b) threshold; the alternative route "max C^5 <= eps0 => sum N <= 6 eps0" is
    valid only for eps0 <= 1/840, where 6/840 = 1/140 <= 1/100. So 1/420 and 1/840 are
    different objects, not a typo."""
    return (
        show(6 / 420 == 1 / 70)
        and show(1 / 70 > 1 / 100)
        and show(6 / 840 == 1 / 140)
        and show(1 / 140 <= 1 / 100)
    )


@theorem
def the_delta_norm_vanishes_with_eta():
    """(AREA)'s STATED (1.2) has only the fixed ratio bound 1/(25 kappa). The d-free
    Delta <= C p^J' that section 6 uses follows from its (1.1) ||eta||_C4 <= C p^J' and
    the section-8 identity rho/rho_min - 1 = (eta + m)/(1 - m), 0 <= m = -min eta <=
    eta_0 <= eta_4: |Delta| <= 2 (eta_4 + eta_0) <= 4 eta_4 <= 4 C p^J', using
    1/(1 - m) <= 2 for eta_0 <= 1/2. This step is the leaf's section 8, not its (1.2)."""
    eta0, eta4, c = unknown("eta0"), unknown("eta4"), unknown("Cq")
    with given(eta0 >= 0, eta4 >= 0, c >= 0, eta0 <= eta4, eta4 <= c, c <= 1 / 2):
        return show(2 * (eta4 + eta0) <= 4 * c) and show((1 - eta0) * 2 >= 1)


@theorem
def the_h6_near_constant_density_holds():
    """(C4F)'s real extra condition (H6) is eps + ||eta||_C0 <= 1/2, not `< 1`. Here eps
    is (C4F)'s RECURSIVE C^5 norm of e, and both eps <= 1/840 and ||eta||_C0 <= 1/450 are
    small-p choices (the recursive norm is <= 63 times the max norm, which is exponential
    in p; ||eta||_C0 <= Delta -> 0 by (AREA)). The sum is <= 1/840 + 1/450 < 1/2, with a
    large margin. The numbers are choices, not records."""
    e0, eta0 = unknown("eps"), unknown("eta0")
    with given(e0 >= 0, e0 <= 1 / 840, eta0 >= 0, eta0 <= 1 / 450):
        return show(e0 + eta0 <= 1 / 2)


@theorem
def the_c5_budget_supplies_the_c1_chart_input():
    """If the MAX C^5 norm satisfies eps0 <= 1/840, then the SUM N of the six sups is at
    most 6 eps0 <= 1/140, which is all claims (a) and (b) need. The 1/840 is a small-p
    choice for this alternative route (6/840 <= 1/100); it is not the sum record 1/420.
    The direct route is (ERR)'s N <= 1/420, which needs no norm conversion."""
    n, e0 = unknown("N"), unknown("eps0")
    with given(n >= 0, n <= 6 * e0, e0 > 0, e0 <= 1 / 840):
        return show(n <= 1 / 100)


@theorem
def the_epsilon_budget_closes():
    """Take eps0 = eps_rho = e with e = cH/(4(1 + C4)). Then
    C4 (eps0 + eps_rho) = 2 C4 e = C4 cH/(2(1 + C4)) <= cH, for C4 > 0, cH > 0.
    The choice is free of d and p, and both inputs are p-power small, so it is met for
    small p."""
    c4, ch, e, q = unknown("C4"), unknown("cH"), unknown("e"), unknown("q")
    with given(
        c4 > 0,
        ch > 0,
        e > 0,
        e * (4 * (1 + c4)) == ch,
        q == 2 * e * c4,
    ):
        return show(q <= ch) and show(q < ch)


@theorem
def the_c4_norm_is_below_the_herman_threshold():
    """If ||phi||_C4 <= C4 (N_5 + Delta) and C4 (N_5 + Delta) <= cH with cH <= 1/4,
    then ||phi||_C4 <= 1/4. This is claim (d) as Herman consumes it, with no M_tw."""
    phi4, b, ch = unknown("phi4"), unknown("C4 N5 plus Delta"), unknown("cH")
    with given(phi4 >= 0, phi4 <= b, b <= ch, ch <= 1 / 4):
        return show(phi4 <= 1 / 4)


@theorem
def the_thresholds_are_free_of_d():
    """The displayed thresholds 1/420, 1/150, 1/4 and the product windows 1001/60000,
    1001/25000 are fixed rationals: they contain neither d nor M_tw. The flux is exactly
    zero, so phi_f = M_tw |Fl| / rho_min = 0 for every d."""
    fl = unknown("Fl")
    with given(fl == 0):
        return (
            show(fl == 0)
            and show(1 / 420 > 0)
            and show(1 / 150 > 0)
            and show(1001 / 60000 < 1)
            and show(1001 / 25000 < 1)
        )


# ---------------------------------------------------------------- the precise obstruction
#
# The high-regularity family. On the annulus S^1 x R put, with M = 11, a frequency
# K = 2 pi N > 6, psi(x) = sin(K x), and any a > 0,
#
#     omega0(j) = M j,   e1(lambda) = M a psi(lambda),   e2(lambda) = a psi(lambda),
#     G(lambda,j) = (lambda + omega0(j) + e1(lambda), j + e2(lambda)).
#
# sup|psi| = 1, sup|psi'| = K, sup|psi''''| = K^4, sup|psi^(5)| = K^5. Then det DG = 1
# exactly, the density is 1, the signed flux is zero, kappa = M_tw/m = 1, and
#
#     N = ||e||_C1 = (M+1) a (1+K),        ||e||_C5 >= (M+1) a (1+K^5),
#     ||phi||_C4 >= M a K^4,   ||phi||_C4 / ||e||_C1 = M K^4 / ((M+1)(1+K)).
#
# Here N is the SUM of the six sups, as in (ERR); ||e||_C5 is (C4F)'s RECURSIVE norm,
# which is at least the displayed term (the order-0 and order-5 sup terms).
#
# The checked instances fix a = 1/11520 (so N <= 1/120, the (ERR) threshold at kappa = 1):
# at K = 2 pi in (6,7), ||phi||_C4 > 1/4 and ||e||_C5 > 1/4. The normalisation
# a = 1/(420(M+1)(1+K)) makes N exactly 1/420 (the kappa = 6 record). Raising K raises the
# ratio M K^4/((M+1)(1+K)) without bound (checked at K in (100,101): > 100000).


@theorem
def the_model_is_area_preserving():
    """DG = [[1 + e1_l, M], [e2_l, 1]] with e1_l = M a psi', e2_j = 0, e1_j = 0,
    e2_l = a psi': det DG = (1 + M a psi') - M a psi' = 1. The model preserves
    dlambda^dj with rho = 1, so Delta = 0 and delta = 0."""
    m, a, k, e1l, e2j, e1j, e2l = (unknown(x) for x in ("M", "a", "K", "e1l", "e2j", "e1j", "e2l"))
    with given(
        m == 11,
        a > 0,
        k > 6,
        k < 7,
        e1l == m * a * k,
        e2j == 0,
        e1j == 0,
        e2l == a * k,
    ):
        return show((1 + e1l) * (1 + e2j) - (m + e1j) * e2l == 1)


@theorem
def the_model_has_kappa_one():
    """omega0 = M j has omega0' = M and omega0^(k) = 0 for k >= 2, so m = M_tw = M and
    kappa = M_tw/m = 1 <= 6, m = 11 >= 11."""
    m, mt, kap = unknown("M"), unknown("M_tw"), unknown("kappa")
    with given(m == 11, mt == m, kap * m == mt):
        return show(kap == 1) and show(kap <= 6) and show(m >= 11)


@theorem
def the_model_c1_error_is_below_the_chart_threshold():
    """||e||_C1 = (M+1) a (1+K) with M = 11, a = 1/11520, K = 2 pi < 7:
    (1+K)/960 < 1/120 = 1/(60 kappa + 60) at kappa = 1. The model meets the STATED
    smallness of (ERR) at its own kappa = 1; the normalisation a = 1/(420(M+1)(1+K))
    makes N exactly 1/420 = 1/(60 kappa + 60) at kappa = 6."""
    m, a, k = unknown("M"), unknown("a"), unknown("K")
    with given(m == 11, a == 1 / 11520, k > 6, k < 7):
        return show((m + 1) * a * (1 + k) <= 1 / 120)


@theorem
def the_model_c1_chart_error_is_below_a_quarter():
    """phi(lam,r) = M a psi(lam + r + n + gamma0), so ||phi||_C1 = M a (1 + 2 K).
    With M = 11, a = 1/11520, K = 2 pi < 7: 11 * 15/11520 = 165/11520 < 1/4. Claim (c)
    holds for the model, so the model separates (c) from (d)."""
    m, a, k = unknown("M"), unknown("a"), unknown("K")
    with given(m == 11, a == 1 / 11520, k > 6, k < 7):
        return show(m * a * (1 + 2 * k) <= 1 / 4)


@theorem
def the_model_c4_chart_error_is_above_a_quarter():
    """The recursive C^4 norm has ||phi||_C4 >= sup|d_r^4 phi| = M a K^4. With M = 11,
    a = 1/11520, K = 2 pi > 6: 11 K^4 / 11520 > 11 * 1296 / 11520 = 99/80 > 1/4. Claim (d)
    fails for this map although (FLUX), (AREA), the stated (ERR) and (TW) hold."""
    m, a, k = unknown("M"), unknown("a"), unknown("K")
    with given(m == 11, a == 1 / 11520, k > 6, k < 7):
        return show(m * a * k**4 > 1 / 4)


@theorem
def the_model_c5_error_norm_is_above_a_quarter():
    """The RECURSIVE C^5 norm has ||e||_C5 >= (M+1) a (1 + K^5) (the order-0 and order-5
    terms), which is > (1 + 7776)/960 > 1/4, while ||e||_C1 <= 1/120. The C^5 norm is not
    controlled by the C^1 norm: it is the quantity (d) needs, and here it is large, so the
    model does NOT meet (C4F)'s hypothesis ||e||_C5 <= 1/100."""
    m, a, k = unknown("M"), unknown("a"), unknown("K")
    with given(m == 11, a == 1 / 11520, k > 6, k < 7):
        return show((m + 1) * a * (1 + k**5) > 1 / 4)


@theorem
def the_c1_norm_does_not_control_the_c4_chart_norm():
    """||phi||_C4 / ||e||_C1 >= M a K^4 / ((M+1) a (1+K)) = (11/12) K^4/(1+K), which
    exceeds 100 already at K = 6: 11*1296/(12*7) = 1188/7 > 100. So there is no
    d-free constant C with ||phi||_C4 <= C ||e||_C1 on this class, even though every
    member has a bounded kappa, constant density and zero flux."""
    m, k = unknown("M"), unknown("K")
    with given(m == 11, k > 6, k < 7):
        return show(m * k**4 > 100 * (m + 1) * (1 + k))


@theorem
def the_sharpened_ratio_is_unbounded_on_the_family():
    """At the higher frequency K = 2 pi N in (100,101) the SAME family has
    M K^4 > 100000 (M+1)(1+K), i.e. ||phi||_C4 > 100000 ||e||_C1. So the ratio is not
    bounded by any fixed number: no constant C(kappa, N) works, and the C^1 norm of the
    error carries no information about the C^4 chart norm at all."""
    m, k = unknown("M"), unknown("K")
    with given(m == 11, k > 100, k < 101):
        return show(m * k**4 > 100000 * (m + 1) * (1 + k))


@theorem
def the_normalised_model_c4_error_is_above_a_quarter():
    """At the normalisation a = 1/(420(M+1)(1+K)) (so N = 1/420 exactly), ||phi||_C4 >=
    M a K^4 = M K^4/(420(M+1)(1+K)), which exceeds 1/4 iff M K^4 > (1/4)*420*(M+1)(1+K);
    at M = 11, K in (6,7): 14256 > 10080."""
    m, k = unknown("M"), unknown("K")
    with given(m == 11, k > 6, k < 7):
        return show(m * k**4 > (1 / 4) * 420 * (m + 1) * (1 + k))


@theorem
def the_normalised_model_c5_error_is_above_a_quarter():
    """At the same normalisation, the recursive ||e||_C5 >= (1+K^5)/(420(1+K)), above 1/4
    iff 1+K^5 > 105(1+K); at K in (6,7): 1+6^5 = 7777 > 105*8 = 840. So even the member
    with N = 1/420 (the kappa = 6 record) has ||e||_C5 > 1/4: (C4F)'s hypothesis fails."""
    k = unknown("K")
    with given(k > 6, k < 7):
        return show(1 + k**5 > 105 * (1 + k))


# ---------------------------------------------------------------- the five named inputs


@theorem
def the_flux_vanishes_on_the_full_strip():
    return sorry(
        "FLUX: zero signed rho-flux through every circle j = j0 with |j0 - 7/2| <= 251/1000, "
        "i.e. every circle meeting the full |r| <= 2 band, not only |r| <= 3/2. Supplied by "
        "h4-k2-graph-flux-full-band (proved-conditional): the flux is the period of the CLOSED "
        "one-form theta - G^*theta, so it is the same on every circle of the band; the strip "
        "circle j = 7/2 has zero flux by the exactness theorem on |r| <= 3/2. Conditional on "
        "its J-graph (S4(EXCL)) and its h42 exactness reads. Not proved here."
    )


@theorem
def the_area_density_is_d_uniform():
    return sorry(
        "AREA: G preserves rho dlambda^dj with min rho = 1, delta <= 1/(25 kappa), and "
        "Delta = ||rho/rho_min - 1||_C4 <= C p^J' (a d-free positive power, hence -> 0). "
        "Supplied by h4-k2-graph-area-density-d-uniform (reduced): the exact restricted form "
        "and G^*mu = mu are proved; the d-free C^4 smallness of eta is reduced to a graph input "
        "(ROWS) and a section input (Lemma P, the averaged Hamiltonian's lambda-flatness). The "
        "vanishing Delta is the leaf's (1.1) plus its section-8 identity (J-Delta); its STATED "
        "(1.2) is only the fixed 1/(25 kappa) ratio. The C^4 ratio must be differentiated "
        "explicitly; the scalar spread delta does not bound it. Orientation (the + sign of "
        "det DG) is NOT part of this input: it is J-orientation. Not proved here."
    )


@theorem
def the_graph_error_is_absolutely_small():
    return sorry(
        "ERR: on the invariant graph, the SUM N of the six sups is <= 1/(60 kappa + 60), and "
        "the MAX C^5 norm ||e||_C5^max is <= 1/2520, for small p. "
        "Supplied by h4-k2-graph-absolute-error-c1 (proved-conditional): from the "
        "C^5 comparison (CMP-q) and the floor d >= exp(-a/p^3), its step 4 gives the sum "
        "N <= 6 ||e||_C5^max <= 1/420 and, at the same p1, ||e||_C5^max <= 1/2520. The "
        "recursive C^5 norm (C4F)'s (H2) uses is at most 63 times the max norm, so p1 is "
        "shrunk to give <= 1/100; (H2) thus holds for small p, not at a fixed threshold. "
        "The C^1 norm alone does not supply it - the section-7 model below shows so. "
        "Not proved here."
    )


@theorem
def the_twist_free_c4_bound():
    return sorry(
        "C4F: on |r| <= 2, ||phi||_C4 <= C4(kappa)(N_5 + Delta), with C4(kappa) = C kappa^4 free "
        "of M_tw, p and d, under its hypotheses (H1)-(H6), the C^4/C^5 norms RECURSIVE and "
        "Delta = ||eta||_C4 in the same convention. Supplied by h4-k2-graph-twist-free-c4 "
        "(proved-conditional, as its own header states): the commuting pullbacks A = r_j^-1 d_j "
        "and B = d_lambda - (r_lambda/r_j) d_j make the twist cancel, and the differentiated "
        "Jacobian identity plus the cap |d_l^b e2| <= min(eps, C(eps+eta_4)/m) pins the blocks. "
        "Its (H2) eps <= 1/100 is (ERR) through the small-p norm transfer; its (H4) needs the "
        "ORIENTATION det DG = +rho/rho(G), which is J-orientation (the real symplectic Poincare "
        "map), not a consequence of (AREA); its (H6) eps + ||eta||_C0 <= 1/2 holds with margin. "
        "Conditional on its real-map joins J-area, J-flux, J-chart, J-small. Not proved here."
    )


@theorem
def the_twist_ratio_is_at_most_six():
    return sorry(
        "TW: M_tw <= 6 m and m >= 11, uniformly in d. Supplied by h4-k2-graph-exact-twist-ratio "
        "(proved-conditional): M_tw/m <= 17/3 < 6 from the pole-free centred remainder, "
        "conditional on ND (the analytic normal-form data) and ROWS (the explicit leading divided "
        "rows of note 183). Only the ratio kappa enters the chart estimate, never the size of "
        "M_tw. Not proved here."
    )


# Prints:
#
#     chart-flux assembly: 5 inputs; (a)-(d) checked; C5 budget from (ERR)
#     sharpened obstruction: kappa=1, zero flux, N<=1/420, ||phi||_C4 > 1/4, ratio unbounded
#     strict closure not reached
#
@main
def report():
    print("chart-flux assembly: 5 inputs; (a)-(d) checked; C5 budget from (ERR)")
    print("norm conventions: N is the sum norm; (ERR) max, (C4F) recursive, order constant 63")
    print("sharpened obstruction: kappa=1, zero flux, N<=1/420, ||phi||_C4 > 1/4, ratio unbounded")
    print("strict closure not reached")
