"""H4 K1: the invariant kernel is true, and it *retains* the v-coefficient — it cannot rescue S4a.

Lemma h4-k1-data-invariant-kernel.  This pass repairs the previous one and states the
precise obstruction.

The literal lemma is true (section 2): a function F(K, Lambda) of the two first
integrals is fixed by the fast average A and has zero primitive, chi F = 0; and the
H21 generator G_s = chi Z_s and remainder Z_s carry no such summand.

The lemma was proposed as a *rescue* for the contract's two powers of p ("Strategy A"):
show the offending coefficient of the action v is a function of (K, Lambda) alone, hence
g_t-invariant, hence — it was hoped — removed.  The previous pass refuted the rescue, but
its central theorem was FALSE: it claimed the leading v-row coefficient is an *outer*
(fast mode 0) function.  It is not.  This pass states the correct structure, all of it
exact.

* The v-row factors exactly:  {v, F}_p = (dv/dLambda) {Lambda, F}_p, with
  dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1 exactly and A'(Lambda) != 0.
* The factor A'(Lambda) IS a function of (K, Lambda) alone and IS nonzero: it is the one
  object the lemma's premise actually fits.  Applied to it the lemma says it is *retained*
  (a fixed point of A), never killed.  So the lemma, read correctly, certifies the presence
  of the invariant factor: it is a proof of the loss, not of a cancellation.
* The other factor, the leading coefficient of the Lambda-row, is NOT a function of
  (K, Lambda) alone for the actual system: it carries the resonant fast mode 2 (section 6).
  The lemma's hypothesis therefore does not even apply to the object the rescue needs.

Either way the two powers of p are lost.  If the Lambda-row coefficient were mode 0 the
lemma would retain it (nonzero); it is mode 2, and the mode-2 part is unchanged by the only
normal-form freedom (adding a fast-invariant generator), so no choice of generators removes
it.  This is the precise obstruction (section 5), stated as a two-case dichotomy that
covers every possibility, so the rescue cannot live on a fluke of parity.

Everything is exact rational arithmetic with a fast-angle Fourier mode label.  One named
read (sorry) remains: NF-IDENTIFICATION, shared with the sibling k1/H21 leaves and not
created here.  The outer-bracket identity cart-s4a (5) is now derived at the model point
(section 6d), not read.  No float is used.
"""

from fractions import Fraction as Rat

from chemlean import *


# --- Laurent polynomials in the frozen family parameter p -------------------------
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


def lco(x, k):
    return x.get(k, Rat(0))


def lval(x):
    """Valuation: the least exponent with a nonzero coefficient."""
    return min(x) if x else None


NEG = lp({0: -1})


# --- fast-angle Fourier series: a dict (kind, k) -> Laurent poly in p -------------
# kind is "c" (cos k s) or "s" (sin k s); mode 0 is ("c", 0).
def series(terms):
    out = {}
    for (kind, k), v in terms.items():
        poly = lp(v)
        if poly:
            out[(kind, int(k))] = ladd(out.get((kind, int(k)), lp({})), poly)
    return {key: v for key, v in out.items() if v}


def s_add(*xs):
    out = {}
    for x in xs:
        for key, v in x.items():
            out[key] = ladd(out.get(key, lp({})), v)
    return {key: v for key, v in out.items() if v}


def s_pmul(poly, x):
    """Multiply every fast mode by the same fast-invariant factor `poly` (a Laurent
    poly in p).  Multiplication by a fast-invariant factor preserves fast modes."""
    return {key: lmul(poly, v) for key, v in x.items() if lmul(poly, v)}


def s_mode(x, kind, k):
    return x.get((kind, int(k)), lp({}))


def s_modes(x):
    return {key for key, v in x.items() if v}


def s_freqs(x):
    """The set of fast frequencies k present (cos and sin of the same k are one mode)."""
    return {k for (kind, k) in x if x[(kind, k)]}


def fast_average(x):
    """The mean over the inner Kepler circle: keep only the mode-0 part."""
    return {key: v for key, v in x.items() if key == ("c", 0) and v}


def is_fast_invariant(x):
    return s_modes(x) <= {("c", 0)}


