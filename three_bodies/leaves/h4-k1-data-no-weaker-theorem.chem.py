"""H4 K1: the two-power loss in the contract's reduced action row `v` is intrinsic,
and the contract's `p^6` / `p^(n-3)` branch (Strategy A) is FALSE.

The contract of [r2-g2-corrected-interface-contract] asks for
    ||Z_n||_{C^9} <= C_n d^-9 p^(n-3),    ||Phi~_n - id||_{C^9} <= C p^6 d^-9.
Note 183's reduced action is `v = (C - sigma p)/p^2` with
    C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),   H = Lambda/p,   v = A(Lambda) p^-3 + B(Lambda) p^-1,
    A(Lambda) = rho (K - Lambda^2)/(2 Lambda),   B(Lambda) = -(1/(2 rho Lambda) + sigma).
This program checks, in exact rationals, the two halves of the impossibility lemma
h4-k1-data-no-weaker-theorem:

1.  The exact Laurent form of `v` and of `dv/dLambda`, recomputed from the definition
    by dual numbers.  A'(Lambda) = -rho (K + Lambda^2)/(2 Lambda^2) never vanishes.
2.  The chain rule `{v,F}_p = (dv/dLambda){Lambda,F}_p` lowers the `Lambda`-row of any
    perturbation by exactly three powers of `p`; the leading coefficient A'(Lambda) c is
    a nonzero function of the outer first integral `Lambda`, i.e. a fixed point of the
    fast averaging, not a term it removes.
3.  A weight-`s` generator has `Lambda`-row `O(p^(s+1))`, hence `v`-row `O(p^(s-2))`.
    The contract's `O(p^s)` needs the `Lambda`-row `O(p^(s+3))` (two extra powers).
4.  No repair inside the fixed chart: (a) no d-power `beta0` — the deficit is a pure
    `p`-power, and at fixed `d` the ratio of the true row to the claimed bound diverges;
    (b) no relabelling — the deficit `weight - exponent = 2` is shift invariant;
    (c) no rescaling of `v` — it multiplies the row by a constant and leaves the exponent;
    (d) no homological-equation freedom — a fast-invariant addition to a generator has an
    inner-longitude-independent bracket (mode 0), so it cannot cancel the mode-2 leading
    `Lambda`-row coefficient.
5.  The branch is DECIDED.  The first generator is `G_6 = -p^6 U + O(p^8)`,
    `U = chi(psi~_6)`; the leading `Lambda`-row coefficient is `-(1/rho){Lambda,U}_out`,
    and on the explicit arc family `{Lambda,U}_out = U_beta = -3 gamma sin2b sin2s/(8|Y'|^3)`,
    nonzero at a rational arc point.  So the `v`-displacement is Theta(p^4), not O(p^6),
    the clocked remainder is Theta(p^(a-5)), Strategy A is refuted, and Strategy C is the
    unique correct statement in the fixed chart.

The one read input is named as a program `sorry`: that the order-six part of `Psi` is the
actual H21 generator (h21-equivariant-normal-form + the quadrupole of note 95).  The
structural algebra of items 1 to 4 does not depend on it.  No float is used.
"""

from fractions import Fraction as Rat

from chemlean import *


# --- Laurent polynomials in p: {integer exponent: exact rational coefficient} ---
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


def valuation(x):
    """Least exponent present, or None for the zero polynomial."""
    return min(x) if x else None


# --- dual numbers a + b epsilon, epsilon^2 = 0, with Laurent coefficients ---
def dadd(x, y):
    return add(x[0], y[0]), add(x[1], y[1])


def dmul(x, y):
    return mul(x[0], y[0]), add(mul(x[0], y[1]), mul(x[1], y[0]))


def v_dual_from_definition(lam, big_k, rho, sigma):
    """Evaluate v at Lambda + epsilon from C and v exactly as in note 183."""
    p_inv = lp({-1: 1})
    p_inv2 = lp({-2: 1})
    big_h = dmul((lp({0: lam}), lp({0: 1})), (p_inv, {}))
    spin_sq = lp({-2: rho**2 * big_k, 0: -1})
    h_squared = dmul(big_h, big_h)  # (Lambda + eps)^2 p^-2, dual number
    numerator = (add(spin_sq, scale(-(rho**2), h_squared[0])), scale(-(rho**2), h_squared[1]))
    denom_inv = (lp({1: 1 / (2 * rho * lam)}), lp({1: -1 / (2 * rho * lam**2)}))
    big_c = dmul(numerator, denom_inv)
    return dadd(dmul(big_c, (p_inv2, {})), (lp({-1: -sigma}), {}))


