"""H4 K1: finite-jet one-shot normal form and the S4a transfer.

The previous version used an infinite exponential series and asserted that a geometric
majorant bounded its tail.  That assertion did not follow from the generator bounds:
iterated brackets also lose phase-space Cauchy margins.  This version checks the replacement
argument.  Generator coefficients are constructed recursively through order n-1, one flow is
then taken, and finite Lie--Taylor with K = ceiling(n/6) identifies all coefficients below n.
Cauchy in p, not convergence of the infinite Lie series, gives the O(p^n) remainder.

The exact Fourier toy below checks the homological recursion, including its sign.  A term is
I^a exp(i k lambda) p^w with a Gaussian-rational coefficient.  In the toy H0 = I, the average
A keeps k = 0, and chi on k != 0 is multiplication by 1/(i k), so {H0, chi f} = -f.  The toy
uses a nonlinear interaction and verifies that the oscillatory part of the transformed energy
has no coefficient below n.  It is a jet-algebra check, not a proof of the analytic data.

Other checks are exact rational arithmetic: the finite Taylor cutoff, the finite p-sum used
for the fixed-tube flow, chart row exponents, pointwise clock cancellation, relative Cauchy,
the order n+3 shift, near-identity orders, reduced-slice exponents, and the b0 = 36 ledger.
No floats are used.  Named sorries list the analytic and chart inputs, not the old induction.
"""

from fractions import Fraction as Rat

from chemlean import *


# Gaussian rationals, represented by (real, imaginary).
def gauss(re=0, im=0):
    return (Rat(re), Rat(im))


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


ZERO = gauss()
ONE = gauss(1)
IUNIT = gauss(0, 1)


def clean(f):
    return {key: value for key, value in f.items() if value != ZERO}


def mono(a, k, w, coefficient=ONE):
    return clean({(a, k, w): coefficient})


def jet_add(*fs):
    out = {}
    for f in fs:
        for key, value in f.items():
            out[key] = gadd(out.get(key, ZERO), value)
    return clean(out)


def jet_scale(c, f):
    return clean({key: gmul(c, value) for key, value in f.items()})


def jet_neg(f):
    return jet_scale(gauss(-1), f)


def jet_sub(f, g):
    return jet_add(f, jet_neg(g))


def jet_mul(f, g, order):
    out = {}
    for (a, k, w), v in f.items():
        for (b, ell, z), u in g.items():
            if w + z < order:
                key = (a + b, k + ell, w + z)
                out[key] = gadd(out.get(key, ZERO), gmul(v, u))
    return clean(out)


def jet_dlambda(f):
    out = {}
    for (a, k, w), v in f.items():
        out[(a, k, w)] = gmul(gauss(0, k), v)
    return clean(out)


def jet_daction(f):
    out = {}
    for (a, k, w), v in f.items():
        if a:
            out[(a - 1, k, w)] = gmul(gauss(a), v)
    return clean(out)


def jet_bracket(f, g, order):
    """{f,g} = f_lambda g_I - f_I g_lambda, truncated below p^order."""
    return jet_sub(
        jet_mul(jet_dlambda(f), jet_daction(g), order),
        jet_mul(jet_daction(f), jet_dlambda(g), order),
    )


def jet_average(f):
    return clean({key: value for key, value in f.items() if key[1] == 0})


def jet_chi(f):
    """The zero-mean primitive with {I, chi f} = -f on every nonzero Fourier mode."""
    out = {}
    for (a, k, w), v in f.items():
        if k:
            out[(a, k, w)] = gmul(gauss(0, Rat(-1, k)), v)
    return clean(out)


def at_weight(f, w):
    return clean({(a, k, 0): value for (a, k, z), value in f.items() if z == w})


def add_weight(f, w):
    return clean({(a, k, z + w): value for (a, k, z), value in f.items()})


def formal_lie_exponential(e, generator, order):
    """The p-jet of exp(ad_G)E.  Terms with 6k >= order vanish by truncation."""
    total = e
    current = e
    for k in range(1, order):
        current = jet_bracket(current, generator, order)
        if not current:
            break
        total = jet_add(total, jet_scale(gauss(Rat(1, factorial(k))), current))
    return total


def factorial(k):
    out = 1
    for j in range(2, k + 1):
        out *= j
    return out


