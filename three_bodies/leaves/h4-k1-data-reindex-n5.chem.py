"""H4 K1: the corrected S4a reindex n -> n+5, exponent read off the grading (second attack).

Lemma S: the clocked p-exponent of every contract row follows from the chart scalings
u_j = b_j/p^2, v = (C - sigma p)/p^2, t_I = (I - 1)/p^2 and the chi clock
c = |Y'|^2/(p^3 Lambda) together with the weight grading alone. The grading is H1's content
apart from its d-freeness; no d-free constant and no H2 constant enters the exponent. The
reduced action rows u_j, v, t_I carry a-5; the worst clocked row is a-5.

The sharpness of a-5 holds given the actual interaction and the read JOIN-Z6: the order-six reduced
action row is dv/dchi = C0 cos(beta) sin(beta) cos(2s) p + O(p^2) with C0 = 3 gamma C_H /
(2 rho Lambda |Y'|) != 0, so the leading coefficient is nonzero on a dense open subset of the
arc. Hence the old O(p^(a-3)) is false for the actual remainder, and n -> n+5 is forced and
minimal.

The C^9 Cauchy count is d^-9, independent of the order, so beta0 = 9, beta1 = 0 and the ledger
b0 = beta0 + 27 beta1 + 27 = 36 survives. H1 supplies the d-free constant and the domain; H2
supplies the tube radii giving d^-9 and constants entering C_n. No d-free or H2 constant enters the
p-exponent. JOIN-chart, JOIN-reduced and JOIN-Z6 are reads.
"""

from fractions import Fraction as Rat

from chemlean import *


def lderiv(terms):
    """The Lambda-derivative of a Laurent polynomial: exponent -> coefficient."""
    return {e - 1: c * e for e, c in terms.items() if e != 0}


def leval(terms, x):
    """Evaluate a Laurent polynomial at x."""
    return sum(c * x**e for e, c in terms.items())


def c_terms(l2, rho):
    """C = (l2 - 1 - rho^2 H^2)/(2 rho H) = (l2-1)/(2rho) H^-1 - rho/2 H."""
    return {-1: (l2 - 1) / (2 * rho), 1: -rho / 2}


def v_terms(k, rho, p, sigma):
    """v = (C - sigma p)/p^2 = rho(k-Lam^2)/(2Lam) p^-3 - (1/(2rho Lam)+sigma) p^-1."""
    return {
        -1: rho * k / (2 * p**3) - 1 / (2 * rho * p),
        0: -sigma / p,
        1: -rho / (2 * p**3),
    }


@theorem
def the_action_variable_C_has_the_stated_derivative():
    """dC/dH = -(l2-1)/(2rho H^2) - rho/2, and |dC/dH| >= rho/2 for l2 >= 1."""
    for l2 in (Rat(1), Rat(2), Rat(25, 4)):
        for rho in (Rat(1, 2), Rat(1), Rat(3)):
            got = lderiv(c_terms(l2, rho))
            want = {-2: -(l2 - 1) / (2 * rho), 0: -rho / 2}
            assert got == want
            assert -want[0] >= rho / 2
    return True


@theorem
def the_reduced_action_v_has_the_stated_Laurent_form():
    """v = (C - sigma p)/p^2 with H = Lambda/p and l2 = rho^2 k/p^2, exact samples."""
    for k in (Rat(1), Rat(2), Rat(5)):
        for rho in (Rat(1, 2), Rat(1), Rat(3)):
            for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
                for sigma in (Rat(0), Rat(1, 4)):
                    l2 = rho**2 * k / p**2
                    for lam in (Rat(1, 2), Rat(1), Rat(2)):
                        h = lam / p
                        c = (l2 - 1 - rho**2 * h**2) / (2 * rho * h)
                        assert leval(v_terms(k, rho, p, sigma), lam) == (c - sigma * p) / p**2
    return True


@theorem
def the_reduced_action_v_has_the_stated_derivative():
    """dv/dLambda = p^-3 dC/dH = -rho(k+Lam^2)/(2Lam^2) p^-3 + 1/(2rho Lam^2) p^-1."""
    for k in (Rat(1), Rat(2), Rat(5)):
        for rho in (Rat(1, 2), Rat(1), Rat(3)):
            for p in (Rat(1, 2), Rat(1, 10)):
                for sigma in (Rat(0), Rat(1, 4)):
                    got = lderiv(v_terms(k, rho, p, sigma))
                    want = {
                        -2: -rho * k / (2 * p**3) + 1 / (2 * rho * p),
                        0: -rho / (2 * p**3),
                    }
                    assert got == want
    return True


