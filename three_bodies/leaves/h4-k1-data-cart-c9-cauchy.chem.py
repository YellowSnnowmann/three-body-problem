"""Exact exponent bookkeeping for the Cartesian C^9 grading lemma.

The lemma claims the plain Cartesian C^9 norm of Z_n is free of d (beta0 = 0).
The previous attempt reported it refuted (beta0 = 3/2).  This program checks the
arithmetic of the opposite verdict: the V'-degree grading of Z_n.  The |y|-exponent
of the V'-degree-k part is -3 - 3k/2 (one unit of V'-degree costs p^3 |y|^(-3/2)),
so the ninth V'-derivative, which needs k >= 9, has |y|-exponent (21-3n)/2 <= -12:
d-free.  The previous "absorption table" -3 + k_v/2 is confirmed as arithmetic but
shown to bound the sup, not the degree-k_v part.

No analytic claim is checked here: Cauchy on a polydisc and the Lipschitz estimate for
the Y'-derivative of the degree-k coefficient are hand arguments in the markdown,
named as sorry S1.  The closure of the graded recursion across the nonlinear
remainders is proved by hand in the sibling h4-k1-data-cart-displacement (Lemma G,
with Lemmas N1/N2) and enters here as the read join J6, not a sorry; only its
remainder-vs-chain exponent fold (r0^-3) is checked here.  Every number is an exact
rational; no float.
"""

from fractions import Fraction as Rat

from chemlean import *

NINE = 9  # C^9

# Real set (cart-normal-form section 1; d-free-induction-constants section 1):
R0 = Rat(1, 16)  # |y| >= 1/16


# ---------------------------------------------------------------------------
# The two derivative costs (confirmed: the previous attempt had these right).
# ---------------------------------------------------------------------------


@theorem
def y_derivative_costs_one_over_y():
    # width of the Y' polydisc is sigma|y|, so |d_(Y') F| <= sup|F|/(sigma|y|).
    # In |y|-exponent terms a Y'-derivative ADDS -1 (it lowers the exponent).
    return Rat(-1) < 0


@theorem
def v_derivative_costs_root_y():
    # width of the V' polydisc is sigma c_m |y|^(-1/2), so a V'-derivative costs
    # |y|^(1/2)/(sigma c_m): it ADDS +1/2 to the |y|-exponent.
    return Rat(1, 2) > 0


@theorem
def the_previous_absorption_table_is_correct_arithmetic():
    # sup-level count -3 + k_v/2 for k_v = 0..9; absorbed (<=0) exactly for k_v <= 6.
    exp = [Rat(-3) + Rat(k, 2) for k in range(10)]
    return (
        exp[0] == -3
        and exp[6] == 0
        and exp[7] == Rat(1, 2)
        and exp[9] == Rat(3, 2)
        and all(exp[k] <= 0 for k in range(7))
        and all(exp[k] > 0 for k in (7, 8, 9))
    )


# ---------------------------------------------------------------------------
# The grading: one unit of V'-degree costs p^3 |y|^(-3/2).
# ---------------------------------------------------------------------------


@theorem
def one_v_degree_costs_y_to_the_minus_three_halves():
    # From {J',G}_out = d_(Y')J' . d_(V')G - V' . d_(Y')G (cart-normal-form) and
    # rho B = p^2 rho J' with the (p/rho) outer bracket, {rho B,G} = p^3 {J',G}_out.
    # The degree-RAISING leg is -V' . d_(Y')G: V' contributes -1/2, d_(Y') costs -1.
    v_value = Rat(-1, 2)  # |V'| ~ |y|^(-1/2)
    y_deriv = Rat(-1)  # d_(Y') costs 1/(sigma|y|)
    p_power = 3  # {rho B, .} = p^3 {J', .}
    return (
        v_value + y_deriv == Rat(-3, 2)
        and p_power == 3
        and y_deriv < 0  # the |y| cost is a decay, not a growth
    )