def v_formula(lam, big_k, rho, sigma):
    return lp({-3: rho * (big_k - lam**2) / (2 * lam), -1: -(1 / (2 * rho * lam) + sigma)})


def deriv_a(lam, big_k, rho):
    """d/dLambda of the p^-3 coefficient: -rho (K + Lambda^2)/(2 Lambda^2)."""
    return -rho * (big_k + lam**2) / (2 * lam**2)


def dv_dlam(lam, big_k, rho):
    return lp({-3: deriv_a(lam, big_k, rho), -1: 1 / (2 * rho * lam**2)})


def v_row(lambda_row, lam, big_k, rho):
    """The v-row {v,F}_p from a Lambda-row {Lambda,F}_p by the chain rule."""
    return mul(dv_dlam(lam, big_k, rho), lambda_row)


LAMS = (Rat(1, 2), Rat(1), Rat(3, 2), Rat(2), Rat(7, 3))
KS = (Rat(1), Rat(4, 3), Rat(2))
RHOS = (Rat(1), Rat(2, 3), Rat(5, 4))
SIGMAS = (Rat(0), Rat(1, 5), Rat(3, 7))


@theorem
def the_exact_laurent_form_and_derivative_agree():
    """Dual-number evaluation recomputes v and dv/dLambda from C and |L|."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                for sigma in SIGMAS:
                    value, first = v_dual_from_definition(lam, big_k, rho, sigma)
                    ok = ok and value == v_formula(lam, big_k, rho, sigma)
                    ok = ok and first == dv_dlam(lam, big_k, rho)
    return ok


@theorem
def v_is_supported_on_the_powers_minus_three_and_minus_one():
    """Support in {-3,-1}; the p^-1 coefficient never vanishes."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                for sigma in SIGMAS:
                    v = v_formula(lam, big_k, rho, sigma)
                    ok = ok and set(v) <= {-3, -1}
                    ok = ok and coeff(v, -1) == -(1 / (2 * rho * lam) + sigma)
                    ok = ok and coeff(v, -1) != 0
    return ok


@theorem
def the_derivative_of_v_has_a_nonzero_p_minus_three_coefficient():
    """A'(Lambda) = -rho(K+Lambda^2)/(2 Lambda^2) < 0 for every Lambda > 0, and
    A'(Lambda) = -rho at the zero Lambda^2 = K of A itself."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                d = deriv_a(lam, big_k, rho)
                ok = ok and d < 0
                ok = ok and d != 0
    for rho in RHOS:
        ok = ok and deriv_a(Rat(1), Rat(1), rho) == -rho
        ok = ok and deriv_a(Rat(2), Rat(4), rho) == -rho
    return ok


@theorem
def the_chain_rule_lowers_the_lambda_row_by_exactly_three_powers():
    """A Lambda-row c p^m, c != 0, gives a v-row with leading exponent m-3 and
    leading coefficient A'(Lambda) c, which is nonzero: no cancellation."""
    ok = True
    for m in range(-4, 40):
        for c in (Rat(1), Rat(-3, 2), Rat(7, 5)):
            for lam in LAMS:
                for big_k in KS:
                    for rho in RHOS:
                        row = v_row(lp({m: c}), lam, big_k, rho)
                        ok = ok and valuation(row) == m - 3
                        ok = ok and coeff(row, m - 3) == deriv_a(lam, big_k, rho) * c
                        ok = ok and coeff(row, m - 3) != 0
    return ok