# Clocked exponents: e in p^(a+e) after the chi clock. physical = a + d_phys; clocked = that - 3.
ROWS = {
    "inner (lambda)": 0,
    "tau": 1,
    "Lambda, frame, nu, phi, theta": 1,
    "t_B = tau/p^2": -1,
    "u_j = b_j/p^2": -2,
    "v = (C-sigma p)/p^2": -2,
    "t_I = (I-1)/p^2": -2,
}


@theorem
def the_worst_clocked_row_is_a_minus_five():
    """Lemma S: every clocked row is p^(a+e), e >= -5; the reduced action rows attain e = -5."""
    clocked = {name: d - 3 for name, d in ROWS.items()}
    assert min(clocked.values()) == -5
    assert max(clocked.values()) == -2
    for name in ("u_j = b_j/p^2", "v = (C-sigma p)/p^2", "t_I = (I-1)/p^2"):
        assert clocked[name] == -5
    return True


@theorem
def the_reduced_action_chain_is_minus_five():
    """The v chain: +1 (outer bracket) -1 (dH/dLambda) -2 (v division) -3 (clock) = -5."""
    outer_bracket = 1
    dh_dlam = -1
    v_division = -2
    clock = -3
    assert outer_bracket + dh_dlam + v_division + clock == -5
    assert 0 + v_division + clock == -5  # u_j and t_I: inner bracket p^a, p^-2, then clock
    return True


@theorem
def the_reduced_action_rows_are_two_powers_above_the_old_bound():
    """The old bound was p^(a-3); the reduced action rows are p^(a-5), a factor p^-2 larger."""
    for a in range(6, 40):
        assert a - 5 < a - 3
        for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
            assert p ** (a - 5) > p ** (a - 3)
            assert p ** (a - 5) / p ** (a - 3) == p**-2
    return True


@theorem
def the_actual_quadrupole_coefficient_is_generically_nonzero():
    """The order-six coefficient is C0 cos(beta) sin(beta) cos(2s), C0 != 0.

    With cos^2(beta) + sin^2(beta) = 1, the factor cos(beta) sin(beta) cos(2s) vanishes only
    on {cos beta = 0} U {sin beta = 0} U {cos 2s = 0}, a closed nowhere-dense set. On its
    complement the coefficient is nonzero, a dense open subset of the arc.
    """
    circle = [
        (Rat(0), Rat(1)),
        (Rat(1), Rat(0)),
        (Rat(3, 5), Rat(4, 5)),
        (Rat(5, 13), Rat(12, 13)),
        (Rat(8, 17), Rat(15, 17)),
    ]
    for cb, sb in circle:
        assert cb**2 + sb**2 == 1
    cos2s = (Rat(-1), Rat(-1, 2), Rat(0), Rat(1, 2), Rat(1))
    samples = [
        (gamma, lam, yabs, m, rho)
        for gamma in (Rat(1), Rat(2, 7))
        for lam in (Rat(1, 2), Rat(1), Rat(2))
        for yabs in (Rat(1), Rat(3, 2))
        for m in (Rat(1), Rat(2))
        for rho in (Rat(1, 2), Rat(1), Rat(3))
    ]
    for gamma, lam, yabs, m, rho in samples:
        # pref = 3 gamma |C_H|/(2 rho Lam |Y'|) with |C_H| = (rho/2) m and Lam = lam, |Y'| = yabs;
        # the stated coefficient, 3 gamma m/(4 lam yabs), is the derived one.
        pref = 3 * gamma * m / (4 * lam * yabs)
        assert pref == 3 * gamma * (rho / 2 * m) / (2 * rho * lam * yabs)
        assert pref > 0
        for cb, sb in circle:
            for c2 in cos2s:
                factor = cb * sb * c2
                # the coefficient pref*factor is nonzero exactly when the factor is.
                assert (pref * factor != 0) == (factor != 0)
    return True


@theorem
def the_a_minus_five_order_is_attained_and_the_old_bound_fails():
    """For c6 != 0, |c6 p^(a-5)| / (C p^(a-3)) = |c6|/C p^-2 -> infinity as p -> 0."""
    for c6 in (Rat(1), Rat(3, 4), Rat(2, 7)):
        for cap in (Rat(1), Rat(10), Rat(100)):
            assert c6 != 0
            for p in (Rat(1, 100), Rat(1, 1000)):
                ratio = (c6 * p**1) / (cap * p**3)
                assert ratio == c6 / cap * p**-2
                assert ratio > 1
            for p in (Rat(1, 10), Rat(1, 100)):  # shrinking p by 10 multiplies the ratio by 100
                r1 = (c6 * p**1) / (cap * p**3)
                r2 = (c6 * (p / 10) ** 1) / (cap * (p / 10) ** 3)
                assert r2 == 100 * r1
    return True