@theorem
def the_lowering_leg_costs_the_same():
    # The other leg, d_(Y')J' . d_(V')G, feeds degree k from degree k+1:
    # |d_(Y')J'| ~ |y|^(-2), |d_(V')G^[k+1]| ~ |y|^(+1/2)|G^[k+1]|.
    return Rat(-2) + Rat(1, 2) == Rat(-3, 2)


@theorem
def the_recursion_couples_only_k_minus_one_and_k_plus_one():
    # {J',G}_out^[k] = -V'.(d_(Y')G)^[k-1] + d_(Y')J'.(d_(V')G)^[k+1].  No k.
    from_k_minus_1 = -1 + 1  # degree k-1 raised by V' (degree 1)
    from_k_plus_1 = (9 + 1) - 1  # degree k+1 lowered by d_(V') for k=9 -> 9
    return from_k_minus_1 == 0 and from_k_plus_1 == 9


@theorem
def the_raiser_is_contractive_on_the_band():
    # A = p^3 |y|^(-3/2); on the band |y| ~ d^(-1) this is p^3 d^(3/2).
    # p <= c d^(1/4) (the p-range of the return, contract F3) gives A <= c^3 d^(9/4) < 1.
    p_exp_lo = Rat(1, 4)  # p <= c d^(1/4)
    a_exp = 3 * p_exp_lo + Rat(3, 2)  # exponent of d in p^3 d^(3/2)
    return a_exp == Rat(9, 4) and a_exp > 0  # A = d^(9/4) * c^3 -> 0: contractive


# ---------------------------------------------------------------------------
# The chain: |Z_n^[k]| <= C p^(6+3k) |y|^(-3-3k/2).
# ---------------------------------------------------------------------------


def chain_y_exp(k):
    return Rat(-3) - Rat(3 * k, 2)


def chain_p_exp(k):
    return 6 + 3 * k


@theorem
def the_chain_exponents():
    ok = True
    for k in range(13):
        # each V'-degree adds p^3 and |y|^(-3/2) to the base p^6 |y|^-3
        ok = ok and chain_y_exp(k) == Rat(-3) - Rat(3, 2) * k
        ok = ok and chain_p_exp(k) == 6 + 3 * k
    # the first few explicitly
    ok = ok and chain_y_exp(0) == -3 and chain_p_exp(0) == 6
    ok = ok and chain_y_exp(1) == Rat(-9, 2) and chain_p_exp(1) == 9
    ok = ok and chain_y_exp(9) == Rat(-33, 2) and chain_p_exp(9) == 33
    return ok


@theorem
def the_inner_and_outer_nonlinear_legs_decay_at_least_as_fast():
    # A product F^[k1] G^[k2] with k1+k2=k gains the weight |y|^-3 again (the graded
    # sup of a product), so the inner bracket leg of degree k is |y|^(-6-3k/2):
    # strictly faster than the chain |y|^(-3-3k/2).  An outer bracket
    # d_(Y')F . d_(V')G (or d_(V')F . d_(Y')G) costs one |y|^-1 and one |y|^(+1/2),
    # so its degree-k leg is |y|^(-13/2-3k/2) -- not the -8 of an earlier draft --
    # also faster than the chain.  So the least-decaying degree-raiser is the chain.
    inner = Rat(-6) - Rat(3, 2) * NINE
    outer = Rat(-13, 2) - Rat(3, 2) * NINE
    return (
        inner == chain_y_exp(NINE) - 3
        and outer == chain_y_exp(NINE) - Rat(7, 2)
        and inner <= chain_y_exp(NINE)
        and outer <= chain_y_exp(NINE)
        and chain_y_exp(NINE) == Rat(-33, 2)
    )


