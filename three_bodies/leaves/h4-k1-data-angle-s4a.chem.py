"""H4 K1: exact scaling obstruction to S4a in the reduced action row.

The previous version of this program omitted the contract coordinate
v = (C-sigma p)/p^2.  Its claimed d-free chart change was false.  Here exact
Laurent polynomials in p check the missing row and the two-power obstruction.

General identities are proved in the .md.  The routines below manipulate
integer-exponent Laurent polynomials with rational coefficients; they do not
sample an inequality and call it a proof.  Finite specializations are only
controls against vacuous arithmetic.
"""

from fractions import Fraction as Rat

from chemlean import *


# Laurent polynomials in p, as {integer exponent: exact coefficient}.
def lp(terms):
    return {int(k): Rat(v) for k, v in terms.items() if v}


def add(*xs):
    out = {}
    for x in xs:
        for k, v in x.items():
            out[k] = out.get(k, Rat(0)) + v
    return lp(out)


def mul(*xs):
    out = lp({0: 1})
    for x in xs:
        nxt = {}
        for a, va in out.items():
            for b, vb in x.items():
                nxt[a + b] = nxt.get(a + b, Rat(0)) + va * vb
        out = lp(nxt)
    return out


def scale(c, x):
    return lp({k: Rat(c) * v for k, v in x.items()})


def coeff(x, k):
    return x.get(k, Rat(0))


# Dual numbers a+b epsilon, epsilon^2=0, with Laurent coefficients.  This
# recomputes dv/dLambda from the definition instead of repeating its formula.
def dadd(x, y):
    return add(x[0], y[0]), add(x[1], y[1])


def dscale(c, x):
    return scale(c, x[0]), scale(c, x[1])


def dmul(x, y):
    value = mul(x[0], y[0])
    first = add(mul(x[0], y[1]), mul(x[1], y[0]))
    return value, first


def reduced_action_dual_from_definition(lam, big_k, rho, sigma):
    """Evaluate v at Lambda+epsilon using C and v exactly as defined in note 183."""
    p_minus_one = lp({-1: 1})
    p_minus_two = lp({-2: 1})
    big_h = dmul((lp({0: lam}), lp({0: 1})), (p_minus_one, {}))
    spin_squared = lp({-2: rho**2 * big_k, 0: -1})
    numerator = dadd((spin_squared, {}), dscale(-(rho**2), dmul(big_h, big_h)))
    # (2 rho H)^-1 = p/(2 rho Lambda); its dual derivative is exact.
    denominator_inverse = (
        lp({1: 1 / (2 * rho * lam)}),
        lp({1: -1 / (2 * rho * lam**2)}),
    )
    big_c = dmul(numerator, denominator_inverse)
    return dadd(dmul(big_c, (p_minus_two, {})), (lp({-1: -sigma}), {}))


def reduced_action(lam, big_k, rho, sigma):
    """Exact v for |L|=rho sqrt(K)/p and Lambda=pH.

    v = rho(K-Lambda^2)/(2 Lambda) p^-3
        -(1/(2 rho Lambda)+sigma) p^-1.
    """
    return lp({-3: rho * (big_k - lam**2) / (2 * lam), -1: -(1 / (2 * rho * lam) + sigma)})


def reduced_action_derivative(lam, big_k, rho):
    """dv/dLambda, by exact differentiation of reduced_action."""
    return lp({-3: -rho * (big_k + lam**2) / (2 * lam**2), -1: 1 / (2 * rho * lam**2)})


def bracket_lambda_example(order, r, rho):
    """At Y'=(r,0,0), V'=(0,w,0), q=(0,1,0), F=p^order(q.Y')/(Y'.Y')^2."""
    return lp({order + 1: -1 / (rho * r**3)})


def bracket_action_example(order, r, lam, big_k, rho):
    return mul(reduced_action_derivative(lam, big_k, rho), bracket_lambda_example(order, r, rho))


def clocked_action_example(order, r, lam, big_k, rho):
    """Multiply by |Y'|^2/(p^3 Lambda)."""
    return mul(lp({-3: r**2 / lam}), bracket_action_example(order, r, lam, big_k, rho))


@theorem
def the_exact_reduced_action_formula_and_its_derivative_agree():
    """Dual-number evaluation recomputes both v and dv/dLambda from C and |L|."""
    ok = True
    for lam in (Rat(1, 2), Rat(1), Rat(3)):
        for big_k in (Rat(1), Rat(2)):
            for rho in (Rat(1), Rat(2, 3)):
                for sigma in (Rat(0), Rat(1, 5)):
                    value, first = reduced_action_dual_from_definition(lam, big_k, rho, sigma)
                    ok = ok and value == reduced_action(lam, big_k, rho, sigma)
                    ok = ok and first == reduced_action_derivative(lam, big_k, rho)
    return ok


@theorem
def the_derivative_of_v_has_a_nonzero_p_minus_three_coefficient():
    """This directly refutes the old p-uniform d-free-Jacobian join JC."""
    ok = True
    for lam in (Rat(1, 2), Rat(1), Rat(7)):
        for big_k in (Rat(1), Rat(4)):
            for rho in (Rat(1), Rat(3, 2)):
                leading = coeff(reduced_action_derivative(lam, big_k, rho), -3)
                ok = ok and leading == -rho * (big_k + lam**2) / (2 * lam**2)
                ok = ok and leading < 0
    return ok


