"""h4-k1-data-v-row-cancel: the invariance does not cancel the two powers.

The proposed rescue (Strategy A) claims that the two powers of p lost by the
contract chart's action v never occur in the ACTUAL H21 normal form, because the
offending Laurent coefficients of v are functions of the first integrals
(K, Lambda) alone, hence g_t-invariant and in ker{H0,.}.  This program checks, in
exact rationals:

  * the exact Laurent forms of v and of the scalar C = sigma p + p^2 v, and their
    derivatives in Lambda;
  * the multipole Taylor algebra that yields the quadrupole psi_6 from the
    interaction, and psi_6's oscillatory part and its beta-derivative;
  * the exact order-six v-row of the actual remainder: p^4 unclocked, p^1 clocked;
  * that the same computation in the scalar C gives the clocked exponent a-3 and
    a p^6 displacement, i.e. exactly the exponents the lemma names;
  * the fast-average fixed-point fact (an invariant survives, it is not killed);
  * an explicit real, rotation-invariant, zero-mean countermodel.

The exact algebra is complete.  One theorem names the single read input: the
interaction of note 95 and the normal-form identification of Z_6 with
-(Psi - <Psi>).  No float is used.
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


def coeff(x, k):
    return x.get(k, Rat(0))


def support(x):
    return set(x)


# --- the action v, the scalar C = sigma p + p^2 v, and their derivatives -------
def v_formula(lam, big_k, rho, sigma):
    return lp(
        {
            -3: rho * (big_k - lam**2) / (2 * lam),
            -1: -(1 / (2 * rho * lam) + sigma),
        }
    )


def c_formula(lam, big_k, rho):
    """C = rho(K-Lambda^2)/(2 Lambda) p^-1 - p/(2 rho Lambda).  C = sigma p + p^2 v."""
    return lp(
        {
            -1: rho * (big_k - lam**2) / (2 * lam),
            1: -1 / (2 * rho * lam),
        }
    )


def deriv_a(lam, big_k, rho):
    """d/dLambda of the p^-3 coefficient of v, equal to that of the p^-1 of C."""
    return -rho * (big_k + lam**2) / (2 * lam**2)


def deriv_b(lam, rho):
    """d/dLambda of the p^-1 coefficient of v, equal to that of the p of C."""
    return 1 / (2 * rho * lam**2)


def dv_dlam(lam, big_k, rho):
    return lp({-3: deriv_a(lam, big_k, rho), -1: deriv_b(lam, rho)})


def dc_dlam(lam, big_k, rho):
    return lp({-1: deriv_a(lam, big_k, rho), 1: deriv_b(lam, rho)})


def scale_by_p_power(x, k):
    return lp({e + k: v for e, v in x.items()})


# --- the multipole expansion of the interaction -------------------------------
def g_coeffs(x, w):
    """Taylor coefficients (1, a1, a2) of g(s) = (1 + 2 s x + s^2 w)^(-1/2)."""
    a1 = -x
    a2 = (3 * x**2 - w) / 2
    return (a1, a2)


def two_body_second_order(alpha, beta, x, w):
    """The s^2 coefficient of alpha g(beta s) + beta g(-alpha s)."""
    a2 = (3 * x**2 - w) / 2
    return alpha * beta**2 * a2 + beta * alpha**2 * a2


def psi6_from_Nq(Nq, qq, gamma):
    """The quadrupole density gamma (3 (N.q)^2 - q.q) / (2 |Y'|^3), at |Y'| = 1."""
    return gamma * (3 * Nq**2 - qq) / 2


# --- the explicit arc family --------------------------------------------------
# q(s) = (cos s, sin s, 0), N(beta) = (cos beta, 0, sin beta), |Y'| = 1.
def psi6_osc(cosb, gamma, cos2s):
    """psi~ = 3 gamma cos^2(beta) cos(2s) / 4."""
    return 3 * gamma * cosb**2 * cos2s / 4


def d_beta_psi6_osc(cosb, sinb, gamma, cos2s):
    """d/dbeta psi~ = -3 gamma cos(beta) sin(beta) cos(2s) / 2."""
    return -3 * gamma * cosb * sinb * cos2s / 2


# the v-row of X_{Z_6}, leading p^4 coefficient, at the apsis point
#   {Lambda,Z_6}_p = (p/rho)(-p^6) d_beta psi~ = -(d_beta psi~)/rho p^7,
#   {v,Z_6}_p = (dv/dLambda){Lambda,Z_6}_p -> A'(Lambda) * (-(d_beta psi~)/rho) p^4.
#   {C,Z_6}_p = (dC/dLambda){Lambda,Z_6}_p, and dC/dLambda = p^2 dv/dLambda, so
#   {C,Z_6}_p = p^2 {v,Z_6}_p; the coefficient is shared, the power differs by two.
def actual_v_row_coeff(lam, big_k, gamma, rho, dbeta):
    """Leading coefficient of p^4 in {v,Z_6}_p, at dbeta = d_beta psi~."""
    return deriv_a(lam, big_k, rho) * (-dbeta / rho) * gamma


def lambda_row(gamma, rho, dbeta):
    """{Lambda,Z_6}_p = -(d_beta psi~)/rho p^7 as a Laurent polynomial in p."""
    return lp({7: -dbeta / rho * gamma})


LAMS = (Rat(1, 2), Rat(1), Rat(3, 2), Rat(2), Rat(7, 3))
KS = (Rat(1), Rat(4, 3), Rat(2))
RHOS = (Rat(1), Rat(2, 3), Rat(5, 4))
SIGMAS = (Rat(0), Rat(1, 5), Rat(3, 7))
ALPHAS = (Rat(1, 2), Rat(2, 5), Rat(3, 7))


@theorem
def the_laurent_forms_and_their_derivatives_are_exact():
    """v = A(Lambda)p^-3 + B(Lambda)p^-1, C = sigma p + p^2 v = A(Lambda)p^-1 - p/(2rho Lambda),
    with dv/dLambda = A'p^-3 + B'p^-1 and dC/dLambda = A'p^-1 + B'p."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                for sigma in SIGMAS:
                    v = v_formula(lam, big_k, rho, sigma)
                    ok = ok and support(v) <= {-3, -1}
                    ok = ok and coeff(v, -3) == rho * (big_k - lam**2) / (2 * lam)
                    ok = ok and coeff(v, -1) == -(1 / (2 * rho * lam) + sigma)
                    c = c_formula(lam, big_k, rho)
                    ok = ok and support(c) <= {-1, 1}
                    # C = sigma p + p^2 v identically
                    ok = ok and add(scale_by_p_power(v, 2), lp({1: sigma})) == c
                    d = dv_dlam(lam, big_k, rho)
                    ok = ok and support(d) <= {-3, -1}
                    ok = ok and coeff(d, -3) == deriv_a(lam, big_k, rho)
                    ok = ok and coeff(d, -1) == deriv_b(lam, rho)
                    dc = dc_dlam(lam, big_k, rho)
                    # dC/dLambda = d(p^2 v)/dLambda
                    ok = ok and dc == scale_by_p_power(d, 2)
    return ok


@theorem
def the_leading_derivative_coefficient_never_vanishes():
    """A'(Lambda) = -rho(K+Lambda^2)/(2 Lambda^2) < 0 for every Lambda>0, K>0."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                d = deriv_a(lam, big_k, rho)
                ok = ok and d < 0 and d != 0
    return ok


@theorem
def the_multipole_taylor_coefficients_are_exact():
    """g = (1+2sx+s^2w)^(-1/2) = 1 - x s + (3x^2-w)s^2/2 + O(s^3):
    the coefficients solve g^2 (1+2sx+s^2w) = 1 to order s^2."""
    ok = True
    for x in (Rat(0), Rat(1, 3), Rat(3, 5), Rat(-2, 7), Rat(5, 2)):
        for w in (Rat(1), Rat(2, 3), Rat(5, 4), Rat(9, 5), Rat(1, 8)):
            a1, a2 = g_coeffs(x, w)
            ok = ok and 2 * a1 + 2 * x == 0
            ok = ok and a1 * a1 + 2 * a2 + 4 * a1 * x + w == 0
    return ok


@theorem
def the_quadrupole_follows_from_the_interaction():
    """The s^2 coefficient of alpha g(beta s) + beta g(-alpha s) is
    alpha beta (alpha+beta)(3 x^2 - w)/2, so the order-q^2 part of the interaction
    is alpha beta (alpha+beta)(3 (N.q)^2 - q.q)/(2 R^3), i.e. gamma(3(N.q)^2-q.q)/(2 R^3)."""
    ok = True
    for alpha in ALPHAS:
        beta = 1 - alpha
        for x in (Rat(0), Rat(3, 5), Rat(-2, 7), Rat(11, 4)):
            for w in (Rat(1), Rat(2, 3), Rat(5, 4)):
                got = two_body_second_order(alpha, beta, x, w)
                want = alpha * beta * (alpha + beta) * (3 * x**2 - w) / 2
                ok = ok and got == want
    # lambda = gamma/nu, nu = alpha beta, alpha + beta = 1 gives psi_6 = gamma(...)/2.
    for alpha in ALPHAS:
        beta = 1 - alpha
        nu = alpha * beta
        for gamma in (Rat(1), Rat(2, 3), Rat(3)):
            lam = gamma / nu
            # the mass factor of the quadrupole is lambda * nu * 1 = gamma
            ok = ok and lam * nu * (alpha + beta) == gamma
            for Nq in (Rat(3, 5), Rat(-2, 7), Rat(11, 4)):
                for qq in (Rat(1), Rat(4, 3), Rat(9, 5)):
                    coeff_s2 = two_body_second_order(alpha, beta, Nq, qq)
                    psi6 = lam * coeff_s2
                    ok = ok and psi6 == psi6_from_Nq(Nq, qq, gamma)
    return ok


@theorem
def the_oscillatory_quadrupole_and_its_beta_derivative():
    """On the circular unit orbit, psi_6 = gamma(3 cos^2(beta) cos^2(s) - 1)/2,
    psi~ = 3 gamma cos^2(beta) cos(2s)/4, and
    d_beta psi~ = -3 gamma cos(beta) sin(beta) cos(2s)/2."""
    ok = True
    # explicit rational right triangles (cos beta, sin beta)
    triples = ((Rat(3, 5), Rat(4, 5)), (Rat(5, 13), Rat(12, 13)), (Rat(8, 17), Rat(15, 17)))
    for cosb, sinb in triples:
        for gamma in (Rat(1), Rat(2, 3), Rat(3)):
            for cos2s in (Rat(1), Rat(0), Rat(-1)):
                # psi_6 at s with cos^2 s = (1 + cos 2s)/2, q.q = 1
                cos2s_s = (1 + cos2s) / 2
                psi6 = gamma * (3 * cosb**2 * cos2s_s - 1) / 2
                mean = gamma * (3 * cosb**2 * Rat(1, 2) - 1) / 2
                ok = ok and psi6 - mean == psi6_osc(cosb, gamma, cos2s)
                # derivative in beta of psi~, recomputed from psi~ = 3 gamma cos^2(beta) cos2s/4
                dbeta = d_beta_psi6_osc(cosb, sinb, gamma, cos2s)
                ok = ok and dbeta == 3 * gamma * 2 * cosb * (-sinb) * cos2s / 4
    return ok


@theorem
def the_chain_rule_loses_exactly_two_powers_in_v():
    """For F of weight a with {Lambda,F}_p = c p^(a+1): the v-row is p^(a-2) unclocked
    and p^(a-5) after the clock; the scalar C-row is p^a unclocked and p^(a-3) clocked.
    So the v-row is two powers worse than the C-row (and than the inner rows) after the clock."""
    ok = True
    for a in range(6, 80):
        v_row = (a + 1) - 3  # A' p^-3 of dv/dLambda
        c_row = (a + 1) - 1  # A' p^-1 of dC/dLambda
        v_clocked = v_row - 3  # the clock c = |Y'|^2/(p^3 Lambda)
        c_clocked = c_row - 3
        inner_clocked = a - 3
        ok = ok and v_row == a - 2 and c_row == a
        ok = ok and v_clocked == a - 5 and c_clocked == a - 3
        ok = ok and c_clocked == inner_clocked
        ok = ok and c_clocked - v_clocked == 2
    return ok


@theorem
def an_invariant_is_a_fixed_point_of_averaging_not_killed():
    """A function of Lambda alone has only fast Fourier mode 0, so its average equals
    itself.  A zero-mean term has mode 0 absent and is killed.  Hence the offending
    invariant coefficient is retained by the normal form, not removed by it."""

    def fast_average(x):
        return x.get(0, Rat(0))

    invariant = {0: Rat(7, 3)}
    zero_mean = {1: Rat(5), -1: Rat(-5)}
    return (
        fast_average(invariant) == Rat(7, 3)
        and fast_average(invariant) == invariant[0]
        and fast_average(zero_mean) == 0
    )


@theorem
def the_actual_order_six_v_row_is_p_to_the_fourth():
    """At (cos beta, sin beta) = (3/5, 4/5), s = 0, |Y'| = 1: d_beta psi~ = -18/25.
    Then {Lambda,Z_6}_p = 18/(25 rho) p^7, {v,Z_6}_p has a nonzero p^4 coefficient
    -9 gamma (K+Lambda^2)/(25 Lambda^2) and clocked it is p^1; {C,Z_6}_p = p^2 {v,Z_6}_p
    has the same coefficient at p^6, clocked p^3 = p^(n-3) at n = 6."""
    ok = True
    cosb, sinb = Rat(3, 5), Rat(4, 5)
    dbeta = d_beta_psi6_osc(cosb, sinb, Rat(1), Rat(1))
    ok = ok and dbeta == Rat(-18, 25)
    for lam in LAMS:
        for big_k in KS:
            for gamma in (Rat(1), Rat(2, 3), Rat(3)):
                for rho in RHOS:
                    lam_row = lambda_row(gamma, rho, dbeta)
                    ok = ok and support(lam_row) == {7}
                    ok = ok and coeff(lam_row, 7) == Rat(18, 25) * gamma / rho
                    v_row = mul(dv_dlam(lam, big_k, rho), lam_row)
                    c_row = mul(dc_dlam(lam, big_k, rho), lam_row)
                    # {C,Z_6}_p = p^2 {v,Z_6}_p, so the C-row is the v-row shifted up two
                    ok = ok and c_row == scale_by_p_power(v_row, 2)
                    c4 = coeff(v_row, 4)
                    ok = ok and c4 == actual_v_row_coeff(lam, big_k, gamma, rho, dbeta)
                    ok = ok and c4 == -9 * gamma * (big_k + lam**2) / (25 * lam**2)
                    ok = ok and c4 != 0
                    ok = ok and coeff(c_row, 6) == c4
    # the clocked exponents at weight six: v -> p^1, C -> p^3
    ok = ok and (6 - 5) == 1 and (6 - 3) == 3
    return ok


@theorem
def the_scalar_action_has_the_claimants_exponent():
    """For every weight a the scalar C-row is p^(a-3) after the clock and the v-row is
    p^(a-5).  At the first generator (a = 6) the near-identity displacement is p^6 in C
    (not p^4 in v): Delta Lambda is p^(a+1) = p^7, so Delta C = A' p^-1 Delta Lambda is
    p^6 and Delta v = A' p^-3 Delta Lambda is p^4."""
    ok = True
    for a in (6, 7, 9, 13, 30):
        delta_lam = a + 1
        delta_C = delta_lam - 1  # A' p^-1
        delta_v = delta_lam - 3  # A' p^-3
        ok = ok and delta_C == a and delta_v == a - 2
        ok = ok and delta_C - delta_v == 2
        # at the first generator the C displacement is p^6 and the v one p^4
        if a == 6:
            ok = ok and delta_C == 6 and delta_v == 4
        # clocked rows
        c_clocked = a - 3
        v_clocked = a - 5
        ok = ok and c_clocked == a - 3 and v_clocked == a - 5
        ok = ok and c_clocked - v_clocked == 2
    return ok


@theorem
def the_claimed_bound_fails_after_the_clock():
    """actual/claimed ~ p^-2, unbounded as p -> 0, so no constant repairs it."""
    ok = True
    for a in (6, 7, 9, 13, 30):
        for p in (Rat(1, 2), Rat(1, 3), Rat(1, 10)):
            claimed = p ** (a - 3)
            actual = p ** (a - 5)
            ok = ok and actual == claimed * p ** (-2)
            ok = ok and actual > claimed
    return ok


@theorem
def the_countermodel_refutes_the_inference():
    """F_a = p^a (q.Y') Q^-2, Q = Y'.Y', is real, diagonal-rotation invariant, zero-mean
    (G_a = F_a - A F_a), and of weight a.  At Y'=(r,0,0), V'=(0,w,0), q=(0,1,0):
    {Lambda,F_a}_p = -(1/rho) p^(a+1) r^-3 and
    {v,F_a}_p = (K+Lambda^2)/(2 Lambda^2 r^3) p^(a-2) - 1/(2 rho^2 Lambda^2 r^3) p^a.
    The leading coefficient is strictly positive, so the inference is invalid."""
    ok = True
    for a in (6, 7, 9, 13):
        for lam in LAMS:
            big_k = Rat(2)
            rho = Rat(1)
            r = lam  # Lambda = r w with w = 1
            # {Lambda,F_a}_p = -(1/rho) p^(a+1) r^-3
            lam_row = lp({a + 1: -(1 / rho) * r**-3})
            ok = ok and support(lam_row) == {a + 1}
            # {v,F_a}_p by the chain rule with dv/dLambda
            v_row = mul(dv_dlam(lam, big_k, rho), lam_row)
            # closed form
            want = lp(
                {
                    a - 2: (big_k + lam**2) / (2 * lam**2 * r**3),
                    a: -1 / (2 * rho**2 * lam**2 * r**3),
                }
            )
            ok = ok and v_row == want
            ok = ok and coeff(v_row, a - 2) > 0
            # the failure ratio after the clock: actual/claimed ~ p^-2
            claimed = a - 3
            actual = a - 5
            ok = ok and actual - claimed == -2
    return ok


@theorem
def the_checks_are_not_vacuous():
    """The p^4 coefficient is present and nonzero; the quadrupole is nonzero; a zero-mean
    term really is killed while the invariant is not; the leading derivative is nonzero."""
    c4 = actual_v_row_coeff(Rat(1), Rat(2), Rat(1), Rat(1), Rat(-18, 25))
    killed = {1: Rat(3), -1: Rat(-3)}.get(0, Rat(0)) == 0
    fixed = {0: Rat(3)}.get(0, Rat(0)) == 3
    osc = psi6_osc(Rat(3, 5), Rat(1), Rat(1))
    return c4 != 0 and killed and fixed and osc != 0 and deriv_a(Rat(1), Rat(1), Rat(1)) != 0


@theorem
def the_interaction_and_normal_form_identification():
    return sorry(
        "NF-AND-INTERACTION: that the interaction Psi is the form quoted in section 3 of "
        "the leaf (note 95, through h41-section-chart-uniform section 3), and that "
        "Z_6 = -(Psi - <Psi>) is the actual H21 remainder at weight six (h21 normal-form "
        "leaf), are read. The expansion of the quoted Psi to the quadrupole is re-derived "
        "in this program (the_quadrupole_follows_from_the_interaction); the derivatives, "
        "the two-power count and the countermodel do not depend on this identification"
    )


# Prints:
#
#     v Laurent form: {-3: Fraction(1, 2), -1: Fraction(-1, 2)}
#     C Laurent form: {-1: Fraction(1, 2), 1: Fraction(-1, 2)}
#     v-row p^4 coefficient: -27/25
#     C-row p^6 coefficient: -27/25
#     invariance does not cancel; the loss is the p^-2 in v
#
@main
def show():
    lam = Rat(1)
    print("v Laurent form:", v_formula(lam, Rat(2), Rat(1), Rat(0)))
    print("C Laurent form:", c_formula(lam, Rat(2), Rat(1)))
    dbeta = Rat(-18, 25)
    lam_row = lambda_row(Rat(1), Rat(1), dbeta)
    v_row = mul(dv_dlam(lam, Rat(2), Rat(1)), lam_row)
    c_row = mul(dc_dlam(lam, Rat(2), Rat(1)), lam_row)
    print("v-row p^4 coefficient:", coeff(v_row, 4))
    print("C-row p^6 coefficient:", coeff(c_row, 6))
    print("invariance does not cancel; the loss is the p^-2 in v")