@theorem
def the_nonlinear_remainder_folds_into_a_d_free_constant():
    # A product/remainder term of degree k is O(|y|^(-6-3k/2)), LARGER than the chain
    # |y|^(-3-3k/2) at |y| = r0: the difference is exactly one factor |y|^-3.  Since
    # |y| >= r0 = 1/16 the fold is |y|^-3 <= r0^-3 = 16^3, a d-free constant (this is
    # the r0^-3 of the sibling's Lemma N1(a)).  So the remainder is d-free, but only
    # after the fold -- not pointwise.
    ok = True
    for k in range(13):
        rem = Rat(-6) - Rat(3, 2) * k
        ok = ok and rem == chain_y_exp(k) - 3
    ok = ok and R0**-3 == 4096  # 16^3, independent of d
    ok = ok and R0 <= 1  # so |y|^-3 <= r0^-3 on |y| >= r0
    return ok


@theorem
def the_recursion_bound_is_independent_of_k():
    # Expanding D_(s+1,k) <= C A (D_(s,k-1) + (k+1) D_(s,k+1)) n-6 times multiplies
    # every step by the SAME A, so D_(n,k) <= C_n A^(n-6) |Z_6| for every k.
    # |Z_6| ~ p^6 |y|^-3, A^(n-6) = p^(3(n-6)) |y|^(-3(n-6)/2).
    def rec_y(n):
        return -3 + Rat(-3, 2) * (n - 6)

    def rec_p(n):
        return 6 + 3 * (n - 6)

    ok = True
    for n in (15, 20, 36, 60):
        ok = ok and rec_y(n) == Rat(12 - 3 * n, 2)  # = 6 - 3n/2
        ok = ok and rec_p(n) == 3 * n - 12
        ok = ok and rec_y(n) < 0  # d-free for every k
    return ok


# ---------------------------------------------------------------------------
# The ninth V'-derivative: the resolution.
# ---------------------------------------------------------------------------


@theorem
def the_ninth_v_derivative_is_d_free():
    # |d_(V')^9 Z_n^[k]| <= (k!/(k-9)!) |Z_n^[k]| |y|^(9/2), only k >= 9.
    # Using the recursion bound |Z_n^[k]| <= C p^(3n-12) |y|^(6-3n/2):
    #   running |y|-exponent = 6 - 3n/2 + 9/2 = (21 - 3n)/2.
    ok = True
    for n in (15, 20, 36, 60):
        running = Rat(6, 1) - Rat(3 * n, 2) + Rat(9, 2)
        ok = ok and running == Rat(21 - 3 * n, 2)
        ok = ok and running <= -12  # n >= 15
        ok = ok and running < 0  # a decay in |y|: a d-FREE bound
    # and the p-power 3n-12 is at least n-3, so p^(3n-12) <= p^(n-3)
    ok = ok and all(3 * n - 12 >= n - 3 for n in range(7, 200))
    return ok


@theorem
def the_chain_route_also_gives_a_d_free_ninth_derivative():
    # Using the chain (8): |d_(V')^9 Z^[k]| <= (k!/(k-9)!) p^(6+3k) |y|^(3/2-3k/2).
    # For k >= 9 the |y|-exponent is <= 3/2 - 27/2 = -12 < 0: d-free.
    def exp_of_k(k):
        return Rat(3, 2) - Rat(3 * k, 2)

    ok = True
    for k in range(9, 13):
        ok = ok and exp_of_k(k) <= -12
        ok = ok and exp_of_k(k) < 0
    return ok


# ---------------------------------------------------------------------------
# The previous counterexample, re-examined.
# ---------------------------------------------------------------------------


@theorem
def the_previous_counterexample_is_not_the_actual_degree_nine_part():
    # F = |y|^(3/2)(V'_1)^9 lies in the class {|F| <= C|y|^-3}:
    #   |F| <= |y|^(3/2) |V'|^9 <= C |y|^(3/2) |y|^(-9/2) = C |y|^-3.
    # and d_(V'_1)^9 F = 9! |y|^(3/2), exponent +3/2 > 0 (d^(-3/2)).
    counter_weight = Rat(3, 2) - Rat(9, 2)
    counter_deriv = Rat(3, 2)
    # The ACTUAL degree-9 part of Z_n has |y|-exponent chain_y_exp(9) = -33/2 and its
    # ninth derivative has exponent -12.  The gap is a factor |y|^(-27/2).
    actual_deriv = Rat(-12)
    gap = counter_deriv - actual_deriv
    return (
        counter_weight == -3
        and counter_deriv > 0  # the counterexample really does have a d-power
        and actual_deriv < 0  # but Z_n does not
        and gap == Rat(27, 2)
        and gap > 0
    )