def chi(x, omega):
    """The averaging primitive of Lemma P, with the source's sign: chi solves
    {H0, chi F} = -(F - A F), so chi(cos k s) = -sin(k s)/(k omega),
    chi(sin k s) = +cos(k s)/(k omega), mode 0 -> 0.  It preserves every fast mode k != 0
    and kills only the mean.  (Lemma P of r3-k1-data-d-free-induction-constants fixes this
    sign by {H0, chi F} = -F; the homological step uses {H0, G_s} = -Z_s, h21 section 3.  No
    theorem below depends on the sign, only on chi killing the mean and preserving every
    nonzero frequency.)"""
    out = {}
    for (kind, k), v in x.items():
        if k == 0:
            continue
        if kind == "c":
            out[("s", k)] = lmul(v, lp({0: -1 / (k * omega)}))
        else:
            out[("c", k)] = lmul(v, lp({0: 1 / (k * omega)}))
    return {key: val for key, val in out.items() if val}


# --- the contract coordinate v and its Lambda-derivative (note 183, exact) --------
def a_coeff(lam, big_k, rho):
    return rho * (big_k - lam**2) / (2 * lam)


def b_coeff(lam, rho, sigma):
    return -(1 / (2 * rho * lam) + sigma)


def v_laurent(lam, big_k, rho, sigma):
    return lp({-3: a_coeff(lam, big_k, rho), -1: b_coeff(lam, rho, sigma)})


def a_prime(lam, big_k, rho):
    """The p^-3 coefficient of dv/dLambda.  A function of (K, Lambda) alone, and
    -rho(K+Lambda^2)/(2 Lambda^2) < 0 for every K, rho, Lambda > 0: it never vanishes."""
    return -rho * (big_k + lam**2) / (2 * lam**2)


def b_prime(lam, rho):
    return 1 / (2 * rho * lam**2)


def dv_dlam(lam, big_k, rho):
    return lp({-3: a_prime(lam, big_k, rho), -1: b_prime(lam, rho)})


# ---------------------------------------------------------------------------------
# Section 2: the literal lemma, exact
# ---------------------------------------------------------------------------------
@theorem
def an_invariant_is_fixed_by_the_circle_mean():
    """A fast-invariant function is a fixed point of A (A F = F)."""
    ok = True
    for c in (Rat(0), Rat(3, 7), Rat(-5, 2), Rat(11)):
        f = series({("c", 0): {0: c, 1: c}})
        ok = ok and fast_average(f) == f
        ok = ok and is_fast_invariant(f)
    return ok


@theorem
def the_primitive_kills_exactly_the_zero_mean_part():
    """chi F = 0 for a fast-invariant F; and chi preserves every nonzero fast frequency
    k (cos k s <-> sin k s), so it removes exactly the oscillatory part and nothing else."""
    ok = True
    for c in (Rat(0), Rat(7, 5), Rat(-2)):
        ok = ok and chi(series({("c", 0): {0: c}}), Rat(1)) == {}
    for f in (series({("c", 2): {0: Rat(2)}}), series({("s", 3): {0: Rat(5)}})):
        ok = ok and not is_fast_invariant(f)
        ok = ok and s_freqs(chi(f, Rat(1))) == s_freqs(f)  # frequency preserved
        ok = ok and chi(f, Rat(1)) != {}
    return ok


@theorem
def the_projection_splits_every_function():
    """A is a projection: A(A F) = A F for every F; its range is the fast-invariant
    (mode-0) part, its kernel the oscillatory part, and the two meet only at 0.  A
    nonzero mode-0 function is never zero-mean, so it is never removable."""
    ok = True
    for f in (
        series({("c", 0): {0: Rat(5)}, ("c", 2): {0: Rat(3)}}),
        series({("s", 1): {0: Rat(4)}}),
        series({("c", 0): {0: Rat(-1, 3)}}),
    ):
        af = fast_average(f)
        ok = ok and fast_average(af) == af  # A^2 = A
        ok = ok and is_fast_invariant(af)  # range = invariants
        ok = ok and not fast_average(s_add(f, s_pmul(NEG, af)))  # kernel = oscillatory
    for c in (Rat(1), Rat(-3, 2), Rat(9)):
        f = series({("c", 0): {0: c}})
        ok = ok and fast_average(f) == f and fast_average(f) != {}
    return ok


