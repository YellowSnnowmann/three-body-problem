"""Scalar steps of h4-k2-graph-exponential-assembly (symplectic lambda-clock route).

Hand joins and open inputs, not checked here: CH-lambda/FT, P-HAM, TW-data, H-graph/I3,
J-q4, CHART, and the fixed Herman threshold.  E1, E2 and E3 are derived in the markdown,
not assumed as primitive statements.  The graph transport in the sibling graph-transform
leaf is not accepted as a proof.

Checked here: the sharper loss 5/2 is below 17/2; the net exponents for the C^0, C^1 and
q=4 estimates; beta_RC=c0-5a/2>6a iff a<2c0/17; positivity at N_H>=18; the homological
cancellation and exact zero normal-form drift; the tau-clock reciprocal identity; and the
scalar form of the apocentre integral estimate.
"""

from chemlean import *

# ---------------------------------------------------------- sharper comparison and exponents


@theorem
def the_sharper_loss_implies_the_original_loss():
    """For 0<d<=1, d^(-5/2)<=d^(-17/2); the new comparison implies the original E3 bound."""
    u = unknown("inv_d", above=0)
    with given(u >= 1, example=[u == 1]):
        return show(u**5 <= u**17)


@theorem
def the_three_net_exponents_with_the_sharper_loss():
    """Comparison, C^1, and q=4 exponents are beta_RC, beta_RC-3a/2, beta_RC-6a."""
    a, beta = unknown("a"), unknown("beta_RC")
    return (
        show(5 * a / 2 + 3 * a / 2 == 4 * a)
        and show(beta - (5 * a / 2 + 6 * a) == beta - 17 * a / 2)
        and show(beta - (5 * a / 2 + 4 * (3 * a / 2)) == beta - 17 * a / 2)
    )


@theorem
def beta_RC_above_6a_is_a_below_two_c0_over_17():
    """beta_RC=c0-5a/2 exceeds 6a exactly when c0>17a/2, equivalently a<2c0/17."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 - 5 * a / 2 > 6 * a, example=[a == 1, c0 == 9]):
        forward = show(c0 > 17 * a / 2) and show(a < 2 * c0 / 17)
    with given(a > 0, a < 2 * c0 / 17, example=[a == 1, c0 == 9]):
        return forward and show(c0 - 5 * a / 2 > 6 * a)


@theorem
def at_the_h6_cutoff_all_three_exponents_are_positive():
    """At a=c0/N_H and N_H>=18 the margins are at least 19c0/36, 7c0/9, 31c0/36."""
    a, c0, n = unknown("a"), unknown("c0"), unknown("N_H")
    with given(a > 0, c0 > 0, n >= 18, c0 == a * n, example=[a == 1, c0 == 18, n == 18]):
        return (
            show(c0 - 5 * a / 2 - 6 * a >= 19 * c0 / 36)
            and show(c0 - 5 * a / 2 - 3 * a / 2 >= 7 * c0 / 9)
            and show(c0 - 5 * a / 2 >= 31 * c0 / 36)
        )


@theorem
def the_old_condition_also_holds_at_the_h6_cutoff():
    """N_H>=18 gives c0>29a/2, so the conservative old threshold also remains satisfied."""
    a, c0, n = unknown("a"), unknown("c0"), unknown("N_H")
    with given(a > 0, c0 > 0, n >= 18, c0 == a * n, example=[a == 1, c0 == 18, n == 18]):
        return show(c0 > 29 * a / 2) and show(c0 - 17 * a / 2 > 6 * a)


@theorem
def the_new_cutoff_needs_only_N_H_above_17_halves():
    """a=c0/N_H and N_H>17/2 give beta_RC>6a; N_H>=18 has ample margin."""
    a, c0, n = unknown("a"), unknown("c0"), unknown("N_H")
    with given(a > 0, c0 > 0, n > 17 / 2, c0 == a * n, example=[a == 1, c0 == 9, n == 9]):
        return show(c0 - 5 * a / 2 > 6 * a)


# ---------------------------------------------------------- symplectic normal form


@theorem
def the_homological_equation_cancels_the_oscillation():
    """chi_lambda=-K1/c and K0'=c give {chi,K0}=chi_lambda K0'=-K1."""
    c, k1, chil, k0t = unknown("c"), unknown("K1"), unknown("chi_lambda"), unknown("K0_t")
    with given(c != 0, chil * c == -k1, k0t == c, example=[c == 1, k1 == 1, chil == -1, k0t == 1]):
        return show(chil * k0t == -k1)


@theorem
def lambda_freeness_forces_exact_zero_action_drift():
    """Hamilton's action row is t'=-d_lambda K_nf; lambda-freeness makes it identically zero."""
    dl, td, t1, t0 = unknown("dlKnf"), unknown("tdot"), unknown("t1"), unknown("t0")
    with given(dl == 0, td == -dl, t1 == t0 + td, example=[dl == 0, td == 0, t1 == 1, t0 == 1]):
        return show(td == 0) and show(t1 == t0)


@theorem
def the_poisson_bracket_keeps_the_f_module():
    """{fA,fB}=f(f{A,B}+A{f,B}+B{A,f}); no reciprocal of f enters."""
    names = ("f", "fx", "fy", "A", "Ax", "Ay", "B", "Bx", "By")
    f, fx, fy, a, ax, ay, b, bx, by = (unknown(v) for v in names)
    gx, gy = fx * a + f * ax, fy * a + f * ay
    hx, hy = fx * b + f * bx, fy * b + f * by
    lhs = gx * hy - gy * hx
    rhs = f * (f * (ax * by - ay * bx) + a * (fx * by - fy * bx) + b * (ax * fy - ay * fx))
    return show(lhs == rhs)


# ---------------------------------------------------------- tau clock and return-time row


@theorem
def the_tau_clock_has_a_d_free_slow_field():
    """Division by f: x'=f(F+R) becomes dx/dtau=F+R; dlambda/dtau=1/f."""
    f, fr, xdot, tau_dot = unknown("f"), unknown("FplusR"), unknown("xdot"), unknown("taudot")
    with given(
        f > 0,
        xdot == f * fr,
        tau_dot == f,
        example=[f == 1, fr == 1, xdot == 1, tau_dot == 1],
    ):
        return show(xdot / tau_dot == fr) and show(tau_dot / f == 1)


