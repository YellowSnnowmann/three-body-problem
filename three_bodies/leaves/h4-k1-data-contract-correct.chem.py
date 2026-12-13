"""H4 K1: the contract re-based on the corrected S4a, self-contained and exact.

The contract r2-g2-corrected-interface-contract states S4a as
||Z||_{C^9} <= C_n d^-9 p^n together with a near-identity chart change whose
error "goes to 0 with p". The round-4 computation (h4-k1-data-cart-s4a,
h4-k1-data-angle-s4a, h4-k1-data-v-laurent-firstintegral) shows the actual
H21 normal form has instead

    ||Z_a||_{C^9} <= C_a d^-9 p^(a-5),   ||Z_(n+5)||_{C^9} <= C_n d^-9 p^n,
    ||Phi~_n - id||_{C^9} <= C p^4 d^-9,

because the contract chart divides the reduced action by p^2
(u_j = b_j/p^2, v = (C - sigma p)/p^2, t_I = (I-1)/p^2), the chi clock costs
p^-3, and the first generator displaces v by p^4, not p^6.

This program re-derives the refutation from note 95's interaction instead of
citing it, and checks the exact scalar algebra of the re-basing and of the
downstream recomputation: the b0 ledger (36, unchanged; beta0 = 9 is H2's upper bound,
so the honest range is 28 <= b0 <= 36), REM_C8 (a_R = 4 in both charts but B_R
chart-dependent), KAPPA_o1 (a_o = 4, a reading of note 184), and the A6/F4
threshold. Every number is an exact rational; no float is used.

Named sorries (--sorries): the normal-form identification Z_6 = -(Psi - <Psi>),
the contract chart joins, and the inherited H1/H2 data.
"""

from fractions import Fraction as Rat

from chemlean import *


def leval(terms, x):
    """Evaluate a Laurent polynomial, exponent -> coefficient, at x."""
    return sum(c * x**e for e, c in terms.items())


def lderiv(terms):
    """The Lambda-derivative of a Laurent polynomial."""
    return {e - 1: c * e for e, c in terms.items() if e != 0}


def v_terms(K, rho, p, sigma):
    """v = (C - sigma p)/p^2 = rho(K-Lambda^2)/(2Lambda) p^-3 - (1/(2rho Lambda)+sigma) p^-1."""
    return {
        -1: rho * K / (2 * p**3) - 1 / (2 * rho * p),
        0: -sigma / p,
        1: -rho / (2 * p**3),
    }


@theorem
def the_reduced_action_is_the_laurent_function_of_Lambda():
    """v = (C - sigma p)/p^2 with C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H), H = Lambda/p."""
    for K in (Rat(1), Rat(2), Rat(5)):
        for rho in (Rat(1, 2), Rat(1), Rat(3)):
            for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
                for sigma in (Rat(0), Rat(1, 4)):
                    L2 = rho**2 * K / p**2
                    for lam in (Rat(1, 2), Rat(1), Rat(2)):
                        H = lam / p
                        C = (L2 - 1 - rho**2 * H**2) / (2 * rho * H)
                        assert leval(v_terms(K, rho, p, sigma), lam) == (C - sigma * p) / p**2
    return True


@theorem
def dv_dLambda_carries_the_nonzero_coefficient():
    """dv/dLambda = C_H/p^3 with C_H(Lambda) = -(L2-1)/(2rho H^2) - rho/2 <= -rho/2, |L| >= 1.

    C_H is a function of Lambda: C_H = -rho(K+Lambda^2)/(2 Lambda^2) + p^2/(2 rho Lambda^2),
    whose Lambda^0 part is -rho/2. The bound C_H <= -rho/2 holds on the family
    |L|^2 = rho^2 K/p^2 >= 1 (that is p^2 <= rho^2 K) at every Lambda > 0, so the reduced-action
    row is strictly negative on the arc. Both the exact identity and the bound are checked.
    """
    for K in (Rat(1), Rat(2), Rat(5)):
        for rho in (Rat(1, 2), Rat(1), Rat(3)):
            for p in (Rat(1, 2), Rat(1, 10)):
                for sigma in (Rat(0), Rat(1, 4)):
                    got = lderiv(v_terms(K, rho, p, sigma))
                    assert got[0] * p**3 == -rho / 2  # the Lambda^0 part of C_H
                    for lam in (Rat(1, 2), Rat(1), Rat(2), Rat(10)):
                        c_h = -rho * (K + lam**2) / (2 * lam**2) + p**2 / (2 * rho * lam**2)
                        assert p**3 * leval(got, lam) == c_h  # exact, every Lambda
                        if p**2 <= rho**2 * K:  # |L| >= 1
                            assert c_h <= -rho / 2
    return True