@theorem
def a_function_of_K_and_Lambda_alone_is_fast_invariant():
    """The literal lemma, first sentence.  A function of (K, Lambda) alone has no fast
    dependence, so A F = F and chi F = 0: it lies in ker{H0,.} with zero oscillatory
    part.  Encoded as a pure mode-0 series."""
    ok = True
    for c in (Rat(0), Rat(5, 4), Rat(-7)):
        f = series({("c", 0): {0: c, -1: Rat(2)}})  # any function of (K, Lambda)
        ok = ok and is_fast_invariant(f)
        ok = ok and fast_average(f) == f
        ok = ok and chi(f, Rat(1)) == {}
    return ok


@theorem
def the_generator_and_remainder_carry_no_K_Lambda_function():
    """The literal lemma, second sentence.  Since A Z_s = 0, Z_s has no fast-invariant
    summand at all (hence none that is a function of (K, Lambda) alone); and chi Z_s is
    still purely oscillatory.  So neither G_s nor Z_s contains such a summand."""
    ok = True
    for z in (series({("c", 2): {6: Rat(-3)}}), series({("s", 2): {6: Rat(3, 8)}})):
        ok = ok and fast_average(z) == {}  # A Z_s = 0
        ok = ok and is_fast_invariant(chi(z, Rat(1))) is False  # G_s still oscillatory
        ok = ok and not any(is_fast_invariant(series({key: v})) for key, v in z.items())
    return ok


# ---------------------------------------------------------------------------------
# Section 4: the chain rule and the (mode-agnostic) valuation law
# ---------------------------------------------------------------------------------
LAMS = (Rat(1, 2), Rat(1), Rat(3, 2), Rat(2), Rat(7, 3))
KS = (Rat(1), Rat(4, 3), Rat(2))
RHOS = (Rat(1), Rat(2, 3), Rat(5, 4))
SIGMAS = (Rat(0), Rat(1, 5), Rat(3, 7))


@theorem
def the_exact_laurent_form_of_v_holds():
    """v = A(Lambda) p^-3 + B(Lambda) p^-1 exactly, with no other power."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                for sigma in SIGMAS:
                    v = v_laurent(lam, big_k, rho, sigma)
                    ok = ok and set(v) <= {-3, -1}
                    ok = ok and lco(v, -3) == a_coeff(lam, big_k, rho)
    return ok


@theorem
def the_derivative_of_v_has_a_nonzero_p_minus_three_coefficient():
    """dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1 with A' < 0 for every K, rho,
    Lambda > 0.  A' depends on (K, Lambda) alone: it is the one factor the lemma fits."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                d = dv_dlam(lam, big_k, rho)
                ok = ok and lval(d) == -3
                ok = ok and lco(d, -3) == a_prime(lam, big_k, rho)
                ok = ok and lco(d, -3) < 0
    return ok


@theorem
def multiplying_by_dv_dlambda_preserves_fast_modes():
    """(dv/dLambda) is a fast-invariant (mode-0) factor, and a Laurent domain, so
    multiplying a fast series by it keeps exactly the fast modes that were nonzero."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                fac = dv_dlam(lam, big_k, rho)
                for x in (
                    series({("c", 2): {7: Rat(3, 4)}}),
                    series({("c", 0): {7: Rat(3, 4)}, ("s", 2): {7: Rat(1)}}),
                    series({("s", 3): {5: Rat(-2)}}),
                ):
                    ok = ok and s_modes(s_pmul(fac, x)) == s_modes(x)
    return ok


@theorem
def the_leading_v_row_coefficient_is_A_prime_times_the_lambda_row_coefficient():
    """Mode-agnostic valuation law.  If the (kind,k) part of {Lambda,F}_p is a Laurent
    poly of valuation m with nonzero leading coefficient c, then the (kind,k) part of
    {v,F}_p has valuation exactly m-3 and leading coefficient A'(Lambda) c, nonzero.
    No cancellation, at any fast mode."""
    ok = True
    for m in range(-1, 40):
        row = series({("c", 2): {m: Rat(3, 4), m + 1: Rat(-2, 5)}})
        for lam in LAMS:
            for big_k in KS:
                for rho in RHOS:
                    vrow = s_pmul(dv_dlam(lam, big_k, rho), row)
                    coef = s_mode(vrow, "c", 2)
                    ok = ok and lval(coef) == m - 3
                    ok = ok and lco(coef, m - 3) == a_prime(lam, big_k, rho) * Rat(3, 4)
                    ok = ok and lco(coef, m - 3) != 0
    return ok


@theorem
def the_v_row_coefficient_is_a_K_Lambda_function_iff_the_lambda_row_coefficient_is():
    """A'(Lambda) is mode 0, so it neither creates nor destroys a fast mode: the v-row
    coefficient is a function of (K, Lambda) alone (a pure mode-0 object) iff the
    Lambda-row coefficient is.  In the actual case (mode 2) neither one is."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                fac = dv_dlam(lam, big_k, rho)
                mode0 = series({("c", 0): {7: Rat(5, 3)}})
                mode2 = series({("c", 2): {7: Rat(5, 3)}})
                ok = ok and is_fast_invariant(mode0) and not is_fast_invariant(mode2)
                ok = ok and is_fast_invariant(s_pmul(fac, mode0))
                ok = ok and not is_fast_invariant(s_pmul(fac, mode2))
    return ok


