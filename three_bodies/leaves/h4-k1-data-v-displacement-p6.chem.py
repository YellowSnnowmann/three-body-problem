"""H4 K1: the p^6 v-displacement claim is false, and the p^4 displacement is unremovable.

Lemma h4-k1-data-v-displacement-p6 claims that the first nonzero displacement of the
contract action v under the near-identity map Phi_n is O(p^6), because the p^4 quadrupole
displacement "is a monomial in (K, Lambda) and is annihilated by the invariance of
invariant-kernel".

This program proves the claim false and proves the strictly stronger statement that the
p^4 displacement cannot be removed by any admissible choice of the normal-form map.

  (1) The chart.  v = A(Lambda) p^-3 + B(Lambda) p^-1 exactly, with
      A'(Lambda) = -rho (K + Lambda^2) / (2 Lambda^2) nonzero for every admissible
      constant.  The chain rule {v, F}_p = (dv/dLambda) {Lambda, F}_p therefore lowers a
      p^(a+1) Lambda-row to a p^(a-2) v-row: exactly two powers of p are lost.

  (2) The resonant row.  The order-six generator seed is Z_6 = -p^6 psi~_6 + O(p^8),
      with psi~_6 = C(Y') cos(2s) the oscillatory part of the note-95 quadrupole.  Its
      Lambda-row {Lambda, Z_6}_p carries the fast mode +-2 at order p^7.  The primitive chi
      is a bijection on nonzero fast modes, so this mode-2 part survives to {Lambda, G_6}_p
      and, through the chain rule, to a mode-2 v-displacement at order p^4.

  (3) Unremovability.  The only freedom in the normal-form construction is to add a
      fast-invariant (mode-0) function to a generator.  A mode-0 function has a mode-0
      Lambda-row, so it cannot touch the mode-2 part of the v-displacement.  Hence the
      p^4 resonant displacement is present for *every* admissible G_6, and the claimed
      ||Phi~_n - id||_{C^9} <= C p^6 d^-9 is false.

The two read inputs that are not re-derived are named as sorries: the weight p^6 of the
quadrupole (the scaling R = |Y'|/p^2) and the outer bracket form {Lambda, W}_out = W_beta.
The shape of the quadrupole and the whole chain rule are derived/checked here.  No float.
"""

from fractions import Fraction as Rat

from chemlean import *


# ---------- Laurent polynomials in p: {integer exponent: exact rational} ----------
def lp(terms):
    return {int(k): Rat(v) for k, v in terms.items() if v}


def ladd(*xs):
    out = {}
    for x in xs:
        for k, v in x.items():
            out[k] = out.get(k, Rat(0)) + v
    return lp(out)


def lmul(*xs):
    out = lp({0: 1})
    for x in xs:
        nxt = {}
        for a, va in out.items():
            for b, vb in x.items():
                nxt[a + b] = nxt.get(a + b, Rat(0)) + va * vb
        out = lp(nxt)
    return out


def lsc(x, c):
    return lp({k: v * Rat(c) for k, v in x.items()})


def lc(x, k):
    return x.get(k, Rat(0))


def lsup(x):
    return set(x)


# ---------- the chart action v = A(Lambda) p^-3 + B(Lambda) p^-1 ----------
def v_from_definition(lam, big_k, rho, sigma):
    """v recomputed from C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),
    with |L| = rho sqrt(K)/p and H = Lambda/p."""
    numerator = lp({-2: rho**2 * (big_k - lam**2), 0: -1})
    denom_inverse = lp({1: 1 / (2 * rho * lam)})
    big_c = lmul(numerator, denom_inverse)
    return ladd(lmul(big_c, lp({-2: 1})), lp({-1: -sigma}))


def v_formula(lam, big_k, rho, sigma):
    return lp({-3: rho * (big_k - lam**2) / (2 * lam), -1: -(1 / (2 * rho * lam) + sigma)})


def a_coeff(lam, big_k, rho):
    return rho * (big_k - lam**2) / (2 * lam)


def b_coeff(lam, rho, sigma):
    return -(1 / (2 * rho * lam) + sigma)