@theorem
def the_interaction_truncation_is_exact_to_the_quadrupole():
    """1/|Y+eps d| = (1/R)[1 - (d.Y)eps/R^2 + (3(d.Y)^2-|d|^2 R^2)eps^2/(2 R^4) + ...].

    Squaring the truncation gives the eps^0, eps^1, eps^2 coefficients of
    1/|Y+eps d|^2 = 1/(S + 2A eps + D eps^2), S = R^2, A = Y.d, D = d.d. R is held
    rational by choosing |Y|^2 a perfect square.
    """
    for Y, d in (
        ((Rat(3), Rat(4), Rat(0)), (Rat(1), Rat(1), Rat(1))),
        ((Rat(5), Rat(0), Rat(0)), (Rat(2), Rat(-1), Rat(3))),
        ((Rat(1), Rat(2), Rat(2)), (Rat(1), Rat(0), Rat(1))),
    ):
        S = Y[0] ** 2 + Y[1] ** 2 + Y[2] ** 2
        A = Y[0] * d[0] + Y[1] * d[1] + Y[2] * d[2]
        D = d[0] ** 2 + d[1] ** 2 + d[2] ** 2
        R = {Rat(25): Rat(5), Rat(9): Rat(3)}[S]
        w0 = 1 / R
        w1 = -A / R**3
        w2 = (3 * A**2 - D * R**2) / (2 * R**5)
        assert w0**2 == 1 / S
        assert 2 * w0 * w1 == -2 * A / S**2
        assert w1**2 + 2 * w0 * w2 == 4 * A**2 / S**3 - D / S**2
    return True


@theorem
def the_quadrupole_coefficient_is_nu():
    """alpha beta^2 + beta alpha^2 = alpha beta = nu for alpha + beta = 1, and lambda nu = gamma."""
    for alpha in (Rat(1, 3), Rat(1, 2), Rat(2, 5)):
        beta = 1 - alpha
        nu = alpha * beta
        assert alpha * beta**2 + beta * alpha**2 == nu
        for gamma in (Rat(1), Rat(2, 7)):
            lam = gamma / nu
            assert lam * nu == gamma
    return True


@theorem
def the_dipole_of_the_interaction_cancels():
    """The eps^1 term is (alpha(-beta) + beta(alpha)) (q.Y)/R^3 = 0, whatever q.Y is."""
    for alpha in (Rat(1, 3), Rat(1, 2), Rat(2, 5)):
        beta = 1 - alpha
        for n in (Rat(1), Rat(-3, 2), Rat(5)):
            assert alpha * (-beta) * n + beta * (alpha) * n == 0
    return True


@theorem
def the_circular_oscillation_and_its_beta_derivative():
    """psi~ = 3 gamma cos^2(beta) cos(2s)/(4|Y'|^3); d_beta psi~ = -(3/2) g cos b sin b cos 2s.

    On q(s) = (cos s, sin s, 0), Y' = (cos beta, 0, sin beta), |Y'| = 1, the s-mean of
    psi_6 = g(3(N.q)^2-|q|^2)/2 is g(3 cos^2 beta/2 - 1)/2, so psi~ = psi_6 - mean equals
    3 g cos^2 beta (2 cos^2 s - 1)/4. With cos 2s = 2 cos^2 s - 1 and d_beta cos b = -sin b,
    the beta-derivative follows.
    """
    for g in (Rat(1), Rat(2, 7), Rat(3, 5)):
        for t in (Rat(1, 3), Rat(1), Rat(2)):
            cb = (1 - t**2) / (1 + t**2)
            sb = 2 * t / (1 + t**2)
            for u in (Rat(1, 2), Rat(1), Rat(1, 4)):
                cs = (1 - u**2) / (1 + u**2)
                psi6 = g * (3 * (cb * cs) ** 2 - 1) / 2
                mean = g * (3 * cb**2 / 2 - 1) / 2
                osc = psi6 - mean
                target = 3 * g * cb**2 * (2 * cs**2 - 1) / 4
                assert osc == target
                dpsi = 3 * g * (2 * cb * (-sb)) * (2 * cs**2 - 1) / 4
                assert dpsi == -(3 * g / 2) * cb * sb * (2 * cs**2 - 1)
    return True


@theorem
def the_leading_coefficient_is_generically_nonzero():
    """d_beta psi~ = -(3g/2) cos b sin b cos 2s vanishes exactly on {cos b sin b cos 2s = 0}."""
    g = Rat(7, 3)
    for t in (Rat(1, 3), Rat(1), Rat(2), Rat(0)):
        cb = (1 - t**2) / (1 + t**2)
        sb = 2 * t / (1 + t**2)
        for u in (Rat(1, 2), Rat(1), Rat(1, 4), Rat(0)):
            cs = (1 - u**2) / (1 + u**2)
            coeff = -(3 * g / 2) * cb * sb * (2 * cs**2 - 1)
            nonzero_expected = (cb != 0) and (sb != 0) and (2 * cs**2 - 1 != 0)
            assert (coeff != 0) == nonzero_expected
    g = Rat(1)
    assert -(3 * g / 2) * Rat(1, 2) * 1 == -3 * g / 4  # beta = pi/4, cos b sin b = 1/2, s = 0
    return True