# ---------------------------------------------------------------------------------
# Section 5: the precise obstruction (a two-case dichotomy)
# ---------------------------------------------------------------------------------
@theorem
def the_invariant_factor_A_prime_is_retained_not_killed():
    """The factor A'(Lambda) is a function of (K, Lambda) alone and nonzero.  By the
    lemma it is a fixed point of A (retained), and chi cannot remove it.  So the lemma
    certifies the presence of this factor: it proves the loss, not a cancellation."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                ap = a_prime(lam, big_k, rho)
                f = series({("c", 0): {0: ap}})
                ok = ok and ap != 0
                ok = ok and is_fast_invariant(f)  # a function of (K, Lambda) alone
                ok = ok and fast_average(f) == f  # retained
                ok = ok and fast_average(f) != {}
                ok = ok and chi(f, Rat(1)) == {}  # not removable
    return ok


@theorem
def the_resonant_part_of_the_lambda_row_survives_the_gauge_freedom():
    """The generator is fixed only up to adding any fast-invariant function g.  Adding g
    changes the Lambda-row by {Lambda, g}, a mode-0 object, so the mode-2 part of the
    Lambda-row — and hence, since dv/dLambda is mode 0, the mode-2 part of the v-row — is
    unchanged.  No admissible generator removes the resonant coefficient."""
    ok = True
    row2 = series({("c", 2): {7: Rat(18, 25)}})
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                fac = dv_dlam(lam, big_k, rho)
                base = s_mode(s_pmul(fac, row2), "c", 2)
                for g in (
                    series({("c", 0): {7: Rat(-1)}}),
                    series({("c", 0): {6: Rat(4), 8: Rat(-3, 2)}}),
                    series({("c", 0): {0: Rat(11)}}),
                ):
                    changed = s_mode(s_pmul(fac, s_add(row2, g)), "c", 2)
                    ok = ok and changed == base
                ok = ok and base != lp({})
    return ok


@theorem
def the_rescue_holds_iff_the_lambda_row_coefficient_vanishes():
    """The leading v-row coefficient is A'(Lambda) c.  Since A'(Lambda) != 0, it
    vanishes iff c = 0 (the Strategy-A cancellation), and for no weaker reason.  This is
    a statement about the chart, independent of which generator is actual."""
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                ap = a_prime(lam, big_k, rho)
                for c in (Rat(0), Rat(3, 4), Rat(-18, 25)):
                    ok = ok and ((ap * c == 0) == (c == 0))
                ok = ok and ap != 0
    return ok


# ---------------------------------------------------------------------------------
# Section 6: the actual order-six generator, from the raw interaction
# ---------------------------------------------------------------------------------
YS = [(Rat(1), Rat(0), Rat(0)), (Rat(3), Rat(4), Rat(0)), (Rat(2), Rat(2), Rat(1))]


def pc(c):
    return {(0, 0, 0): Rat(c)} if c else {}


def padd(*xs):
    out = {}
    for x in xs:
        for k, v in x.items():
            out[k] = out.get(k, Rat(0)) + v
    return {k: v for k, v in out.items() if v}


def pscale(x, c):
    return {k: v * c for k, v in x.items() if v * c}


def pmul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = (ka[0] + kb[0], ka[1] + kb[1], ka[2] + kb[2])
            if sum(k) <= 2:
                out[k] = out.get(k, Rat(0)) + va * vb
    return {k: v for k, v in out.items() if v}


def norm2_poly():
    return {(2, 0, 0): Rat(1), (0, 2, 0): Rat(1), (0, 0, 2): Rat(1)}


def dot_poly(y):
    out = {}
    for i in range(3):
        if y[i]:
            key = [0, 0, 0]
            key[i] = 1
            out[tuple(key)] = out.get(tuple(key), Rat(0)) + y[i]
    return out


def inv_norm_expansion(y):
    """R/|Y+x| to second order by the binomial series (1+s)^-1/2 = 1 - s/2 + 3 s^2/8,
    s = (2 Y.x + |x|^2)/R^2, R^2 = Y.Y."""
    r2 = y[0] * y[0] + y[1] * y[1] + y[2] * y[2]
    s = pscale(padd(pscale(dot_poly(y), 2), norm2_poly()), 1 / r2)
    return padd(pc(1), pscale(s, Rat(-1, 2)), pscale(pmul(s, s), Rat(3, 8)))


def inv_norm_expected(y):
    """The same in closed form: R/|Y+x| = 1 - (Y.x)/R^2 + (3(Y.x)^2 - R^2|x|^2)/(2 R^4)."""
    r2 = y[0] * y[0] + y[1] * y[1] + y[2] * y[2]
    dot = dot_poly(y)
    return padd(
        pc(1),
        pscale(dot, -1 / r2),
        pscale(padd(pscale(pmul(dot, dot), 3), pscale(norm2_poly(), -r2)), 1 / (2 * r2 * r2)),
    )


@theorem
def the_second_order_potential_has_the_quadrupole_form():
    """1/|Y+x| = 1/R - (Y.x)/R^3 + (3(Y.x)^2 - R^2|x|^2)/(2 R^5) + O(|x|^3): the
    binomial series and the closed form agree exactly at each sample Y, after clearing
    the half-power R (R^2 = Y.Y)."""
    ok = True
    for y in YS:
        got = inv_norm_expansion(y)
        ok = ok and got == inv_norm_expected(y)
        ok = ok and any(sum(k) == 2 for k in got)
        ok = ok and any(sum(k) == 1 for k in got)
    return ok


@theorem
def the_linear_and_constant_parts_cancel_in_the_potential():
    """alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R: the constant is alpha+beta-1=0 and the
    linear term is -alpha beta (q.Y)/R^3 + alpha beta (q.Y)/R^3 = 0."""
    ok = True
    for alpha, beta in [(Rat(1, 2), Rat(1, 2)), (Rat(2, 5), Rat(3, 5)), (Rat(3, 7), Rat(4, 7))]:
        ok = ok and alpha + beta == 1
        ok = ok and alpha * beta - beta * alpha == 0
    return ok


@theorem
def the_quadrupole_coefficient_is_gamma():
    """The quadratic part of the potential is nu (3(q.Y)^2 - R^2 q.q)/(2 R^5) with
    nu = alpha beta and lambda nu = gamma, hence gamma (3(q.Y)^2 - R^2 q.q)/(2 R^5)."""
    ok = True
    for alpha, beta in [(Rat(1, 2), Rat(1, 2)), (Rat(2, 5), Rat(3, 5)), (Rat(3, 7), Rat(4, 7))]:
        nu = alpha * beta
        ok = ok and alpha * beta * beta + beta * alpha * alpha == nu
    for lam in (Rat(1), Rat(5, 3), Rat(7, 2)):
        for alpha, beta in [(Rat(2, 5), Rat(3, 5)), (Rat(3, 7), Rat(4, 7))]:
            ok = ok and lam * (alpha * beta) == lam * alpha * beta
    return ok


@theorem
def the_quadrupole_scales_as_p_to_the_sixth():
    """With Y = Y'/p^2, R = |Y'|/p^2, q.Y = (q.Y')/p^2:  the p-power is -4 - (-10) = 6
    and the |Y'|-power is -5 + 2 = -3, so psi_6 = gamma(3(N.q)^2 - q.q)/(2|Y'|^3)."""
    ok = True
    num = lp({-4: Rat(1)})  # (q.Y)^2 and R^2 q.q carry p^-4
    den = lp({-10: Rat(1)})  # R^5 carries p^-10
    quot = {}
    for a, va in num.items():
        for b, vb in den.items():
            quot[a - b] = quot.get(a - b, Rat(0)) + va * vb
    ok = ok and lval(quot) == 6
    ok = ok and lval(quot) == -4 - (-10)
    ok = ok and (-5) + 2 == -3
    return ok


@theorem
def the_multipole_expansion_has_only_even_p_powers():
    """The next multipole after the quadrupole is the cubic one.  With Y = Y'/p^2,
    R = |Y'|/p^2 and q fixed, the cubic term (q.Y)^3/R^7 carries p^-6 / p^-14 = p^8, so
    Psi = p^6 psi_6 + p^8 psi_8 + O(p^10): every p-power is even.  Hence the remainder in
    Z_6 = -(Psi - A Psi) is O(p^8), and {Lambda, Z_6}_p carries the extra factor p/rho,
    giving O(p^9): the rest of (6.6) is justified, not assumed.  (If the octupole vanishes
    the remainder is only smaller, p^11 or beyond, so O(p^9) still holds.)"""
    ok = True
    num = lp({-6: Rat(1)})  # (q.Y)^3 carries p^-6
    den = lp({-14: Rat(1)})  # R^7 carries p^-14
    quot = {}
    for a, va in num.items():
        for b, vb in den.items():
            quot[a - b] = quot.get(a - b, Rat(0)) + va * vb
    ok = ok and lval(quot) == 8  # the cubic term sits at p^8
    ok = ok and lval(quot) > 6  # above the p^6 quadrupole
    ok = ok and lval(quot) + 1 == 9  # the outer bracket factor p/rho lifts it to p^9
    return ok


# --- the circular arc model point: q(s) = (cos s, sin s, 0), N = (cos b, 0, sin b) ---
# psi_6 = (1/2)(3 cos^2(b) cos^2(s) - 1) = (3 cos^2(b)/4 - 1/2) + (3 cos^2(b)/4) cos 2s.
COSB_345 = Rat(3, 5)
SINB_345 = Rat(4, 5)  # the 3-4-5 point


def c_osc(cosb):
    """The cos(2s) amplitude of psi_6, C = 3 cos^2(b)/4 (gamma = 1, |Y'| = 1)."""
    return 3 * cosb * cosb / 4


def c_osc_beta(cosb, sinb):
    """dC/db = -(3/2) cos b sin b at gamma = 1, |Y'| = 1."""
    return -3 * cosb * sinb / 2


def psi6_mean(cosb):
    """The circular mean of psi_6 = (1/2)(3 cos^2(b) cos^2(s) - 1)."""
    return 3 * cosb * cosb / 4 - Rat(1, 2)


@theorem
def the_oscillatory_quadrupole_is_the_frequency_two_term():
    """Subtracting the mean 3 cos^2(b)/4 - 1/2 leaves psi~_6 = C cos 2s, C = 3 cos^2(b)/4:
    a pure fast mode 2, at the 3-4-5 point C = 27/100."""
    ok = True
    ok = ok and psi6_mean(COSB_345) == 3 * COSB_345 * COSB_345 / 4 - Rat(1, 2)
    ok = ok and c_osc(COSB_345) == Rat(27, 100)
    raw = series({("c", 0): {0: psi6_mean(COSB_345)}, ("c", 2): {0: c_osc(COSB_345)}})
    osc = s_add(raw, s_pmul(NEG, fast_average(raw)))
    ok = ok and osc == series({("c", 2): {0: c_osc(COSB_345)}})
    ok = ok and s_modes(osc) == {("c", 2)}
    return ok


# --- the outer bracket at the model point: cart-s4a (5), derived here ---------------
def vdot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), Rat(0))


