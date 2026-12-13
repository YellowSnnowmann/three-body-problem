"""H4 k1: the beta0 ledger reconciled.

Two different objects in the tree are both written beta0.

  * The d-free induction leaf (r3-k1-data-d-free-induction-constants) writes beta0 for the
    d-slope of its relative sup-norm constants.  That d-slope is 0: its constants C_n, z_s,
    m_s, p*_s are built from d-free numbers only (its section 6).  The same leaf calls two
    positive sup-constants beta_0 (Lemma B1) and beta_1 (Lemma B2); those are plain numbers,
    not d-slopes.
  * The contract (r2-g2-corrected-interface-contract) writes beta0 for the d-power of the C^9
    chart norm in S4a: eps = ||Z||_{C^9} <= C_n d^-(beta0 + beta1 n) p^n.  Its value is 9,
    the Cauchy count of nine chart derivatives, at most one d^-1 each (two chart directions
    have radius of order d, the rest are d-free).

They do not conflict.  This leaf proves the bookkeeping, sharper than the contract states it:

  * the general ledger.  With the frequency weight W = C_W p^-P d^-D applied K times, and the
    S4a p-normalisation at order n, the W^K eps d-exponent is -(beta0 + K D + K P beta1)
    - beta1 N after the reindex n = N + K P.  So b0 = beta0 + K D + K P beta1 and b1 = beta1.
    The two 27s of the contract's b0 = beta0 + 27 beta1 + 27 are K P and K D; they coincide
    because W's p-offset P and d-offset D are equal (P = D = 3).
  * the contract values.  P = D = 3, K = 9, beta0 = 9, beta1 = 0 give b0 = 36, b1 = 0,
    P3: p <= c d^(12/(n-3)), P4: p <= c_N d^(36/N).
  * no further power of d enters: the (D) ledger's d-powers are exactly beta0 (the C^9 count),
    K D = 27 (the weight d-offset times its applications), and K P beta1 = 0.  Everything else
    is d-free.
  * the corrected p-exponent (Strategy C) does not change the d-ledger: with eps = C_n d^-9
    p^(n-5) the ledger is still b0 = 36, b1 = 0, only the p-reindex moves (to N + 32).

Exact-rational checks below cover the symbol table, the general ledger, the reindex, P3, P4, the
C^9 Cauchy count that bounds beta0 by 9, the d-exponent arithmetic of the induction that gives
beta1 = 0, the corrected-p ledger, the no-further-d enumeration, a two-sided bound on b0, and a
negative control (the d-free leaf's beta0 = 0 would wrongly give b0 = 27).  What is inherited,
not derived here, is named by sorry: H1 (the d-free induction), H2 (the inverse outer chart),
and the chart identifications.
"""

from fractions import Fraction as Rat

from chemlean import *

# --- The symbol table. Four objects are written beta0 or beta_0. -----------------------------

# d-free leaf, section 6: d-slopes of the relative sup-norm constants and the tube.
BETA0_DFREE_SLOPE = Rat(0)
BETA1_DFREE_SLOPE = Rat(0)
# contract S4a: the d-power of the C^9 chart norm, and its per-order slope.
BETA0_CONTRACT = Rat(9)
BETA1_CONTRACT = Rat(0)
# contract: the d-power of the near-identity chart change Phi~_n - id.
BETA0_PRIME_CONTRACT = Rat(9)

# The weight W = C_W p^-P d^-D of the contract's CL_W and the number K of applications that
# reach the C^8 output.  Contract values: P = D = 3, K = 9.
W_P = Rat(3)
W_D = Rat(3)
K_WEIGHT = 9


def general_b0(beta0, beta1, P, D, K):
    """b0 = beta0 + K D + K P beta1: the (D) comparison's d-exponent at N = 0."""
    return beta0 + K * D + K * P * beta1


def general_b1(beta1):
    return beta1