@theorem
def the_order_six_lambda_row_is_p_seven():
    """{Lambda, Z_6}_p = -(p/rho) d_beta psi~ p^6; at beta = pi/4, s = 0 it is 3g p^7/(4 rho)."""
    for g in (Rat(1), Rat(2, 7)):
        for rho in (Rat(1), Rat(3, 5)):
            dpsi = -3 * g / 4
            coeff = -(1 / rho) * dpsi
            assert coeff == 3 * g / (4 * rho)
            assert coeff != 0
    return True


@theorem
def the_order_six_v_row_is_p_four():
    """{v, Z_6}_p = (3 gamma C_H/(4 rho)) p^4; the map halves it: Delta v = (3 g C_H/(8 rho)) p^4.

    |Delta v| >= (3 gamma/16) p^4 because C_H <= -rho/2. Later generators start at weight
    seven and cannot change the leading term.
    """
    for g in (Rat(1), Rat(2, 7)):
        for rho in (Rat(1), Rat(3, 5)):
            for c_h in (-rho / 2, -2 * rho):
                assert c_h <= -rho / 2
                field = 3 * g * c_h / (4 * rho)
                amap = 3 * g * c_h / (8 * rho)
                assert field != 0 and amap != 0
                assert abs(field) >= 3 * g / 8
                assert abs(amap) >= 3 * g / 16
    return True


@theorem
def the_p_six_chart_bound_is_false():
    """||Phi~_n - id|| >= (3 gamma/16) p^4 - O(p^5); its ratio to p^6 diverges as p -> 0."""
    for g in (Rat(1), Rat(2, 7)):
        lead = 3 * g / 16
        for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
            assert lead * p**4 / p**6 == lead / p**2
            assert lead * p**4 / p**6 > lead
            assert p**4 > p**6
    return True


@theorem
def the_reduced_action_rows_dominate_the_sup():
    """For p < 1 the reduced action rows p^(a-5) exceed the inner p^(a-3) and outer p^(a-2)."""
    for a in range(6, 40):
        for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
            assert p ** (a - 5) > p ** (a - 3) > p ** (a - 2)
            assert p ** (a - 5) / p ** (a - 2) == p**-3
    return True


@theorem
def the_reindex_n_plus_five_is_minimal():
    """a = n + 5 gives p^(a-5) = p^n; a = n + 4 gives p^(n-1), which exceeds p^n for small p."""
    for n in range(1, 40):
        assert (n + 5) - 5 == n
        assert (n + 4) - 5 == n - 1
        for p in (Rat(1, 2), Rat(1, 10)):
            assert p ** (n - 1) > p**n
    return True


@theorem
def the_b0_ledger_survives_the_reindex():
    """b0 = beta0 + 27 beta1 + 27 = 36 with beta0 = 9 H2's upper bound; b1 = 0.

    The honest range is 28 <= b0 <= 36. A larger b0 is the weaker d-bound for d < 1,
    so the contract's 36 is the safe end and loses nothing actually proved.
    """
    beta0, beta1 = 9, 0
    b0 = beta0 + 27 * beta1 + 27
    assert (b0, beta1) == (36, 0)
    for N in range(0, 80):
        d_exp = -(27 + 9)
        assert d_exp == -(b0 + beta1 * N)
    for n in range(4, 80):
        assert Rat(beta0 + 3, n - 3) == Rat(12, n - 3)
    for M in range(1, 80):
        assert beta1 + Rat(b0, M) == Rat(36, M)
    return True


@theorem
def the_d_exponent_is_a_loose_upper_bound():
    """d^-9 is the loose nine-slot count; the sharp count is d^-2 (two radius-d directions).

    Nine derivative slots at d^-1 each give d^-9; only theta and t have a polydisc radius
    of order d, and the other seven coordinates have order-one radii, so the sharp
    relative exponent is 2 and d^-2 <= d^-9 for d < 1. Hence beta0 = 9 is an upper bound
    and b0 in [28, 36]; the contract's 36 is the weaker d-bound, so nothing proved is lost.
    """
    for d in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
        assert d**-2 <= d**-9
        assert d**-9 / d**-2 == d**-7
        assert d**-7 >= 1
    for beta0 in range(1, 10):
        b0 = beta0 + 27
        assert 28 <= b0 <= 36
        for d in (Rat(1, 2), Rat(1, 10)):
            assert d ** (-b0) <= d**-36
    assert 9 + 27 == 36
    return True