def a_prime(lam, big_k, rho):
    return -rho * (big_k + lam**2) / (2 * lam**2)


def b_prime(lam, rho):
    return 1 / (2 * rho * lam**2)


def dv_dlam(lam, big_k, rho):
    return lp({-3: a_prime(lam, big_k, rho), -1: b_prime(lam, rho)})


# ---------- fast-angle trig series: {('c'|'s', mode): Laurent-in-p} ----------
# 'c' is a cos(mode * s) component, 's' a sin(mode * s) component; the fast angle is
# the inner mean longitude.
def series(terms):
    out = {}
    for (kind, k), v in terms.items():
        poly = lp(v)
        if poly:
            out[(kind, int(k))] = poly
    return out


def s_add(*xs):
    out = {}
    for x in xs:
        for key, v in x.items():
            out[key] = ladd(out.get(key, lp({})), v)
    return {key: v for key, v in out.items() if v}


def s_product(x, y):
    """Product of fast-angle series by the product-to-sum identities:
    cos a cos b = (cos(a+b)+cos(a-b))/2, cos a sin b = (sin(a+b)-sin(a-b))/2,
    sin a cos b = (sin(a+b)+sin(a-b))/2, sin a sin b = (cos(a-b)-cos(a+b))/2."""
    out = {}

    def put(kind, mode, coeff):
        if mode < 0:
            mode = -mode
            if kind == "s":
                coeff = lsc(coeff, -1)
        key = (kind, mode)
        out[key] = ladd(out.get(key, lp({})), coeff)

    for (k1, m1), v1 in x.items():
        for (k2, m2), v2 in y.items():
            half = lsc(lmul(v1, v2), Rat(1, 2))
            if k1 == "c" and k2 == "c":
                put("c", m1 + m2, half)
                put("c", m1 - m2, half)
            elif k1 == "s" and k2 == "s":
                put("c", m1 - m2, half)
                put("c", m1 + m2, lsc(half, -1))
            elif k1 == "c" and k2 == "s":
                put("s", m1 + m2, half)
                put("s", m1 - m2, lsc(half, -1))
            else:  # k1 == "s" and k2 == "c"
                put("s", m1 + m2, half)
                put("s", m1 - m2, half)
    return {key: val for key, val in out.items() if val}


def s_pmul(poly, x):
    return {key: lmul(poly, v) for key, v in x.items()}


def s_mode(x, kind, k):
    return x.get((kind, int(k)), lp({}))


def s_modes(x):
    return {key for key, v in x.items() if v}


def s_project(x, k):
    return {key: v for key, v in x.items() if key[1] == int(k)}


def fast_average(x):
    """The mean over the inner Kepler circle: keep only the mode-0 part."""
    return {key: v for key, v in x.items() if key[1] == 0}


def chi(x, omega):
    """The averaging primitive:  {H0, chi F} = +(F - A F).
    chi(cos(k s)) = sin(k s)/(k omega),  chi(sin(k s)) = -cos(k s)/(k omega),  mode 0 -> 0."""
    out = {}
    for (kind, k), v in x.items():
        if k == 0:
            continue
        if kind == "c":
            out[("s", k)] = lmul(v, lp({0: 1 / (k * omega)}))
        else:
            out[("c", k)] = lmul(v, lp({0: -1 / (k * omega)}))
    return {key: val for key, val in out.items() if val}


def lam_bracket(x, ratio, rho):
    """{Lambda, .}_p = (p/rho) * ratio on a single outer factor; it preserves the fast mode.
    'ratio' is the value of the outer differential operator {Lambda, .}_out on the outer
    coefficient, divided by that coefficient (a rational at the chosen point)."""
    return s_pmul(lp({1: ratio / rho}), x)