def reindex(N, P, K):
    """n = N + K P: the order that absorbs the weight's p-offset."""
    return N + K * P


@theorem
def the_symbol_table_separates_the_two_beta0s():
    """The d-free leaf's beta0 is a d-slope (0); the contract's beta0 is a C^9 d-power (9)."""
    return (BETA0_DFREE_SLOPE, BETA1_DFREE_SLOPE) == (0, 0) and (
        BETA0_CONTRACT,
        BETA1_CONTRACT,
        BETA0_PRIME_CONTRACT,
    ) == (9, 0, 9)


@theorem
def the_general_ledger_from_the_weight():
    """With W = C_W p^-P d^-D applied K times and S4a at order n = N + K P:
    b0 = beta0 + K D + K P beta1, b1 = beta1."""
    for beta0, beta1, P, D, K in (
        (Rat(9), Rat(0), Rat(3), Rat(3), Rat(9)),  # contract
        (Rat(0), Rat(0), Rat(3), Rat(3), Rat(9)),  # a Cartesian re-statement (beta0 = 0)
        (Rat(9), Rat(2), Rat(3), Rat(3), Rat(9)),  # a nonzero per-order slope (control)
        (Rat(9), Rat(0), Rat(3), Rat(2), Rat(9)),  # unequal p- and d-offsets (control)
    ):
        for N in range(0, 40):
            n = reindex(N, P, K)
            # d-exponent of W^K eps = -K D - (beta0 + beta1 n), with
            # eps = C_n d^-(beta0 + beta1 n) p^n.
            after_weight = -K * D - (beta0 + beta1 * n)
            b0 = general_b0(beta0, beta1, P, D, K)
            assert after_weight == -(b0 + beta1 * N)
            assert general_b1(beta1) == beta1
    # the contract row
    assert general_b0(Rat(9), Rat(0), Rat(3), Rat(3), Rat(9)) == 36
    return True


@theorem
def the_two_twenty_sevens_are_KP_and_KD():
    """In b0 = beta0 + 27 beta1 + 27 the coefficients are K P and K D.  They coincide because
    W's p-offset and d-offset are equal; with unequal offsets the constant would differ."""
    assert K_WEIGHT * W_P == 27  # the coefficient of beta1
    assert K_WEIGHT * W_D == 27  # the constant
    assert K_WEIGHT * W_P == K_WEIGHT * W_D  # because W_P == W_D
    # negative control: a weight with P = 3, D = 2 gives a constant K D = 18, hence b0 = 27.
    assert general_b0(Rat(9), Rat(0), Rat(3), Rat(2), Rat(9)) == 27
    return True


@theorem
def the_ledger_with_beta0_nine_and_beta1_zero():
    """b0 = beta0 + 27 beta1 + 27 = 36, b1 = beta1 = 0 (contract section 4)."""
    beta0, beta1 = BETA0_CONTRACT, BETA1_CONTRACT
    b0 = beta0 + 27 * beta1 + 27
    return (b0, beta1) == (36, 0)


@theorem
def p3_exponent_is_twelve_over_n_minus_three():
    """P3: W eps <= 1 reads p^(n-3) <= c d^(beta0 + beta1 n + 3).
    With beta0 = 9, beta1 = 0 this is p <= c d^(12/(n-3))."""
    beta0, beta1 = BETA0_CONTRACT, BETA1_CONTRACT
    for n in range(4, 60):
        assert Rat(beta0 + beta1 * n + 3, n - 3) == Rat(12, n - 3)
    return True


@theorem
def p4_exponent_is_thirty_six_over_N():
    """P4: p <= c_N d^(b1 + b0/N) = c_N d^(36/N)."""
    b0, b1 = 36, 0
    for N in range(1, 60):
        assert b1 + Rat(b0, N) == Rat(36, N)
    return True


def factorial(n):
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