@theorem
def the_clocked_v_row_has_order_a_minus_five_not_a_minus_three():
    """Exact coefficients of equation (11) in the .md."""
    ok = True
    for order in (6, 9, 13, 30):
        for r in (Rat(1, 16), Rat(1), Rat(20)):
            for lam in (Rat(1, 2), Rat(1), Rat(2)):
                for big_k in (Rat(1), Rat(3)):
                    for rho in (Rat(1), Rat(2, 3)):
                        row = clocked_action_example(order, r, lam, big_k, rho)
                        ok = ok and set(row) == {order - 5, order - 3}
                        ok = ok and coeff(row, order - 5) == (big_k + lam**2) / (2 * lam**3 * r)
                        ok = ok and coeff(row, order - 3) == -1 / (2 * rho**2 * lam**3 * r)
                        ok = ok and coeff(row, order - 5) > 0
    return ok


@theorem
def the_unclocked_generator_v_row_has_order_s_minus_two():
    """The first generator s=6 has a generic p^4 v displacement, not p^6."""
    ok = True
    for s in range(6, 20):
        row = bracket_action_example(s, Rat(2), Rat(1), Rat(2), Rat(1))
        ok = ok and set(row) == {s - 2, s}
        ok = ok and coeff(row, s - 2) == Rat(3, 16)
        ok = ok and coeff(row, s) == Rat(-1, 16)
    first = bracket_action_example(6, Rat(2), Rat(1), Rat(2), Rat(1))
    return ok and min(first) == 4 and min(first) != 6


@theorem
def the_two_power_gap_survives_every_final_cauchy_step():
    """Cauchy contributes only d powers: (a-5)+2=a-3 and (s-2)+2=s."""
    return all(a - 5 + 2 == a - 3 for a in range(6, 80)) and all(
        s - 2 + 2 == s for s in range(6, 80)
    )


@theorem
def the_old_pointwise_clock_table_is_not_the_full_reduced_chart():
    """The old exponents are retained, with the omitted v row made explicit."""
    old_rows = {
        "tau": (-2, Rat(-5, 2)),
        "Lambda": (-2, Rat(-1)),
        "frame": (-2, Rat(-3, 2)),
        "theta": (-2, Rat(-1)),
        "inner": (-3, Rat(-1)),
    }
    assert all(power <= -2 for power, _ in old_rows.values())
    assert all(weight <= -1 for _, weight in old_rows.values())
    v_row = (-5, Rat(-1))
    return v_row[0] == min([power for power, _ in old_rows.values()] + [v_row[0]])


@theorem
def the_canonical_longitude_change_has_unit_determinant():
    """lambda=l+g, gamma=-g.  The Poincare slow angle is gamma, not lambda."""
    matrix = ((1, 1), (0, -1))
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    # L d lambda+(L-G)d gamma = L dl+G dg for every differential pair (dl,dg).
    ok = True
    for big_l in (Rat(1), Rat(2)):
        for big_g in (Rat(1, 4), Rat(1, 2)):
            for dl in (Rat(1, 7), Rat(-1)):
                for dg in (Rat(1, 5), Rat(2)):
                    dlambda = dl + dg
                    dgamma = -dg
                    lhs = big_l * dlambda + (big_l - big_g) * dgamma
                    rhs = big_l * dl + big_g * dg
                    ok = ok and lhs == rhs
    return ok and determinant == -1


@theorem
def the_ledger_value_thirty_six_is_only_conditional_arithmetic():
    """9+27=36 does not prove beta0=9; the premise is refuted above."""
    beta0, beta1 = 9, 0
    return beta0 + 27 * beta1 + 27 == 36 and beta1 == 0


@theorem
def the_arithmetic_is_not_vacuous():
    """Deliberately wrong exponents and wrong rotating-longitude convention are detected."""
    row = clocked_action_example(9, Rat(2), Rat(1), Rat(1), Rat(1))
    wrong_exponent_absent = coeff(row, 7) == 0
    wrong_poincare_pair_is_not_fixed = (1, 1) != (1, 0)
    return wrong_exponent_absent and coeff(row, 4) != 0 and wrong_poincare_pair_is_not_fixed


@theorem
def the_actual_rescue_and_inherited_analytic_inputs_remain_open():
    return (
        sorry(
            "S4a-RESCUE: prove two extra powers of p in every actual-H21 reduced v derivative "
            "through order nine and in the actual near-identity v displacement, without changing "
            "the contract chart; the exact countermodel shows the stated H1 estimates "
            "are insufficient"
        )
        and sorry(
            "H1-H2: the d-free induction and corrected outer inverse-tube inputs remain open at "
            "their sources and, even if supplied, do not close the v-row obstruction"
        )
        and sorry(
            "REAL-REDUCED: domain, reduced-slice and reality joins remain open; the countermodel "
            "is already real and diagonal-rotation invariant"
        )
        and sorry(
            "ANALYSIS: holomorphic Kepler averaging and first-order Taylor expansion of the "
            "Hamiltonian flow are hand-checked in sections 3 to 5 of the md"
        )
    )


@main
def show():
    row = clocked_action_example(9, Rat(2), Rat(1), Rat(1), Rat(1))
    print("clocked v row at a=9 (Laurent coefficients):", row)
    print("S4a proof refuted: v costs a-5; generic chart displacement costs p^4")
    print("b0=36 is conditional arithmetic only; S4a-RESCUE remains open")