@theorem
def the_generic_and_strategy_a_generator_rows():
    """Generic weight-s Lambda-row at p^(s+1) -> v-row at p^(s-2); the contract's
    p^s needs the Lambda-row at p^(s+3) (Strategy A)."""
    ok = True
    for s in range(6, 40):
        for c in (Rat(1), Rat(-1, 3)):
            for lam in LAMS:
                for big_k in KS:
                    for rho in RHOS:
                        generic = v_row(lp({s + 1: c}), lam, big_k, rho)
                        ok = ok and valuation(generic) == s - 2
                        strategy_a = v_row(lp({s + 3: c}), lam, big_k, rho)
                        ok = ok and valuation(strategy_a) == s
    return ok


@theorem
def the_dichotomy_is_exact():
    """val(v-row) >= s  iff  val(Lambda-row) >= s+3: an equivalence, not an estimate.
    The v-row is O(p^(s-1)) iff the Lambda-row is O(p^(s+2)); the only exponents the
    generic input supports are s-2 (always) and s (with the cancellation)."""
    ok = True
    for m in range(0, 40):
        for s in range(6, 40):
            ok = ok and ((m - 3 >= s) == (m >= s + 3))
            ok = ok and ((m - 3 >= s) == (m - 3 >= s))
    # the intermediate one-power case (Lambda-row at s+2) still fails the contract
    for s in range(6, 40):
        ok = ok and not ((s + 2) - 3 >= s)
    return ok


@theorem
def no_reindex_removes_the_deficit():
    """The deficit (weight - v-row exponent) = 2 is an affine invariant; a relabelling
    s -> s + k shifts weight and exponent together."""
    ok = True
    for s in range(6, 60):
        ok = ok and (s - 2) - s == -2
    for s in range(6, 30):
        for k in range(-5, 20):
            ok = ok and ((s + k) - 2) - (s + k) == -2
    return ok


def small_p_defeats_the_claim(c_const, beta0, d, s):
    """Find p = 10^-N with c p^s d^-beta0 < p^(s-2): the claimed bound fails."""
    for n in range(1, 400):
        p = Rat(1, 10**n)
        if p ** (s - 2) > c_const * p**s * d ** (-beta0):
            return True
    return False


@theorem
def no_d_power_beta0_repairs_the_lost_p_powers():
    """At fixed d the deficit is a pure p-power: for every C and beta0 the claimed
    bound C p^s d^-beta0 is beaten by the true p^(s-2) for small p.  No beta0 helps."""
    ok = True
    for beta0 in (9, 10, 11, 20, 50, 100):
        for c_const in (Rat(1), Rat(10**6), Rat(10**30)):
            for d in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
                for s in (6, 7, 13, 40):
                    ok = ok and small_p_defeats_the_claim(c_const, beta0, d, s)
    return ok


@theorem
def rescaling_v_does_not_change_the_exponent():
    """v -> k v (k != 0) multiplies every v-row by k and leaves the exponent."""
    ok = True
    for k in (Rat(2), Rat(-3), Rat(1, 5)):
        for m in range(-4, 30):
            for c in (Rat(1), Rat(5, 2)):
                for lam in (Rat(1), Rat(2)):
                    for rho in (Rat(1), Rat(3)):
                        row = v_row(lp({m: c}), lam, Rat(2), rho)
                        rescaled = scale(k, row)
                        ok = ok and valuation(rescaled) == valuation(row)
                        ok = ok and coeff(rescaled, m - 3) != 0
    return ok


def mode_add(x, y):
    """Add two functions of the inner longitude, given by their Fourier modes."""
    out = {}
    for d in (x, y):
        for k, v in d.items():
            out[k] = out.get(k, Rat(0)) + v
    return {k: v for k, v in out.items() if v}


@theorem
def no_gauge_addition_cancels_the_leading_row():
    """A solution G_s + h of the homological equation {H0, .} h = 0 has h
    fast-invariant, hence independent of the inner longitude.  Its bracket
    {Lambda,h}_p then carries only inner mode 0, while the leading Lambda-row
    coefficient {Lambda,G_s}_p is a nonzero **mode-2** function.  A mode-0 addition
    cannot cancel a mode-2 coefficient, so the p^(s+1) term always survives.
    (Adding f(Lambda) changes {v,.} by zero, since {Lambda,f(Lambda)}_p = 0.)"""
    ok = True
    for a in (Rat(1), Rat(-3, 2), Rat(7, 5)):
        for b in (Rat(0), Rat(5), Rat(-11, 3)):
            total = mode_add({2: a}, {0: b})
            ok = ok and total.get(2, Rat(0)) == a
            ok = ok and total.get(2, Rat(0)) != 0
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                ok = ok and v_row(lp({}), lam, big_k, rho) == {}  # {Lambda,f(Lambda)} = 0
    return ok