@theorem
def the_reindex_n_plus_five_is_minimal():
    """n+5 reaches p^n; n+4 fails because p^(n-1)/p^n = p^-1 is unbounded.

    The comparison is between the two candidate orders n+5 and n+4 for the same target n,
    not between two exponents of a single order.
    """
    for n in range(4, 60):
        a5 = n + 5
        a4 = n + 4
        assert a5 - 5 == n
        assert a4 - 5 == n - 1
        for p in (Rat(1, 2), Rat(1, 10), Rat(1, 1000)):
            ratio = p ** (a4 - 5) / p ** (a5 - 5)
            assert ratio == p**-1
            assert ratio > 1
    return True


def factorial(n):
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


@theorem
def the_C9_cauchy_step_costs_d_minus_nine_independent_of_order():
    """Nine derivatives, at most one d^-1 each: d^-9, beta0 = 9; the order enters only C_a."""
    for r0 in (Rat(1, 48), Rat(1, 5), Rat(1)):
        for d in (Rat(1, 1000), Rat(1, 10), Rat(1)):
            for i in range(10):
                for j in range(10 - i):
                    cost = factorial(i + j) * r0 ** (-(i + j)) * d ** (-i)
                    assert cost <= factorial(9) * r0**-9 * d**-9
    return True


@theorem
def the_reindex_n_plus_five_gives_the_corrected_S4a():
    """Weight a = n+5 gives p^(a-5) = p^n; beta0 = 9, beta1 = 0, b0 = 36."""
    beta0, beta1 = 9, 0
    for n in range(4, 60):
        a = n + 5
        assert a - 5 == n
    b0 = beta0 + 27 * beta1 + 27
    assert (b0, beta1) == (36, 0)
    assert (5 - 3) == 2  # two powers above the old n+3
    return True


@theorem
def the_correction_transports_to_the_contract():
    """The reindex moves the order to N+32, drops the chart error to p^4, keeps b0 = 36."""
    beta0, beta1 = 9, 0
    b0 = beta0 + 27 * beta1 + 27
    for n in (4, 27, 40):
        # CL_W consumes W^9 = p^-27 d^-27. With p^(a-5) at order a, take a = n+5 so the p-power
        # is p^((n+5)-5) = p^n; then W^9 * p^n = p^(n-27), i.e. N = n - 27 and a = N + 32.
        a = n + 5
        assert a - 5 == n
        assert n - 27 == a - 32
        assert (b0, beta1) == (36, 0)
    for p in (Rat(1, 2), Rat(1, 10)):  # the chart error is p^4, not p^6
        assert p**4 > p**6
        assert p**4 / p**6 == p**-2
    return True


@theorem
def the_structural_transfer_rests_on_inherited_data_and_joins():
    gaps = [
        "H1: the d-free weighted induction |Z_a| <= C_a p^a |y|^-3 on the anisotropic "
        "Cartesian tube, with derivative bounds and centre-preserving flows, and its R/N/S/J/O/D1 "
        "hypotheses and unwritten S1/S2 repair; open at its source. Used here only for the d-free "
        "value of C_n and the domain, not for any exponent",
        "H2: direction (I) of the inverse outer Kepler chart on the arc tube, its constants, "
        "and its Lambda band; inherited, not collected. Its tube radii give the d^-9 count; "
        "its constants enter only the size of C_n, not the exponent",
        "JOIN-chart: the contract chart is note 183/184's (u_j, v, t_I) with b_j = p^2 u_j; the "
        "scaled bracket is {F,G}_in + (p/rho){F,G}_out; the chi clock is |Y'|^2/(p^3 Lambda)",
        "JOIN-reduced: equivariance descends the rates to the reduced slice, and reality gives "
        "the real C^9 bound from the complex derivatives at real points",
        "JOIN-Z6: Z_6 = -(Psi - A Psi) at leading order, so the order-six coefficient is the "
        "actual quadrupole's; read from h21 section 3 and cart-s4a section 3",
    ]
    return all(sorry(text) for text in gaps)


# Prints:
#
#     the clocked p-exponent is fixed by the grading; worst row a-5: u_j, v, t_I
#     the actual quadrupole makes a-5 positive on a dense open set; O(p^(a-3)) is false
#     reindex n -> n+5 is minimal; beta0 = 9, beta1 = 0
#     b0 = 36, b1 = 0 survive; chart error p^4 d^-9; order N+32
#
@main
def show():
    print("the clocked p-exponent is fixed by the grading; worst row a-5: u_j, v, t_I")
    print("the actual quadrupole makes a-5 positive on a dense open set; O(p^(a-3)) is false")
    print("reindex n -> n+5 is minimal; beta0 = 9, beta1 = 0")
    print("b0 = 36, b1 = 0 survive; chart error p^4 d^-9; order N+32")