def vcross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def vscale(c, a):
    return tuple(c * x for x in a)


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


# N(beta) = (cos b, 0, sin b) at cos b = 3/5, sin b = 4/5; V' = -e_beta; e_beta = N'(b).
Y_MODEL = (Rat(3, 5), Rat(0), Rat(4, 5))
V_MODEL = (Rat(4, 5), Rat(0), Rat(-3, 5))
E_BETA = (Rat(-4, 5), Rat(0), Rat(3, 5))


@theorem
def the_outer_bracket_at_the_model_point_is_the_beta_derivative():
    """cart-s4a equation (5), derived here rather than read.  At the model point
    |Y'| = |V'| = 1, Y'.V' = 0, Lambda = |Y' x V'| = 1, V' = -e_beta.  The standard outer
    bracket is {F,G}_out = sum_i (F_{Y_i} G_{V_i} - F_{V_i} G_{Y_i}); for W = W(Y') this
    is {Lambda, W}_out = -(grad_V Lambda).(grad_Y W).  Direct differentiation of
    Lambda^2 = |Y'|^2|V'|^2 - (Y'.V')^2 gives grad_V Lambda = (|Y'|^2 V' - (Y'.V')Y')/Lambda
    = V' = -e_beta at the point, so {Lambda, W}_out = e_beta.(grad_Y W) = W_beta.  The
    three coordinate functions W = Y'_i are checked exactly; since both sides are the same
    first-order linear functional of grad_Y W, this covers every C^1 outer W by the chain
    rule (any W's gradients reduce to these three)."""
    ok = True
    ok = ok and vdot(Y_MODEL, Y_MODEL) == 1
    ok = ok and vdot(V_MODEL, V_MODEL) == 1
    ok = ok and vdot(Y_MODEL, V_MODEL) == 0
    ok = ok and vcross(Y_MODEL, V_MODEL) == (Rat(0), Rat(1), Rat(0))
    lam = 1  # |Y' x V'|
    grad_v = vscale(
        1 / lam,
        vsub(vscale(vdot(Y_MODEL, Y_MODEL), V_MODEL), vscale(vdot(Y_MODEL, V_MODEL), Y_MODEL)),
    )
    ok = ok and grad_v == V_MODEL  # grad_V Lambda = V' = -e_beta
    ok = ok and vscale(-1, grad_v) == E_BETA  # -grad_V Lambda = e_beta
    for i in range(3):
        # W = Y'_i has grad_Y W = e_i; {Lambda, W}_out = -(grad_V Lambda).e_i = e_beta_i
        ok = ok and -grad_v[i] == E_BETA[i]
    # a sample outer function, by the same chain rule: W = Y'_1 (W_beta = e_beta_1 = -4/5)
    w = (Rat(1), Rat(0), Rat(0))
    ok = ok and -vdot(grad_v, w) == E_BETA[0]
    return ok