@theorem
def the_return_time_denominator_difference():
    """1/(f(F+R))-1/(fF)=-R/(fF(F+R)); this is the integrand difference in section 4."""
    f, big_f, r = unknown("f"), unknown("F"), unknown("R")
    with given(f > 0, big_f > 0, big_f + r > 0, example=[f == 1, big_f == 1, r == 1]):
        return show(1 / (f * (big_f + r)) - 1 / (f * big_f) == -r / (f * big_f * (big_f + r)))


@theorem
def the_apocentre_powers_are_three_halves_and_five_halves():
    """k=1 and k=2 in int(d+s^2)^(-k)ds<=C d^(1/2-k) give d^-1/2 and d^-3/2.
    The further u^-1 in the first integrand raises these to d^-3/2 and d^-5/2.
    """
    return show(1 / 2 - 1 == -1 / 2) and show(1 / 2 - 2 == -3 / 2) and show(1 / 2 - 2 - 1 == -5 / 2)


@theorem
def j_derivatives_cancel_the_extra_t_derivative_loss():
    """C^m in t costs d^(-5/2-m); d/dj=d d/dt cancels d^m, leaving d^(-5/2)."""
    q = unknown("q", above=0)
    with given(q >= 1, example=[q == 1]):
        return show(q**10 * q**5 == q**15) and show(q**5 <= q**15)


# ---------------------------------------------------------- chart arithmetic


@theorem
def offset_and_preimage_bounds():
    """Nearest-integer offset gives 51/100; |r_j|>=10 and |r|<=2 give h<=251/1000."""
    x, n, e, h = unknown("x"), unknown("n"), unknown("e1"), unknown("h")
    with given(
        x - n <= 1 / 2,
        n - x <= 1 / 2,
        e <= 1 / 100,
        -e <= 1 / 100,
        h >= 0,
        10 * h <= 2 + 51 / 100,
        example=[x == 0, n == 0, e == 0, h == 0],
    ):
        return show(x + e - n <= 51 / 100) and show(n - x - e <= 51 / 100) and show(h <= 251 / 1000)


# ---------------------------------------------------------- named inputs


@theorem
def CH_lambda_field_tameness():
    """CH-lambda/FT: d-free full-polydisc analyticity and bounds of f and Ghat."""
    return sorry("CH-lambda/FT: open field and chart tameness; f-part proved in lambda-tube")


@theorem
def P_HAM_poincare_reduction():
    """P-HAM: the physical Poincare level-set reduction and K=K0(t)+K1(lambda,t)."""
    return sorry("P-HAM: read join, Poincare level-set reduction and frequency decomposition")


@theorem
def TW_data_slow_field_energy_root_and_longitude_rate():
    """TW-data: SLOW, N185-4 and ETA_SMOOTH in d-free C^5 form."""
    return sorry("TW-data: SLOW, N185-4 and ETA_SMOOTH remain read joins")


@theorem
def H_graph_d_uniform_C5_graph():
    """H-graph/I3: d-uniform invariant graph and its C^5 derivative bounds."""
    return sorry("H-graph/I3: open; sibling transport has an unjustified O(E_N) Neumann step")


@theorem
def a_fixed_power_is_absorbed_by_the_exponential():
    """For fixed K and eta>0, p^(-K)<=C exp(eta/p^3) for small p; use exp(x)>=x^r/r!."""
    return sorry("textbook exp(x)>=x^r/r! for x>=0; proof by positivity of the series")


# ---------------------------------------------------------- assembly summary


@theorem
def the_sharper_assembly_holds_given_the_named_inputs():
    """Given CH-lambda, P-HAM, TW-data, H-graph and the exp series, the full-range chart follows."""
    CH_lambda_field_tameness()
    P_HAM_poincare_reduction()
    TW_data_slow_field_energy_root_and_longitude_rate()
    H_graph_d_uniform_C5_graph()
    a_fixed_power_is_absorbed_by_the_exponential()
    return (
        beta_RC_above_6a_is_a_below_two_c0_over_17()
        and at_the_h6_cutoff_all_three_exponents_are_positive()
        and the_homological_equation_cancels_the_oscillation()
        and lambda_freeness_forces_exact_zero_action_drift()
        and the_tau_clock_has_a_d_free_slow_field()
        and the_return_time_denominator_difference()
        and the_apocentre_powers_are_three_halves_and_five_halves()
        and offset_and_preimage_bounds()
    )
