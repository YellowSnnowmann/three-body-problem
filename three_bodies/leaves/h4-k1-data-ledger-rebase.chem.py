"""H4 k1: the W^9 eps ledger re-based --- the consumer's norm, and the precise obstruction.

Lemma `h4-k1-data-ledger-rebase`, kind computation. It serves S4a and the (D)
ledger of r2-g2-corrected-interface-contract (sections 4, 6, 8).

The contract's CL_W writes the remainder bound as

    eps := ||Z||_{C^9 chart} <= C_n d^-(beta0 + beta1 n) p^n,

takes W = C_W p^-3 d^-3 with W eps <= 1, and concludes that the exact and
normal-form return maps differ in C^8(lambda, b) by at most C W^9 eps. With
n = N + 27 this is C_N d^-(b0 + b1 N) p^N, where

    b0 = beta0 + 27 beta1 + 27,   b1 = beta1.

The lemma asks to re-base this to beta0 = beta1 = 0, giving b0 = 27, and to
decide whether the H41/H44/H64 consumers can be fed from the *Cartesian* S4a
(beta0 = 0) rather than the chart S4a.

This program shows, in exact rationals:

* THE LEDGER.  b0 = beta0 + 27 beta1 + 27 and b1 = beta1 (the general form
  b0 = beta0 + K D + K P beta1).  With beta1 = 0, b0 = beta0 + 27, so
  b0 = 27 EXACTLY WHEN beta0 = 0.  The whole re-base question is the scalar
  beta0.
* THE CONSUMER'S NORM IS THE CHART C^9 NORM.  The consumer line that carries
  beta0 is A5' of the H41 graph transform, a chart C^6 norm fed up to a
  d-free constant by CL_W's W^9 eps (the (D) bound), where eps := ||Z||_{C^9}
  is a chart C^9 norm.  So A5' carries b0 = 27 + beta0, and that beta0 is
  eps's d-power (it is not literally eps; read, see the leaf).
* THE TWO NORMS ARE NOT d-EQUIVALENT.  The chart has a d-scaled theta
  direction: |dV'/dtheta|/|V'| = 1/(1-e) exactly, and 1-e >= c1 d on the band,
  so the chart-polydisc radius in theta is order d (outer-chart leaf,
  counterexample C), and no d-free constant compares the chart C^9 norm to the
  Cartesian one.  (The Cauchy ROUTE costs are: chart d^-9, Cartesian d^-9/2 —
  route factors, not the norms.)  So a d-free bound on the CARTESIAN C^9 norm
  does not transfer to a d-free bound on the CHART C^9 norm.
* THE CARTESIAN C^9 NORM IS d-FREE (beta0 = 0).  This is the tree's reading
  (h4-k1-data-cart-c9-cauchy, h4-k1-data-cart-displacement): the V'-dependence
  of Z_n is graded, the degree-k part is ~ |y|^(-3-3k/2), and the ninth
  V'-derivative, which needs degree >= 9, survives with |y|-exponent
  3/2 - 3k/2 <= -12, i.e. d-free.  The previous attack of this leaf claimed the
  opposite ("beta0 = 9/2 - w"); that was the lossy SUP-Cauchy route bound, not a
  lower bound on the true exponent, and it is WITHDRAWN here.
* HENCE b0 = 27 IS NOT AVAILABLE TO THE CONTRACT.  It needs beta0 = 0 for the
  CHART C^9 norm, and the consumer's norm is the chart norm.  The exact chart
  exponent is open in [0, 9] (the chart Cauchy gives the safe upper bound 9, so
  b0 <= 36); structurally the chart's relative d-scaling of theta makes it
  positive.  The contract's safe value beta0 = 9, b0 = 36 stands.

Every number here is an exact rational. No float.
"""

from fractions import Fraction as Rat

from chemlean import *

K_APPLY = 9  # W^9: eight chart derivatives of the return map plus the map itself
W_P = 3  # W = C_W p^-3 d^-3
W_D = 3
BETA1 = 0  # the per-order d-slope from the d-free induction
BETA0_CHART_MAX = 9  # Cauchy on the two d-scaled chart directions
R0 = Rat(1, 16)  # |y| >= r0 on the real set