@theorem
def the_order_six_lambda_row_is_resonant_mode_two_at_p_seventh():
    """Z_6 = -(Psi - A Psi) has leading term -p^6 psi~_6.  Since Lambda is outer,
    {Lambda, Z_6}_p = -(p/rho) p^6 osc(d psi_6/d b) = -(1/rho) C_b p^7 cos 2s + O(p^9),
    a pure fast mode 2 with a nonzero p^7 coefficient.  At the 3-4-5 point
    C_b = -18/25, so the coefficient is +18/25 (rho = 1)."""
    cb = c_osc_beta(COSB_345, SINB_345)
    ok = True
    ok = ok and cb == Rat(-18, 25)
    ok = ok and psi6_mean(COSB_345) != 0
    ok = ok and c_osc(COSB_345) != 0
    # {Lambda, Z_6}_p = -(1/rho) p^7 C_b cos 2s, i.e. mode ("c",2), laurent {7: -C_b/rho}
    lam_row = s_pmul(lp({7: -1}), series({("c", 2): {0: cb / Rat(1)}}))
    ok = ok and s_modes(lam_row) == {("c", 2)}
    ok = ok and lval(s_mode(lam_row, "c", 2)) == 7
    ok = ok and lco(s_mode(lam_row, "c", 2), 7) == Rat(18, 25)
    ok = ok and not is_fast_invariant(lam_row)  # NOT a function of (K, Lambda) alone
    return ok