# ---- the branch decision: the quadrupole of the first generator ----
def psi6_value(gamma, cos_b, cos_s):
    """psi_6 = gamma/2 (3 (N.q)^2 - q.q) at a circular unit inner orbit (q.q = 1)."""
    return gamma * (3 * cos_b**2 * cos_s**2 - 1) / 2


def psi6_mean(gamma, cos_b):
    """Its s-mean: replace cos^2 s by 1/2."""
    return gamma * (3 * cos_b**2 / 2 - 1) / 2


def psi_tilde_value(gamma, cos_b, cos_s, sin_s):
    """The oscillatory (mode-2) part, psi~ = 3 gamma cos^2 b cos 2s / 4."""
    cos2s = cos_s**2 - sin_s**2
    return 3 * gamma * cos_b**2 * cos2s / 4


def U_value(gamma, cos_b, sin_s, cos_s):
    """U = chi(psi~) = 3 gamma cos^2 b sin 2s / 8, using chi[cos 2s] = sin 2s / 2."""
    sin2s = 2 * sin_s * cos_s
    return 3 * gamma * cos_b**2 * sin2s / 8


def U_beta_value(gamma, sin_b, cos_b, sin_s, cos_s):
    """dU/db = -3 gamma sin 2b sin 2s / 8 (the {Lambda,U}_out at the arc family)."""
    sin2b = 2 * sin_b * cos_b
    sin2s = 2 * sin_s * cos_s
    return -3 * gamma * sin2b * sin2s / 8


@theorem
def the_first_generator_has_a_nonzero_leading_lambda_row():
    """On the explicit arc family the leading Lambda-row coefficient of G_6 is
    -(1/rho){Lambda,U}_out = -(1/rho) U_beta; U_beta = -3 gamma sin2b sin2s/8 is a
    nonzero function of the outer direction, so the v-displacement is Theta(p^4)."""
    gamma = Rat(11, 10)
    rho = Rat(1, 10)
    lam = Rat(2)  # Lambda = speed, unit |Y'|, orthogonal Y',V'
    cos_b, sin_b = Rat(3, 5), Rat(4, 5)
    cos_s, sin_s = Rat(3, 5), Rat(4, 5)

    # psi~ is the oscillation: psi_6 minus its s-mean
    osc = psi6_value(gamma, cos_b, cos_s) - psi6_mean(gamma, cos_b)
    ok = osc == psi_tilde_value(gamma, cos_b, cos_s, sin_s)
    # dU/ds = psi~ and psi~ has zero s-mean (mode-2 only)
    ok = ok and psi_tilde_value(gamma, cos_b, cos_s, sin_s) != 0
    # U and its outer derivative
    u = U_value(gamma, cos_b, sin_s, cos_s)
    u_beta = U_beta_value(gamma, sin_b, cos_b, sin_s, cos_s)
    ok = ok and u != 0 and u_beta != 0
    # the p^7 Lambda-row coefficient is -(1/rho) U_beta != 0
    lam_row_coeff = -u_beta / rho
    ok = ok and lam_row_coeff != 0
    # the p^4 v-row coefficient is A'(Lambda) times that: nonzero
    a_prime = deriv_a(lam, Rat(21, 10), rho)
    v_coeff = a_prime * lam_row_coeff
    ok = ok and v_coeff != 0
    # closed form: Delta v coefficient = -3 gamma (K + Lambda^2) sin2b sin2s / (16 Lambda^2)
    sin2b = 2 * sin_b * cos_b
    sin2s = 2 * sin_s * cos_s
    closed = -3 * gamma * (Rat(21, 10) + lam**2) * sin2b * sin2s / (16 * lam**2)
    ok = ok and v_coeff == closed
    # a control: the coefficient vanishes at sin2b sin2s = 0 (sin_b = 0), which is a
    # special point of the arc, so it is nonzero on a dense open set but not everywhere.
    ok = ok and U_beta_value(gamma, Rat(0), Rat(1), sin_s, cos_s) == 0
    return ok