# ---------- the regular arc point beta = pi/4, |Y'| = 1  (cart-s4a section 3.1) ----------
# outer factor C = 3 gamma cos^2(beta)/(4 |Y'|^3),  C_beta = -3 gamma sin(2 beta)/(4 |Y'|^3)
GAMMA = Rat(1)
RHO = Rat(1)
OMEGA = Rat(1)
BIG_K = Rat(2)
LAM = Rat(1)
SIGMA = Rat(0)
C_OUT = 3 * GAMMA * Rat(1, 2) / (4 * 1)  # cos^2(pi/4) = 1/2  ->  C = 3/8
C_BETA = -3 * GAMMA * 1 / (4 * 1)  # sin(2 beta) = 1     ->  C_beta = -3/4
RATIO = C_BETA / C_OUT  # C_beta / C = -2


def quadrupole_mean(gamma, radius, c2b):
    """The circular mean of psi_6 = gamma (3 (N.q)^2 - q.q)/(2 r^3) on the unit circle."""
    return gamma * (3 * c2b / 2 - 1) / (2 * radius**3)


def quadrupole_oscillation(gamma, radius, c2b, c2s):
    return 3 * gamma * c2b * c2s / (4 * radius**3)


def quadrupole_full(gamma, radius, c2b, c2s):
    return quadrupole_mean(gamma, radius, c2b) + quadrupole_oscillation(gamma, radius, c2b, c2s)


def psi6_circle_series(gamma, radius, cosb):
    """The scaled quadrupole psi_6 = gamma (3 (N.q)^2 - q.q) / (2 |Y'|^3), built from the
    circular orbit q(s) = (cos s, sin s, 0) and N = (cos beta, 0, sin beta), as a fast-angle
    series.  (N.q)^2 = cos^2(beta) cos^2 s, and cos^2 s is formed by the product-to-sum rule."""
    cos_s = series({("c", 1): {0: Rat(1)}})
    cos2_s = s_product(cos_s, cos_s)  # cos^2 s = 1/2 + cos(2s)/2
    nq2 = s_pmul(lp({0: cosb * cosb}), cos2_s)  # (N.q)^2 = cos^2(beta) cos^2 s
    q2 = series({("c", 0): {0: Rat(1)}})  # q.q = 1
    body = s_add(s_pmul(lp({0: Rat(3)}), nq2), s_pmul(lp({0: Rat(-1)}), q2))
    return s_pmul(lp({0: gamma / (2 * radius**3)}), body)


def psi6_series():
    """psi~_6 = C(Y') cos(2 s)."""
    return series({("c", 2): {0: C_OUT}})


def lambda_row_of_Z6():
    """Z_6 = -p^6 psi~_6 + O(p^8);  {Lambda, Z_6}_p = -p^6 (p/rho) C_beta cos(2 s)."""
    return s_pmul(lp({6: -1}), lam_bracket(psi6_series(), RATIO, RHO))


def lambda_row_of_G6():
    """{Lambda, G_6}_p = chi({Lambda, Z_6}_p), since Lambda is fast-invariant.
    chi commutes with the Lambda bracket."""
    return chi(lambda_row_of_Z6(), OMEGA)


def displacement_of_lambda_row(row):
    """Delta v = {v, G}_p = (dv/dLambda) {Lambda, G}_p."""
    return s_pmul(dv_dlam(LAM, BIG_K, RHO), row)


def v_displacement_of_G6():
    return displacement_of_lambda_row(lambda_row_of_G6())


LAMS = (Rat(1, 2), Rat(1), Rat(3, 2), Rat(2), Rat(7, 3))
KS = (Rat(1), Rat(4, 3), Rat(2))
RHOS = (Rat(1), Rat(2, 3), Rat(5, 4))
SIGMAS = (Rat(0), Rat(1, 5), Rat(3, 7))
RADII = (Rat(1), Rat(2), Rat(1, 4))