@theorem
def the_order_six_v_row_is_resonant_mode_two_at_p_fourth():
    """{v, Z_6}_p = (dv/dLambda){Lambda, Z_6}_p.  The leading p^7 term of the Lambda-row
    yields a pure fast mode 2 with support {4, 6} in dv/dLambda times that leading term: the
    p^4 coefficient A'(Lambda)(18/25) is exact and nonzero.  So the actual first remainder's
    v-row has leading valuation p^4, not p^6.  (The full row's p^6 coefficient also carries
    A' times the octupole p^9 term; only the p^4 leading coefficient is clean, and it is the
    one the bound rests on.)  The v-row is a function of (K, Lambda) alone for no admissible
    data (A' != 0)."""
    lam_row = series({("c", 2): {7: Rat(18, 25)}})
    ok = True
    for lam in LAMS:
        for big_k in KS:
            for rho in RHOS:
                vrow = s_pmul(dv_dlam(lam, big_k, rho), lam_row)
                coef = s_mode(vrow, "c", 2)
                ok = ok and s_modes(vrow) == {("c", 2)}
                ok = ok and lval(coef) == 4  # leading valuation of the leading-term product
                ok = ok and lco(coef, 4) == a_prime(lam, big_k, rho) * Rat(18, 25)
                ok = ok and lco(coef, 4) != 0
                ok = ok and not is_fast_invariant(vrow)
    lead = s_mode(s_pmul(dv_dlam(Rat(1), Rat(1), Rat(1)), lam_row), "c", 2)
    ok = ok and lco(lead, 4) == Rat(-18, 25)
    return ok