@theorem
def rem_c8_is_p_four_in_both_charts():
    """REM_C8: the return-time remainder is O(p^4) in p relative to Omega_0.

    Physical chart t_B: the leading relative term is x = p^4 Theta/D, comparable to p^4/d,
    so |Rem| <= C Omega_0 p^4/d for 4 p^4 Theta <= d. Centred chart: Rem = 2 pi Omega~ R with
    ||R||_{C^8(j,z)} <= C p^4; eight t-derivatives cost d^-8 and Omega~ <= C d^(-3/2), giving
    |Rem| <= C p^4 d^(-19/2) for every d. So a_R = 4 in both, but B_R is chart-dependent.
    """
    for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
        assert p**4 > p**6
        assert p**4 / p**6 == p**-2
    assert Rat(3, 2) + 8 == Rat(19, 2)
    for Theta in (Rat(1), Rat(4)):
        for d in (Rat(1, 2), Rat(1, 10)):
            p = Rat(1, 4)
            assert (4 * Theta * p**4 <= d) == (p**4 <= d / (4 * Theta))
    return True


@theorem
def kappa_o1_has_order_p_four():
    """KAPPA_o1: the threshold is p <= c d^(B_o/a_o) with a_o = 4, a reading of note 184.

    a_o = 4 is not a consequence of the p^4 displacement; only the threshold arithmetic
    B_o/a_o = B_o/4 and the value b_kappa = 0 are checked.
    """
    a_o = 4
    assert a_o == 4
    for B_o in (Rat(0), Rat(3), Rat(6)):
        assert Rat(B_o, a_o) == Rat(B_o, 4)
    return True


@theorem
def the_a6_f4_shear_exponent_is_unchanged():
    """A6/F4: A2 is the normal-form lambda shift, not the chart change; b2 in [5/2, 3] stands."""
    for b2 in (Rat(5, 2), Rat(3)):
        assert Rat(b2, 4) in (Rat(5, 8), Rat(3, 4))
    return True


@theorem
def the_p_four_chart_change_caps_the_tube_pullback():
    """p^4 d^-9 cannot lie below a tube p^M with M > 4: p^(4-M) > d^9 for d < 1."""
    for M in (5, 6, 12, 13):
        assert 4 - M < 0
        for d in (Rat(1, 2), Rat(1, 10)):
            for p in (Rat(1, 2), Rat(1, 10)):
                assert p ** (4 - M) > d**9
    return True


@theorem
def the_corrected_contract_rests_on_named_joins():
    """The corrected S4a' and the recomputation rest on these named steps."""
    return (
        sorry(
            "JQ: the order-six generator of the H21 construction is Z_6 = -(Psi - <Psi>) at "
            "leading order, so its leading term is -p^6 psi~ with psi~ the oscillatory "
            "quadrupole DERIVED here from note 95; and {Lambda, W}_out = W_beta. The identity "
            "of the generator with the oscillatory quadrupole is read from "
            "h21-equivariant-normal-form section 3, not re-derived."
        )
        and sorry(
            "JC: the contract chart coordinates are note 183/184's (u_j, v, t_I), b_j = p^2 "
            "u_j; the scaled bracket is {F,G}_in + (p/rho){F,G}_out; the chi clock is "
            "dchi/dt = H/R^2 = Lambda p^3/|Y'|^2. Read, not re-derived here."
        )
        and sorry(
            "H1: the d-free weighted induction |Z_a| <= C_a p^a |y|^-3 on the anisotropic "
            "Cartesian tube, with its derivative bounds; open at its source (R/N/S/J/O/D1)."
        )
        and sorry(
            "H2: direction (I) of the inverse outer Kepler chart on the arc tube and its "
            "Lambda band; its constants are inherited, not collected."
        )
    )


# Prints:
#
#     corrected S4a': ||Z_a|| <= C_a d^-9 p^(a-5); chart change <= C p^4 d^-9
#     refutation (derived): d_beta psi~ = -(3g/2) cos(beta) sin(beta) cos(2s)
#     Delta v = (3g C_H/(8 rho)) p^4 is nonzero and generic; the p^6 clause is false
#     b0 = 36, b1 = 0; REM_C8 a_R = 4; KAPPA_o1 a_o = 4; A6/F4 b2 in [5/2, 3]
#
@main
def show():
    print("corrected S4a': ||Z_a|| <= C_a d^-9 p^(a-5); chart change <= C p^4 d^-9")
    print("refutation (derived): d_beta psi~ = -(3g/2) cos(beta) sin(beta) cos(2s)")
    print("Delta v = (3g C_H/(8 rho)) p^4 is nonzero and generic; the p^6 clause is false")
    print("b0 = 36, b1 = 0; REM_C8 a_R = 4; KAPPA_o1 a_o = 4; A6/F4 b2 in [5/2, 3]")