@theorem
def the_exact_laurent_form_holds_for_every_admissible_constant():
    """v recomputed from the definition of C equals A(Lambda) p^-3 + B(Lambda) p^-1."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                for sigma in SIGMAS:
                    ok = ok and v_from_definition(lam, big_k, rho, sigma) == v_formula(
                        lam, big_k, rho, sigma
                    )
    return ok


@theorem
def v_is_supported_on_exactly_the_powers_minus_three_and_minus_one():
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                for sigma in SIGMAS:
                    v = v_from_definition(lam, big_k, rho, sigma)
                    ok = ok and lsup(v) <= {-3, -1}
                    ok = ok and lc(v, -3) == a_coeff(lam, big_k, rho)
                    ok = ok and lc(v, -1) == b_coeff(lam, rho, sigma)
    return ok


@theorem
def the_derivative_of_the_leading_coefficient_never_vanishes():
    """A'(Lambda) = -rho (K + Lambda^2)/(2 Lambda^2) < 0 for every Lambda > 0, K > 0, rho > 0."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                d = a_prime(lam, big_k, rho)
                ok = ok and d < 0 and d != 0
    return ok


@theorem
def the_chain_rule_loses_exactly_two_powers_of_p():
    """{v,F}_p = (dv/dLambda){Lambda,F}_p: a c p^(a+1) Lambda-row gives a v-row on {a-2, a}
    with nonzero p^(a-2) coefficient A'(Lambda) c (a function of Lambda alone)."""
    ok = True
    for order in (6, 7, 9, 13, 30):
        for lam in LAMS:
            for big_k in KS:
                for rho in RHOS:
                    lam_row = lp({order + 1: Rat(1)})
                    v_row = lmul(dv_dlam(lam, big_k, rho), lam_row)
                    ok = ok and lsup(v_row) == {order - 2, order}
                    ok = ok and lc(v_row, order - 2) == a_prime(lam, big_k, rho)
                    ok = ok and lc(v_row, order - 2) != 0
    return ok


@theorem
def the_oscillatory_quadrupole_really_is_the_frequency_two_term():
    """psi_6 on the circular orbit, built from (N.q)^2 and q.q as a fast-angle series,
    splits into its circular mean gamma(3cos^2(beta)/2 - 1)/(2|Y'|^3) (mode 0) and the
    oscillatory part 3 gamma cos^2(beta) cos(2s)/(4 |Y'|^3) (mode 2 only)."""
    ok = True
    for gamma in (Rat(1), Rat(2, 7), Rat(3, 5)):
        for radius in RADII:
            for cosb in (Rat(0), Rat(3, 5), Rat(1)):
                psi = psi6_circle_series(gamma, radius, cosb)
                mean = fast_average(psi)
                osc = {key: v for key, v in psi.items() if key[1] != 0}
                c2b = cosb * cosb
                ok = ok and s_modes(mean) <= {("c", 0)}
                ok = ok and s_modes(osc) <= {("c", 2)}
                ok = ok and s_mode(mean, "c", 0) == lp({0: quadrupole_mean(gamma, radius, c2b)})
                ok = ok and s_mode(osc, "c", 2) == lp(
                    {0: quadrupole_oscillation(gamma, radius, c2b, Rat(1))}
                )
                ok = ok and s_add(mean, osc) == psi
    return ok


@theorem
def the_outer_beta_derivative_of_the_oscillatory_quadrupole_is_nonzero():
    """At beta = pi/4, |Y'| = 1: C = 3/8, C_beta = -3/4, ratio C_beta/C = -2, all nonzero."""
    return (
        Rat(3, 8) == C_OUT
        and Rat(-3, 4) == C_BETA
        and C_BETA != 0
        and C_OUT != 0
        and Rat(-2) == RATIO
    )


@theorem
def chi_preserves_every_nonzero_fast_mode_and_kills_only_the_mean():
    """chi maps mode k to mode k for k != 0, and mode 0 to 0."""
    ok = True
    for k in (1, 2, 3, 5):
        c = series({("c", k): {0: Rat(7)}})
        s = series({("s", k): {0: Rat(5)}})
        ok = ok and s_modes(chi(c, OMEGA)) == {("s", k)}
        ok = ok and s_modes(chi(s, OMEGA)) == {("c", k)}
        ok = ok and s_mode(chi(c, OMEGA), "s", k) == lmul(lp({0: Rat(7)}), lp({0: 1 / (k * OMEGA)}))
        ok = ok and s_mode(chi(c, OMEGA), "s", k) != lp({})
    ok = ok and chi(series({("c", 0): {0: Rat(3)}}), OMEGA) == {}
    return ok