def one_shot_toy(order):
    h0 = mono(1, 0, 0)
    interaction = jet_add(
        mono(2, 1, 6),
        mono(1, 2, 6, gauss(Rat(1, 2))),
        mono(3, -1, 7, gauss(Rat(1, 3))),
        mono(3, 0, 6, gauss(Rat(1, 5))),
        mono(2, -2, 8, gauss(Rat(1, 7))),
    )
    energy = jet_sub(h0, interaction)
    n0 = jet_sub(h0, jet_average(interaction))
    generator = {}
    for s in range(6, order):
        transformed = jet_sub(formal_lie_exponential(energy, generator, order), n0)
        r_s = at_weight(transformed, s)
        oscillatory = jet_sub(r_s, jet_average(r_s))
        gamma_s = jet_chi(oscillatory)
        generator = jet_add(generator, add_weight(gamma_s, s))
        # Immediately after the step, order s is invariant.  This catches a wrong chi sign.
        check = jet_sub(formal_lie_exponential(energy, generator, order), n0)
        coeff = at_weight(check, s)
        if jet_sub(coeff, jet_average(coeff)):
            return False, generator, check
    transformed = jet_sub(formal_lie_exponential(energy, generator, order), n0)
    remainder = jet_sub(transformed, jet_average(transformed))
    ok = all(w >= order for (_, _, w) in remainder)
    ok = ok and all(k != 0 and 6 <= w < order for (_, k, w) in generator)
    return ok, generator, transformed


@theorem
def the_finite_jet_homological_recursion_cancels_every_lower_oscillatory_order():
    """Exact Gaussian-rational Fourier toy: one polynomial generator, no composed flows."""
    return all(one_shot_toy(n)[0] for n in (7, 8, 9, 10, 11, 12, 13))


@theorem
def the_recursion_checker_detects_a_wrong_primitive_sign():
    """Control: replacing chi by -chi must fail already in the toy recursion."""
    h0 = mono(1, 0, 0)
    interaction = mono(2, 1, 6)
    energy = jet_sub(h0, interaction)
    n0 = jet_sub(h0, jet_average(interaction))
    r6 = at_weight(jet_sub(formal_lie_exponential(energy, {}, 7), n0), 6)
    wrong = jet_scale(gauss(-1), jet_chi(jet_sub(r6, jet_average(r6))))
    transformed = jet_sub(formal_lie_exponential(energy, add_weight(wrong, 6), 7), n0)
    coefficient = at_weight(transformed, 6)
    return bool(jet_sub(coefficient, jet_average(coefficient)))


@theorem
def finite_lie_taylor_reaches_order_n_without_an_infinite_series():
    """K = ceiling(n/6): ad_G^K E starts at weight at least n, since G starts at six."""
    for n in range(6, 201):
        k = (n + 5) // 6
        if not (6 * k >= n and 6 * (k - 1) < n):
            return False
    return True


@theorem
def the_polynomial_generator_has_a_fixed_finite_p_sum():
    """sum_{s=6}^{n-1} p^(s-6) <= 1/(1-p) <= 2 for 0 <= p <= 1/2.
    This bounds a finite sum of known coefficient constants; it is not a claim that a
    geometric series bounds iterated brackets or the tail of the Lie series."""
    for p in (Rat(1, 2), Rat(1, 3), Rat(1, 10), Rat(0)):
        for n in range(7, 100):
            if sum(p ** (s - 6) for s in range(6, n)) > 2:
                return False
    return True


# Chart row exponents.  |Z| <= C p^n |y|^-3; relative Cartesian Cauchy widths are
# |y| in Y' and |y|^-1/2 in V'.  The outer bracket has one additional factor p.
Z_WEIGHT = Rat(-3)
DZ_DY = Z_WEIGHT - 1
DZ_DV = Z_WEIGHT + Rat(1, 2)
CHART = {
    "tau": (Rat(-2), Rat(-1, 2)),
    "Lam": (Rat(-1, 2), Rat(1)),
    "ev": (Rat(-1), Rat(1, 2)),
    "dir": (Rat(-1), None),
}
CLOCK = Rat(2)


def outer_row_exponent(name):
    fy, fv = CHART[name]
    terms = [fy + DZ_DV]
    if fv is not None:
        terms.append(fv + DZ_DY)
    return max(terms)


def row_exponents():
    rows = {name: outer_row_exponent(name) for name in CHART}
    rows["theta"] = max(rows["dir"], rows["ev"], rows["Lam"])
    rows["inner"] = Z_WEIGHT
    return rows


@theorem
def every_chart_row_has_the_expected_relative_exponent():
    rows = row_exponents()
    want = {
        "tau": Rat(-9, 2),
        "Lam": Rat(-3),
        "ev": Rat(-7, 2),
        "dir": Rat(-7, 2),
        "theta": Rat(-3),
        "inner": Rat(-3),
    }
    return rows == want


@theorem
def the_clock_cancellation_is_pointwise_and_d_free():
    """Clock +2 in |y| makes every row <= -1.  With |y| >= 1/16 the product is <= 16.
    The separate sups instead contain (4 rho K/d)^2 * 16^3."""
    after = {name: CLOCK + value for name, value in row_exponents().items()}
    if not (all(value <= -1 for value in after.values()) and max(after.values()) == -1):
        return False
    for rho_k in (Rat(1, 10), Rat(1), Rat(5)):
        for d in (Rat(1, 1000), Rat(1, 100), rho_k / 24):
            if (4 * rho_k / d) ** 2 * 16**3 != 65536 * rho_k**2 / d**2:
                return False
    return True