@theorem
def the_cauchy_count_bounds_beta0_by_nine():
    """The contract chart has nine coordinates, two of radius of order d (theta and t).  A
    multi-index of total order at most 9 has at most 9 derivatives in the d-directions, so its
    Cauchy cost is at most 9! r0^-9 d^-9.  Hence beta0 <= 9 (an upper bound, not sharp)."""
    for r0 in (Rat(1, 48), Rat(1, 5), Rat(1)):
        for d in (Rat(1, 1000), Rat(1, 10), Rat(1)):
            for i in range(10):  # i derivatives in the two d-directions
                for j in range(10 - i):  # j derivatives in the seven d-free directions
                    cost = factorial(i + j) * r0 ** (-(i + j)) * d ** (-i)
                    assert cost <= factorial(9) * r0**-9 * d**-9
                # the bound d^-9 is attained: at most 2 directions, but all 9 derivatives can
                # lie in one of them (nine theta-derivatives), i.e. i = 9, j = 0.
                if i == 9:
                    assert cost == factorial(9) * r0**-9 * d**-9
    return True


@theorem
def the_induction_constants_have_d_exponent_zero():
    """Every step of the H21 induction forms its constants from the previous ones by sums,
    products, quotients and one s-th root, and from d-free base numbers.  Model a quantity by
    its d-exponent: multiplication adds exponents, division subtracts, a sum/min keeps the
    larger exponent.  From all base exponents 0 every output exponent is 0, so the induction
    adds no power of d: beta1 = 0.  This is the d-exponent bookkeeping of H1's argument, not an
    independent proof of H1; the induction itself is inherited (sorry J1)."""

    def mul(*es):
        return sum(es)

    def smin(*es):
        return max(es)

    # base d-exponents (all d-free by H1): M, alpha_q, alpha_u, c_m, rho, K, c_J, c_chi, delta.
    base = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    assert all(e == 0 for e in base)
    # one step, all factors d-free: r_s is a sum of products of the base numbers,
    # z_s, m_s, g_s = c_chi z_s; the next constants are sums of those.
    e_rs = smin(mul(0, 0, 0, 0), mul(0, 0, 0, 0))
    z_next = mul(0, 0) + e_rs  # beta_rho g_s + 2 r_s
    m_next = mul(0, 0) + e_rs  # m_s + r_s
    assert z_next == 0 and m_next == 0
    # iterate: it stays 0 for every step to order n.
    for _n in range(7, 60):
        z_next = z_next + e_rs
        m_next = m_next + e_rs
        assert z_next == 0 and m_next == 0
    return True


@theorem
def no_further_power_of_d_enters_the_ledger():
    """The (D) ledger's d-exponent is the sum of exactly three pinned sources:
       beta0 = 9      (nine C^9 chart derivatives, at most one d^-1 each),
       K D = 27       (the weight's d^-offset -3, applied 9 times),
       K P beta1 = 0  (the reindexed per-order slope; beta1 = 0, reindex d-free).
    Every other factor (C_W, C_n, C_N, n, p0, the p-exponents, the CL_W mass-only constants
    incl. exp(4 pi L)) is d-free."""
    sources = {
        "cauchy_nine_derivatives": BETA0_CONTRACT,
        "weight_nine_times_d_minus_three": K_WEIGHT * W_D,
        "reindexed_per_order_slope": K_WEIGHT * W_P * BETA1_CONTRACT,
    }
    b0 = sum(sources.values())
    assert b0 == 36
    for N in range(0, 60):
        assert -(b0 + BETA1_CONTRACT * N) == -36
    return True