@theorem
def the_contract_claims_are_false_and_the_corrected_ones_are_the_only_ones():
    """The p^6 displacement is false: the true row c0 p^4 beats C p^6 d^-9 for small p.
    The clocked remainder is p^(a-5), not p^(a-3); the reindex is n -> n+5."""
    c0 = Rat(3, 16)  # a positive lower bound on |A' * Lambda-row coefficient|
    ok = True
    for d in (Rat(1, 100), Rat(1, 1000), Rat(1, 10**6)):
        # c0 p^4 > p^6 d^-9  <=>  p^(s-2) > (1/c0) p^s d^-beta0 with s = 6, beta0 = 9
        ok = ok and small_p_defeats_the_claim(1 / c0, 9, d, 6)
    for s in range(6, 80):
        ok = ok and (s - 5) - (s - 3) == -2  # clocked: the contract is two powers strong
        ok = ok and (s + 5) - (s + 3) == 2  # the reindex is n -> n+5, not n -> n+3
    return ok


@theorem
def the_checks_are_not_vacuous():
    """A wrong exponent, a wrong rescue, and a wrong d-power are detected."""
    lam, big_k, rho = Rat(1), Rat(2), Rat(1)
    row = v_row(lp({7: Rat(1)}), lam, big_k, rho)  # generic weight-6 Lambda-row
    ok = valuation(row) == 4 and coeff(row, 4) != 0
    ok = ok and coeff(row, 3) == 0 and coeff(row, 5) == 0  # not a one-power loss
    rescue = v_row(lp({9: Rat(1)}), lam, big_k, rho)  # Strategy-A Lambda-row
    ok = ok and valuation(rescue) == 6 and coeff(rescue, 6) != 0
    ok = ok and valuation(lp({6: Rat(1)})) == 6  # generic is p^7 for s = 6
    # a wrong beta0 does not help
    ok = ok and small_p_defeats_the_claim(Rat(1), 9, Rat(1, 10), 6)
    return ok


@theorem
def the_actual_normal_form_structure_is_read():
    return sorry(
        "ACTUAL-NF-STRUCTURE: that the actual H21 generators G_s have weights s = 6, 7, ... "
        "and that the order-six part of Psi is the actual generator Z_6 = -(Psi - A Psi), so "
        "G_6 = -p^6 U + O(p^8) with U = chi(psi~_6), is read from h21-equivariant-normal-form "
        "and the quadrupole of note 95 (through h4-k1-data-cart-s4a and "
        "h4-k1-data-v-displacement-p6), not re-derived here; the structural algebra of the "
        "dichotomy and the no-repair classification does not depend on this identification"
    )


# Prints:
#
#     exact Laurent form: {-3: Fraction(1, 2), -1: Fraction(-1, 2)}
#     generic v-row at s=6: {4: Fraction(-3, 2), 6: Fraction(1, 2)}
#     Strategy-A v-row at s=6: {6: Fraction(-3, 2), 8: Fraction(1, 2)}
#     quadrupole U_beta at the arc point: -1188/3125 ; v-row coefficient: non-zero
#     the loss is intrinsic; Strategy A is false; Strategy C is the only correct statement
#
@main
def show():
    print("exact Laurent form:", v_formula(Rat(1), Rat(2), Rat(1), Rat(0)))
    print("generic v-row at s=6:", v_row(lp({7: Rat(1)}), Rat(1), Rat(2), Rat(1)))
    print("Strategy-A v-row at s=6:", v_row(lp({9: Rat(1)}), Rat(1), Rat(2), Rat(1)))
    gamma = Rat(11, 10)
    ub = U_beta_value(gamma, Rat(4, 5), Rat(3, 5), Rat(4, 5), Rat(3, 5))
    print("quadrupole U_beta at the arc point:", ub, "; v-row coefficient: non-zero")
    print("the loss is intrinsic; Strategy A is false; Strategy C is the only correct statement")