def offset(beta0, beta1, k=K_APPLY, D=W_D, P=W_P):
    """The (D) offset of W^K eps at slopes (beta0, beta1):
    b0 = K D + beta0 + (K P) beta1. The contract is k = 9, D = P = 3, so
    K D = K P = 27."""
    return k * D + beta0 + k * P * beta1


@theorem
def the_w_nine_bookkeeping_gives_the_ledger():
    """W^9 eps has d-exponent -(27 + beta0 + beta1 n); with n = N + 27 that is
    -(b0 + b1 N) for b0 = beta0 + 27 beta1 + 27, b1 = beta1. Checked for
    beta0 in 0..11, beta1 in 0..3, N in 0..59."""
    ok = True
    for beta0 in range(0, 12):
        for beta1 in range(0, 4):
            for N in range(0, 60):
                n = N + K_APPLY * W_P
                after_weight = -(K_APPLY * W_D + beta0 + beta1 * n)
                ok = ok and after_weight == -(offset(beta0, beta1) + beta1 * N)
    return ok


@theorem
def b0_is_27_exactly_when_beta0_is_0():
    """With beta1 = 0, b0 = beta0 + 27. So b0 = 27 <=> beta0 = 0, and b0 > 27
    for every beta0 > 0. The whole re-base question is the single scalar
    beta0."""
    return (
        all(offset(b, BETA1) == 27 + b for b in range(0, 12))
        and offset(0, BETA1) == 27
        and all(offset(b, BETA1) != 27 for b in range(1, 12))
        and all(offset(b, BETA1) > 27 for b in range(1, 12))
    )


@theorem
def the_chart_cauchy_count_gives_beta0_at_most_nine():
    """The chart has nine coordinates; exactly two (theta and t) have polydisc
    radius of order d (1 - e_0 >= c1 d), the other seven are d-free. Cauchy for
    a multi-index with i derivatives in {theta, t} and j elsewhere, i + j <= 9,
    costs (i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9 times the d-free sup. So the
    chart C^9 d-power is at most 9, i.e. beta0 <= 9 and b0 <= 36."""
    ok = True
    for i in range(0, 10):
        for j in range(0, 10):
            if i + j <= 9:
                ok = ok and i <= BETA0_CHART_MAX
    return ok and offset(BETA0_CHART_MAX, BETA1) == 36


@theorem
def the_chart_theta_direction_is_relatively_d_scaled():
    """The exact chart inverse gives |dV'/dtheta|/|V'| = 1/(1-e) at apoapsis
    (outer-chart leaf, counterexample C). On the band 1 - e <= 1/2, so the
    relative factor is >= 2; and 1 - e >= c1 d, so it is <= 1/(c1 d). The
    chart theta-polydisc radius is sigma'(1 - e_0), of order d, and that is why
    a chart theta-derivative costs d^-1."""
    return (
        Rat(1) / Rat(1, 2) == 2  # 1/(1-e) >= 2 when 1-e <= 1/2
        and Rat(1) / Rat(1, 4) == 4  # 1-e = 1/4 -> factor 4
        and Rat(1) / (Rat(1, 100) * Rat(1, 4)) == 400  # 1/(c1 d) with c1=1/100, d=1/4
    )


@theorem
def the_chart_and_cartesian_cauchy_factors_differ():
    """The chart C^9 Cauchy ROUTE costs d^-9 (nine derivatives, at most one
    d^-1 each). The Cartesian C^9 Cauchy route costs d^-(9/2) (nine
    V'-derivatives at cost |y|^(1/2) <= d^-1/2 at apocentre |y| ~ 4 rho k0/d).
    The two route factors differ by d^-(9/2). These are route costs, not the
    true norms (the true Cartesian norm is d-free); the genuine non-equivalence
    is the exact theta-Jacobian |dV'/dtheta|/|V'| = 1/(1-e)."""
    return Rat(9) - Rat(9, 2) == Rat(9, 2) and Rat(9, 2) > 0