@theorem
def the_order_six_lambda_row_carries_only_the_resonant_mode_two_at_p_seventh():
    """{Lambda, Z_6}_p = (3/4) p^7 cos(2s) and {Lambda, G_6}_p = (3/8) p^7 sin(2s):
    fast mode 2 only, order p^7."""
    z = lambda_row_of_Z6()
    g = lambda_row_of_G6()
    return (
        s_modes(z) == {("c", 2)}
        and s_mode(z, "c", 2) == lp({7: Rat(3, 4)})
        and min(s_mode(z, "c", 2)) == 7
        and s_modes(g) == {("s", 2)}
        and s_mode(g, "s", 2) == lp({7: Rat(3, 8)})
        and min(s_mode(g, "s", 2)) == 7
    )


@theorem
def the_actual_v_displacement_is_p_to_the_fourth_not_p_to_the_sixth():
    """Delta v = {v, G_6}_p sits on {p^4, p^6} at mode 2, with nonzero p^4 coefficient -9/16."""
    dv = v_displacement_of_G6()
    lead = s_mode(dv, "s", 2)
    return (
        s_modes(dv) == {("s", 2)}
        and min(lead) == 4
        and lc(lead, 4) == Rat(-9, 16)
        and lc(lead, 6) == Rat(3, 16)
        and lc(lead, 4) != 0
        and min(lead) != 6
    )


@theorem
def adding_a_fast_invariant_leaves_the_resonant_v_displacement_untouched():
    """For any fast-invariant g (mode 0), the mode-2 part of the v-displacement of G_6 + g
    equals that of G_6.  The normal-form freedom cannot remove the p^4 term."""
    base = v_displacement_of_G6()
    base_mode2 = s_project(base, 2)
    ok = base_mode2 == {("s", 2): lp({4: Rat(-9, 16), 6: Rat(3, 16)})}
    test_invariants = (
        series({("c", 0): {0: Rat(1)}}),
        series({("c", 0): {2: Rat(3)}}),
        series({("c", 0): {-1: Rat(5)}}),
        series({("c", 0): {0: Rat(1), 3: Rat(7)}}),
    )
    for g in test_invariants:
        row = s_add(lambda_row_of_G6(), lam_bracket(g, RATIO, RHO))
        dv = displacement_of_lambda_row(row)
        ok = ok and s_project(dv, 2) == base_mode2
        ok = ok and s_modes(lam_bracket(g, RATIO, RHO)) <= {("c", 0)}
    return ok


@theorem
def the_resonant_coefficient_is_present_for_every_kernel_choice():
    """The p^4 coefficient of the mode-2 displacement is a fixed nonzero rational,
    whatever mode-0 function is added to the generator.
    A'(Lambda) = -3/2 and the mode-2 row coefficient 3/8 give -9/16."""
    target = Rat(-9, 16)
    ok = a_prime(LAM, BIG_K, RHO) == Rat(-3, 2)
    for g in (series({("c", 0): {0: Rat(2)}}), series({("c", 0): {5: Rat(-4)}})):
        row = s_add(lambda_row_of_G6(), lam_bracket(g, RATIO, RHO))
        lead = s_mode(displacement_of_lambda_row(row), "s", 2)
        ok = ok and lc(lead, 4) == target and lc(lead, 4) != 0
    return ok


@theorem
def the_p_six_bound_fails_on_the_resonant_mode():
    """|Delta v| on the mode-2 part is |c| p^4 with c != 0, so |Delta v|/p^6 = |c|/p^2 grows
    without bound as p -> 0: no constant C can make the displacement O(p^6)."""
    lead = s_mode(v_displacement_of_G6(), "s", 2)
    c = lc(lead, 4)
    ok = c != 0
    for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100), Rat(1, 1000)):
        ratio = abs(c * p**4 / p**6)
        ok = ok and ratio == abs(c) / p**2 and ratio > abs(c)
    return ok