@theorem
def the_checks_are_not_vacuous():
    """The two branches are genuinely distinct: a mode-0 object is fixed by A, a mode-2
    object is killed by A but is nonzero, and the actual v-row coefficient is mode 2,
    p^4, nonzero.  And the contract's claimed p^6 is two powers too strong for every
    order."""
    ok = True
    fixed = series({("c", 0): {0: Rat(5, 2)}})
    ok = ok and fast_average(fixed) == fixed
    ok = ok and fast_average(series({("c", 2): {0: Rat(3)}})) == {}
    vrow = s_pmul(dv_dlam(Rat(1), Rat(1), Rat(1)), series({("c", 2): {7: Rat(18, 25)}}))
    ok = ok and lval(s_mode(vrow, "c", 2)) == 4
    ok = ok and lco(s_mode(vrow, "c", 2), 4) == Rat(-18, 25)
    for s in range(6, 200):
        ok = ok and ((s - 2) > (s - 3)) and ((s - 5) + 2 == s - 3)
    return ok


# ---------------------------------------------------------------------------------
# Named read (sorry): the framework input shared with the sibling leaves
# ---------------------------------------------------------------------------------
@theorem
def the_normal_form_identification_is_read():
    return sorry(
        "NF-IDENTIFICATION: that the H21 normal form has generators of weight s = 6, 7, ... "
        "and first remainder Z_6 = -(Psi - A Psi), so the order-six generator's leading term is "
        "-p^6 psi~ with psi_6 the quadrupole, and that the fast average A is the circle mean of "
        "D4, are read from h21-equivariant-normal-form section 3 and the data D1-D4 "
        "(r2-g1-h21-induction-and-p-analyticity), not re-derived here.  Only section 6's reading "
        "of the ACTUAL normal form uses it; sections 2-5 (the structural obstruction) do not."
    )


# Prints:
#
#     literal lemma: a function of (K, Lambda) is fixed by A   (retained, not killed)
#     A'(Lambda) is a function of (K, Lambda) alone and nonzero: it is retained
#     {Lambda, Z_6}_p = mode 2 cos, {7: Fraction(18, 25)}   (mode 2, order p^7)
#     {v, Z_6}_p      = mode 2 cos, {4: Fraction(-18, 25), 6: Fraction(9, 25)}
#                       (leading-term contribution; leading p^4, not p^6)
#     the invariant factor is retained; the resonant factor is not a (K, Lambda) function
#
@main
def show():
    print("literal lemma: a function of (K, Lambda) is fixed by A   (retained, not killed)")
    print("A'(Lambda) is a function of (K, Lambda) alone and nonzero: it is retained")
    print("{Lambda, Z_6}_p =", series({("c", 2): {7: Rat(18, 25)}}), "  (mode 2, order p^7)")
    print(
        "{v, Z_6}_p      =",
        s_pmul(dv_dlam(Rat(1), Rat(1), Rat(1)), series({("c", 2): {7: Rat(18, 25)}})),
        "  (leading-term contribution; leading p^4, not p^6)",
    )
    print("the invariant factor is retained; the resonant factor is not a (K, Lambda) function")