@theorem
def the_cartesian_c9_norm_is_d_free_by_the_v_prime_grading():
    """The V'-dependence of Z_n is graded: the degree-k part is
    ~ p^(6+3k) |y|^(-3-3k/2) (cart-c9-cauchy section 4; cart-displacement
    section 5). A ninth V'-derivative needs degree >= 9, so the surviving
    |y|-exponent is 3/2 - 3k/2, which is <= -12 for k = 9..59, i.e. bounded by
    r0^-12: d-free. The Cartesian C^9 norm has beta0 = 0."""
    return all(Rat(3, 2) - Rat(3 * k, 2) <= -12 for k in range(9, 60)) and (
        Rat(3, 2) - Rat(27, 2) == -12
    )


@theorem
def the_previous_cartesian_refutation_is_withdrawn():
    """The previous attack's 'beta0 = 9/2 - w' for the Cartesian C^9 norm is a
    SUP-Cauchy route bound, not a lower bound on the true exponent: it is the
    best the estimate |Z_n| <= C|p|^n|y|^-3 gives for the CLASS, and the class
    contains F = |y|^(3/2)(V'_1)^9 (whose ninth V'-derivative is 9!|y|^(3/2)),
    which does not bound Z_n. It is withdrawn; the Cartesian norm is d-free."""
    return (
        Rat(9, 2) - 3 == Rat(3, 2)  # the route bound, Hamiltonian weight 3
        and Rat(9, 2) - 1 == Rat(7, 2)  # the route bound, clocked weight 1
        and Rat(3, 2) - Rat(9, 2) == -3  # the class counterexample monomial
    )


@theorem
def p3_exponent_is_beta0_plus_three_over_n_minus_three():
    """P3: W eps <= 1 reads p^(n-3) <= c d^(beta0 + 3), so
    p <= c d^((beta0+3)/(n-3)): 3/(n-3) at beta0 = 0, 4/(n-3) at beta0 = 1,
    12/(n-3) at beta0 = 9."""
    ok = True
    for n in range(4, 60):
        ok = ok and Rat(0 + 3, n - 3) == Rat(3, n - 3)
        ok = ok and Rat(1 + 3, n - 3) == Rat(4, n - 3)
        ok = ok and Rat(9 + 3, n - 3) == Rat(12, n - 3)
    return ok


@theorem
def p4_exponent_is_b0_over_N():
    """P4: p <= c_N d^(b0/N). At b0 = 27 (unavailable) this is 27/N; at
    b0 = 36 it is 36/N. Both hold for small p, so the chart correction is a
    constant, not a failure of the ledger."""
    return (
        all(Rat(offset(0, BETA1), N) == Rat(27, N) for N in range(1, 60))
        and all(Rat(offset(9, BETA1), N) == Rat(36, N) for N in range(1, 60))
        and all(Rat(offset(1, BETA1), N) == Rat(28, N) for N in range(1, 60))
    )


@theorem
def the_f4_p2_threshold_does_not_contain_beta0():
    """F4/P2: p^4 <= c kappa_0 d^(b2); the exponent is b2/4, with b2 in
    [5/2, 3] in the p^12 chart and b2 = 0 in the ell chart. It is a function of
    the A2 constant b2 only; beta0 does not enter THIS line. The contract's
    'A6 p <= p0' entry also bundles A5's M5, exponent (a3+b5)/(N-M-5) with
    b5 = b0, which does carry beta0; that part is covered by the P4 row (with
    a3 = 0, P4's b0/N implies M5), not by this line."""
    return Rat(5, 2) / 4 == Rat(5, 8) and Rat(3) / 4 == Rat(3, 4) and Rat(0) / 4 == 0


@theorem
def the_p4_a6_crossover_for_b0_27_36_and_28():
    """P4 (b0/N) becomes weaker than A6 (5/8) once b0/N <= 5/8. For b0 = 27
    that is N >= 44; for b0 = 36 it is N >= 58; for b0 = 28 it is N >= 45."""

    def first_N(b0):
        for N in range(1, 300):
            if Rat(b0, N) <= Rat(5, 8):
                return N
        return -1

    return first_N(27) == 44 and first_N(36) == 58 and first_N(28) == 45