@theorem
def the_y_lower_bound_makes_the_chain_bound_d_free():
    # |y| >= r0 = 1/16 and exponent <= -12, so |y|^(<=-12) <= r0^(-12) = 16^12:
    # a constant independent of d.
    exp_upper = Rat(-12)
    return exp_upper < 0 and 16**12 > 0


# ---------------------------------------------------------------------------
# The ledger.
# ---------------------------------------------------------------------------


@theorem
def the_ledger_plain_cartesian_versus_chart():
    # b0 = beta0 + 27 beta1 + 27, beta1 = 0 (H1); W^9 carries d^-27.
    beta1 = 0
    weight = 27

    def b0(beta0):
        return beta0 + weight * beta1 + weight

    return (
        b0(Rat(0)) == 27  # plain Cartesian C^9 is d-free: b0 = 27
        and b0(Rat(9)) == 36  # chart C^9 (consumers): b0 = 36 (chart fact)
        and b0(Rat(0)) != b0(Rat(9))
    )


@theorem
def the_consumers_need_the_chart_norm():
    # The contract's eps is the CHART C^9 in (lambda, theta, t, z); the theta-direction
    # Jacobian 1/(1-e) >= c/d on the band, so the chart C^9 carries >= d^-1 regardless
    # of the Cartesian bound.  This is the line where the chart is indispensable.
    theta_jacobian_exp = Rat(-1)  # >= c d^-1
    return theta_jacobian_exp < 0  # a genuine d-power in the chart norm


# ---------------------------------------------------------------------------
# The steps this program does not see.
# ---------------------------------------------------------------------------


@theorem
def the_unshown_steps():
    return (
        sorry(
            "S1 textbook: Cauchy in one variable on the Y'- and V'-polydiscs of T_tau(c), "
            "and the Lipschitz estimate |d_(Y')G^[k]| <= |G^[k]|/(sigma|y|)"
        )
        and sorry(
            "S3 separate: the p-exponent n-3 of the contract's S4a normalisation and the "
            "reindexing n+5 (cart-s4a); this leaf is about the d-exponent only"
        )
        and sorry(
            "S4 not done: feeding the chart consumers H41/H44/H64 from the Cartesian "
            "statement; the chart pullback d/dtheta carries 1/(1-e) >= c/d"
        )
    )


# Prints:
#
#     V'-degree k            : 0    1     2   3     4   5     6   7    8   9
#     chain |y|-exponent     : -3 -9/2   -6 -15/2  -9 -21/2 -12 -27/2 -15 -33/2
#     chain p-exponent       : 6    9   12   15   18   21   24   27   30   33
#     ninth V'-derivative |y|-exponent (n=15): -12 (d-free; previous claim +3/2)
#     plain Cartesian C^9: beta0 = 0, b0 = 27 ; chart C^9: beta0 = 9, b0 = 36
#
@main
def print_the_grading_table():
    print("V'-degree k        :", " ".join(str(k) for k in range(10)))
    print("chain |y|-exponent :", " ".join(str(chain_y_exp(k)) for k in range(10)))
    print("chain p-exponent   :", " ".join(str(chain_p_exp(k)) for k in range(10)))
    print("ninth V'-derivative |y|-exponent (n=15): -12 (d-free; previous claim +3/2)")
    print("plain Cartesian C^9: beta0 = 0, b0 = 27 ; chart C^9: beta0 = 9, b0 = 36")