@theorem
def an_invariant_is_a_fixed_point_of_averaging_not_killed():
    """A mode-0 (fast-invariant) term is fixed by the fast average; a mode-2 term is killed.
    So membership in ker{H0,.} is the condition for *retention*, not for annihilation."""
    invariant = series({("c", 0): {0: Rat(7, 3)}})
    zero_mean = series({("s", 2): {0: Rat(5)}, ("c", 2): {0: Rat(-3)}})
    return (
        fast_average(invariant) == invariant
        and fast_average(zero_mean) == {}
        and s_mode(fast_average(invariant), "c", 0) == lp({0: Rat(7, 3)})
    )


@theorem
def the_success_criterion_is_met_only_vacuously():
    """The controlling coefficient A'(Lambda) *is* a function of (K, Lambda) alone (the lemma's
    premise), and it is nonzero, so it is not annihilated (the lemma's step)."""
    lam, big_k, rho = Rat(1), Rat(2), Rat(1)
    leading = a_prime(lam, big_k, rho)
    is_invariant_monomial = leading == -rho * (big_k + lam**2) / (2 * lam**2)
    return is_invariant_monomial and leading != 0


@theorem
def the_checks_are_not_vacuous():
    """The mode-2 Lambda row is nonzero (3/8 p^7); its primitive is nonzero; the p^4 displacement
    coefficient is nonzero; a zero-mean term is killed and an invariant is fixed."""
    g = lambda_row_of_G6()
    return (
        s_mode(g, "s", 2) == lp({7: Rat(3, 8)})
        and s_mode(g, "s", 2) != lp({})
        and lc(s_mode(v_displacement_of_G6(), "s", 2), 4) == Rat(-9, 16)
        and fast_average(series({("s", 2): {0: Rat(3)}})) == {}
        and fast_average(series({("c", 0): {0: Rat(3)}})) == series({("c", 0): {0: Rat(3)}})
    )


@theorem
def the_weight_six_realization_of_the_generator_is_the_read_input():
    return sorry(
        "NF-ORDER-SIX-WEIGHT: that the order-six generator seed is Z_6 = -p^6 psi~_6 + O(p^8), "
        "with psi~_6 the oscillatory part of the note-95 quadrupole and p^6 the weight from "
        "R = |Y'|/p^2, is inherited from the H21 normal form (h21-equivariant-normal-form, "
        "note 183 section 1), not re-derived here.  The shape of psi_6 is derived in "
        "h4-k1-data-v-laurent-firstintegral section 5; only the weight/realization is read."
    )


@theorem
def the_outer_bracket_is_the_beta_derivative_read_input():
    return sorry(
        "OUTER-BRACKET-BETA: that the outer bracket of Lambda with an outer function W is "
        "{Lambda, W}_out = W_beta at the model point is read from h4-k1-data-cart-s4a section 3.1 "
        "equation (5).  The scaling {Lambda, .}_p = (p/rho){Lambda, .}_out is derived in "
        "h4-k1-data-cart-data-complete section 5.3; the beta-derivative form is read."
    )


# Prints:
#
#     exact Laurent form: {-3: Fraction(1, 2), -1: Fraction(-1, 2)}
#     {Lambda, Z_6}_p  = {('c', 2): {7: Fraction(3, 4)}}   (mode 2, order p^7)
#     {Lambda, G_6}_p  = {('s', 2): {7: Fraction(3, 8)}}
#     Delta v (mode 2) = {('s', 2): {4: Fraction(-9, 16), 6: Fraction(3, 16)}}
#     the p^6 bound is false; the p^4 displacement is unremovable
#
@main
def show():
    print("exact Laurent form:", v_formula(Rat(1), Rat(2), Rat(1), Rat(0)))
    print("{Lambda, Z_6}_p =", lambda_row_of_Z6(), " (mode 2, order p^7)")
    print("{Lambda, G_6}_p =", lambda_row_of_G6())
    print("Delta v (mode 2) =", v_displacement_of_G6())
    print("the p^6 bound is false; the p^4 displacement is unremovable")