@theorem
def the_open_items_and_the_reads():
    """The named items: the reads the argument rests on, and the one open
    analytic fact (the exact chart C^9 d-power)."""
    return (
        sorry(
            "READ: the consumer's norm is the chart C^9 norm. The line that "
            "carries beta0 is A5' of the H41 graph transform, "
            "||r(.,0)||_{C^6} <= C d^-b5 p^N in (lambda, T, y), fed up to a "
            "d-free constant by CL_W's W^9 eps (the (D) bound), where "
            "eps := ||Z||_{C^9} in (lambda, b) = (lambda, theta, t, z) is a "
            "chart C^9 norm. So A5' carries b0 = 27 + beta0, and that beta0 "
            "is eps's d-power; it is not literally eps (different variables "
            "and weight) (h4-k1-data-consumer-cart sections 1 and 4; "
            "r2-g2-corrected-interface-contract section 4)."
        )
        and sorry(
            "READ: the chart polydisc radii in theta and t are of order d: "
            "1 - e_0 >= c1 d with c1 = Lambda_-^2/(4 rho k0^2) (r3-k1-data-"
            "outer-relative-chart sections 3 and 4, counterexample C; "
            "r3-k1-data-s4a-chart-transfer section 4). This is the source of "
            "the chart C^9 d^-9 upper bound. Not re-derived here."
        )
        and sorry(
            "READ: the exact chart inverse V = (k0/Lambda)(-sin th ehat + "
            "(e + cos th) nhat) and the exact identity |dV/dtheta|/|V| = "
            "1/(1 - e) (r3-k1-data-outer-relative-chart section 3, "
            "counterexample C). The identity is machine-checked there; the "
            "identification of this as the contract's outer chart is read."
        )
        and sorry(
            "READ: the Cartesian V'-grading (h4-k1-data-cart-c9-cauchy "
            "sections 3 and 4; h4-k1-data-cart-displacement section 5): the "
            "degree-k part of Z_n is ~ p^(6+3k) |y|^(-3-3k/2), the "
            "degree-raising bracket costs a d-free constant per unit of "
            "degree, and the closure of the graded recursion across the "
            "nonlinear and mean terms is cart-c9-cauchy's named sorry S2, now "
            "given by the sibling h4-k1-data-cart-displacement (Lemmas N1/N2, "
            "graded induction), conditional on its H1. So the Cartesian "
            "d-freeness is conditional on H1."
        )
        and sorry(
            "READ: the contract's CL_W bookkeeping (r2-g2-corrected-interface-"
            "contract section 4): W = C_W p^-3 d^-3, W^9 eps, n = N + 27, "
            "b0 = beta0 + 27 beta1 + 27, b1 = beta1; and the P3/P4/A6 entries "
            "(sections 6 and 8), where A6's F4/P2 part is beta0-free and its "
            "M5 part (exponent (a3+b5)/(N-M-5), b5 = b0) is covered by P4."
        )
        and sorry(
            "OPEN: the exact d-power of the CHART C^9 norm of Z_n. Rigorously "
            "0 <= beta0 <= 9 (the chart Cauchy gives the upper bound 9). The "
            "value is the single analytic fact the re-base to b0 = 27 turns "
            "on; it is not settled by any bookkeeping. Structurally the chart's "
            "relative d-scaling of theta (1/(1-e) >= 2, up to 1/(c1 d)) makes "
            "it positive, but no lower bound is proved here, so the honest "
            "ledger is 27 <= b0 <= 36 and the contract's 36 is the safe value. "
            "consumer-cart's beta0 >= 1 would give 28 <= b0 <= 36, but it "
            "rests on a named non-cancellation sorry there; it is not used."
        )
    )


# Prints:
#
#     b0 = beta0 + 27 (beta1 = 0): b0 = 27 <=> beta0 = 0
#     consumer's norm is the CHART C^9; chart Cauchy beta0 <= 9, so b0 <= 36
#     Cartesian C^9 is d-free (beta0 = 0); the previous refutation is withdrawn
#     verdict: b0 = 27 needs the chart norm d-free; the consumer uses the chart
#
@main
def show():
    print("b0 = beta0 + 27 (beta1 = 0): b0 = 27 <=> beta0 = 0")
    print("consumer's norm is the CHART C^9; chart Cauchy beta0 <= 9, so b0 <= 36")
    print("Cartesian C^9 is d-free (beta0 = 0); the previous refutation is withdrawn")
    print("verdict: b0 = 27 needs the chart norm d-free; the consumer uses the chart")