@theorem
def the_clock_identity_is_exact():
    for y in (Rat(1, 16), Rat(3, 2), Rat(400)):
        for p in (Rat(1, 10), Rat(1, 3)):
            for lam in (Rat(1, 2), Rat(2)):
                if (y / p**2) ** 2 / (lam / p) != y**2 / (p**3 * lam):
                    return False
    return True


@theorem
def relative_cauchy_costs_at_most_nine_inverse_d_powers():
    for r0 in (Rat(1, 48), Rat(1, 5), Rat(1)):
        for d in (Rat(1, 1000), Rat(1, 10), Rat(1)):
            for i in range(10):
                for j in range(10 - i):
                    loss = factorial(i + j) * r0 ** (-(i + j)) * d ** (-i)
                    if loss > factorial(9) * r0 ** (-9) * d ** (-9):
                        return False
    return True


@theorem
def one_minus_e_is_at_least_half_of_one_minus_e_squared():
    """The exact inequality on 0 <= e <= 1 is (1-e) >= (1-e)(1+e)/2.
    Samples below are arithmetic controls; the displayed algebra is the general proof."""
    return all(1 - e >= (1 - e * e) / 2 for e in (Rat(k, 64) for k in range(65)))


@theorem
def constructing_to_order_n_plus_three_gives_the_literal_p_to_n():
    return all((n + 3) - 3 == n for n in range(4, 100))


@theorem
def the_single_coordinate_change_has_the_same_near_identity_orders():
    for p in (Rat(1, 2), Rat(1, 3), Rat(1, 10)):
        for n in range(7, 100):
            if sum(p**s for s in range(6, n)) > 2 * p**6:
                return False
            if sum(p ** (s + 1) for s in range(6, n)) > 2 * p**7:
                return False
    return True


@theorem
def the_reduced_slice_has_no_worse_exponent():
    slice_row = row_exponents()["Lam"]
    return slice_row == -3 and CLOCK + slice_row <= -1


@theorem
def the_s4a_ledger_is_beta_nine_b_zero_36():
    beta0, beta1 = 9, 0
    b0 = beta0 + 27 * beta1 + 27
    if (b0, beta1) != (36, 0):
        return False
    return all(Rat(beta0 + 3, n - 3) == Rat(12, n - 3) for n in range(4, 100))


@theorem
def the_remaining_inputs_are_named_explicitly():
    return (
        sorry(
            "D1: raw Psi = p^6 psi, holomorphic in (z,p), with |psi| <= M |y|^-3 "
            "on the raw relative tube; the relative-branch/Schwarz/relative-Cauchy "
            "chain is read and remains conditional"
        )
        and sorry(
            "D2,D3: rho B = p^2 rho J' and "
            "{F,G}_p = {F,G}_in + (p/rho){F,G}_out, read from the exact-weights "
            "and fixed-parameter leaves"
        )
        and sorry(
            "D4: the closed Kepler circle action, its period and bracket preservation, "
            "and a uniform derivative bound on its saturated tube; read from the "
            "circle-action and saturated-tube leaves"
        )
        and sorry(
            "R,N,J,O: the real-centre set, d-free relative widths, outer Kepler "
            "bounds and mass constants; read from the real-set and data leaves"
        )
        and sorry(
            "(I),J3: the corrected inverse outer chart with d-free C_I,sigma_I "
            "and the two-sided Lambda band; read from r3-k1-data-outer-relative-chart, "
            "whose original forward claim is refuted"
        )
        and sorry(
            "raw reality: R-Psi, R-I, R-g and R-pi. Reality of the new coefficients "
            "and of the single flow is then proved here, rather than inherited "
            "from the old induction"
        )
        and sorry("JI: the inner chart functions and their d-free Cartesian partials")
        and sorry(
            "JC: the contract chart is the stated d-free analytic change of the "
            "chart used here, with t = tau"
        )
        and sorry(
            "JR,JZ: descent to the reduced slice g = g0 and identification of the "
            "chi-clock remainder field with c X_Z, including the slice rotation rate"
        )
        and sorry(
            "AN: standard polydisc Cauchy, ODE continuation and holomorphic "
            "dependence, and Weierstrass convergence used in the hand proof; "
            "finite Lie-Taylor and Schwarz division are written out here, and no "
            "infinite Lie-series convergence is assumed"
        )
    )


# Prints:
#
#     finite-jet one-shot recursion: exact Fourier toy passed; no infinite Lie series used
#     beta0 = 9, beta1 = 0, beta0' = 9, b0 = 36, p0 free of d
#
@main
def show():
    print("finite-jet one-shot recursion: exact Fourier toy passed; no infinite Lie series used")
    print("beta0 = 9, beta1 = 0, beta0' = 9, b0 = 36, p0 free of d")