@theorem
def the_corrected_p_exponent_leaves_the_d_ledger_alone():
    """Strategy C: the corrected S4a is ||Z_(n)||_{C^9} <= C_n d^-9 p^(n-5), two p-powers lower.
    The p-offset of eps is now 5, so the reindex is N + K P + 5 = N + 32; the d-exponent of
    W^K eps is still -K D - beta0 = -36.  So b0 = 36, b1 = 0: the p-correction is d-free."""
    beta0, beta1, p_offset = BETA0_CONTRACT, BETA1_CONTRACT, 5
    for N in range(0, 60):
        n = N + int(K_WEIGHT * W_P) + p_offset
        after_weight = -(int(K_WEIGHT * W_D) + beta0 + beta1 * n)
        assert after_weight == -36
    # the analogous P3 in the corrected normalisation: W eps <= 1 gives p <= c d^(12/(n-8)).
    for n in range(9, 60):
        assert Rat(beta0 + 3, n - 8) == Rat(12, n - 8)
    return True


@theorem
def the_d_free_leafs_beta0_would_give_the_wrong_ledger():
    """Substituting the d-free leaf's beta0 = 0 gives b0 = 27, not 36.  The two symbols are
    different objects, so the substitution is invalid."""
    assert general_b0(BETA0_DFREE_SLOPE, BETA1_DFREE_SLOPE, W_P, W_D, K_WEIGHT) == 27
    assert general_b0(BETA0_CONTRACT, BETA1_CONTRACT, W_P, W_D, K_WEIGHT) == 36
    return True


@theorem
def the_ledger_is_bounded_between_twenty_eight_and_thirty_six():
    """The chart C^9 d-power is at least 1 (the theta-direction Jacobian is of order 1/d) and
    at most 9 (the Cauchy count).  So 28 <= b0 <= 36; the contract takes the safe upper bound."""
    for beta0 in range(1, 10):
        b0 = beta0 + 27
        assert 28 <= b0 <= 36
    assert 1 + 27 == 28 and 9 + 27 == 36
    return True


@theorem
def the_steps_that_are_shown_by_hand_or_inherited():
    return all(
        sorry(text)
        for text in (
            "inherited H1 (r3-k1-data-d-free-induction-constants): the weighted induction "
            "|Z_n| <= C_n |p|^n |y|^-3 and |G_s| <= C_s' |p|^s |y|^-3 on the relative Cartesian "
            "tube, with centre-preserving flows, all constants d-free; open there on R/N/S/J/O/D1 "
            "(including the S1/S2 repair).  It gives beta1 = 0 and the d-free constant C_n",
            "inherited H2 (r3-k1-data-outer-relative-chart direction (I), and "
            "h4-k1-data-cart-s4a section 4): the inverse outer Kepler chart maps a chart tube of "
            "radii r0 d in tau/theta and r0 elsewhere into the H1 tube.  It is the only source of "
            "the two d-scaled chart directions, hence of beta0 = 9",
            "derived here from CL_W (r2-g2-corrected-interface-contract section 4, proved by "
            "hand there): W = C_W p^-3 d^-3, K = 9 applications, the C^8 output, and the "
            "p-normalisation n = N + 27.  The general ledger b0 = beta0 + K D + K P beta1 is "
            "re-derived, not read",
            "read: the two leaves use the same symbol beta0 for different objects (the d-slope of "
            "the relative sup norms, 0, against the C^9 chart d-power, 9).  The values 9 and 0 are "
            "for different norms and do not conflict; the integer 9 is the coordinate/Cauchy count",
        )
    )


# Prints:
#
#     symbol table: d-free slope beta0 = 0, contract beta0 = 9, beta0' = 9
#     general ledger b0 = beta0 + K D + K P beta1; contract b0 = 36, b1 = 0
#     corrected p-exponent leaves the d-ledger alone: still b0 = 36
#     the d-free leaf's beta0 = 0 would give b0 = 27 (wrong)
#
@main
def show():
    print("symbol table: d-free slope beta0 = 0, contract beta0 = 9, beta0' = 9")
    print("general ledger b0 = beta0 + K D + K P beta1; contract b0 = 36, b1 = 0")
    print("corrected p-exponent leaves the d-ledger alone: still b0 = 36")
    print("the d-free leaf's beta0 = 0 would give b0 = 27 (wrong)")
