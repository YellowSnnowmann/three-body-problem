"""R3 K1: S4a, transfer of the d-free remainder bound to the chart (second attack).

The idea of the .md: compute each chart row of the remainder field as a Poisson bracket
{f, Z_n} of a chart function f with the remainder Z_n, in the Cartesian scaled variables
(Y', V') where the d-free induction leaf bounds Z_n by C p^n |y|^-3. Then multiply by the
chi-clock R^2/H = |Y'|^2/(p^3 Lambda) AT THE SAME POINT. The clock's |y|^2 eats two of the
three powers of the weight. Every row ends with a power of |y| that is <= -1, so it is d-free.
The only d left is the Cauchy radius (sigma' d in tau, sigma' (1 - e0) >= sigma' c1 d in theta):
one d^-1 per derivative, so beta0 = 9 and beta1 = 0.

Checks here, in exact rationals (no floats):
  * the |y|-exponent of every chart row of X_{Z_n}, from the exponents of the Cartesian partials;
  * that the clock factor plus each row exponent is <= -1 (so only |y| >= 1/16 is used, never |y| <= 4 rho K/d);
  * that the pointwise product beats the product of the two sups (16 against C d^-2);
  * the clock identity R^2/H = |Y'|^2/(p^3 Lambda) from R = |Y'|/p^2, H = Lambda/p;
  * relative Cauchy: one d^-1 per derivative, nine in all;
  * the displacement sum over the generators, geometric, d-free;
  * 1 - e >= (1 - e^2)/2 on [0, 1] (the theta radius is >= c1 d);
  * the ledger: b0 = beta0 + 27 beta1 + 27 = 36, b1 = 0, P3 exponent 12/(n - 3).

What it does not check is named by sorry: the analysis (tubes, Cauchy on them, flows), the inherited
hypotheses of the two dependency leaves, and the identification of charts.
"""

from fractions import Fraction as Rat

from chemlean import *

# Exponents of |y| of the Cartesian partials of the remainder Z_n on the induction tube.
# |Z_n| <= C p^n |y|^-3 (d-free leaf, theorem of section 6); Cauchy widths |y| in Y', c_m |y|^-1/2 in V'.
Z_W = Rat(-3)
DZ_DY = Z_W - 1  # width |y|
DZ_DV = Z_W + Rat(1, 2)  # width |y|^-1/2

# Exponents of |y| of the Cartesian partials of each outer chart function, on the chart tube,
# at a point where the chart values are those of the chart point (|Lam| <= C, |ev| <= C, e ~ 1).
# Bounds used: |Y'| ~ |y|, |V'| <= C |y|^-1/2, |Y'||V'| <= C |y|^(1/2), |y| >= 1/16.
CHART = {
    # tau = rho (k0/|Y'| - V'.V'/2): d_Y' ~ |y|^-2, d_V' = -rho V' ~ |y|^-1/2
    "tau": (Rat(-2), Rat(-1, 2)),
    # Lam = Y' x V': d_Y' ~ |V'|, d_V' ~ |Y'|  (Lambda, m: times C/Lambda_-, same exponent)
    "Lam": (Rat(-1, 2), Rat(1)),
    # ev = V' x Lam/k0 - Y'/|Y'|: d_Y' ~ |V'|^2 + 1/|y| ~ |y|^-1, d_V' ~ |Lam| + |Y'||V'| ~ |y|^(1/2)
    "ev": (Rat(-1), Rat(1, 2)),
    # the direction Y'/|Y'| that enters theta: d_Y' ~ 1/|y|, no V'
    "dir": (Rat(-1), None),
}


def outer_row_exponent(name):
    """|y|-exponent of {f, Z_n}_out = sum f_Y' Z_V' - f_V' Z_Y' (times p/rho, which is the extra p)."""
    fy, fv = CHART[name]
    terms = [fy + DZ_DV]
    if fv is not None:
        terms.append(fv + DZ_DY)
    return max(terms)


def row_exponents():
    rows = {name: outer_row_exponent(name) for name in CHART}
    # theta: from (Y'.ehat, Y'.nhat)/|Y'|; its rate is <= C (dir rate + frame rate); frame from ev and m (Lam)
    rows["theta"] = max(rows["dir"], rows["ev"], rows["Lam"])
    rows["inner"] = Z_W  # inner bracket, d-free inner widths (hand join JI)
    return rows


CLOCK = Rat(2)  # R^2/H = |Y'|^2/(p^3 Lambda): |y|^2, with Lambda >= Lambda_-/2 on the chart tube


@theorem
def every_chart_row_of_the_remainder_field_has_a_nonpositive_power_of_y():
    """Rows of X_{Z_n}: tau -9/2, Lam -3, ev -7/2, dir -7/2, theta -3, inner -3."""
    r = row_exponents()
    want = {"tau": Rat(-9, 2), "Lam": Rat(-3), "ev": Rat(-7, 2), "dir": Rat(-7, 2), "theta": Rat(-3), "inner": Rat(-3)}
    return r == want


@theorem
def the_clock_eats_two_of_the_three_powers_of_the_weight_in_every_row():
    """clock exponent + row exponent <= -1 for every row, and = -1 for the worst rows (Lam, theta, inner)."""
    r = row_exponents()
    after = {k: CLOCK + v for k, v in r.items()}
    return all(v <= -1 for v in after.values()) and max(after.values()) == -1


@theorem
def the_pointwise_product_is_d_free_while_the_product_of_sups_is_not():
    """On r0 <= |y| <= 4 rho K/d: |y|^2 * |y|^-3 = |y|^-1 <= 16 (d-free).
    The sups taken apart give (4 rho K/d)^2 * 16^3 = 65536 rho^2 K^2 d^-2, which grows as d -> 0."""
    r0 = Rat(1, 16)
    ok = True
    for rho_k in (Rat(1, 10), Rat(1), Rat(5)):
        for d in (Rat(1, 1000), Rat(1, 100), rho_k / 24):
            ymax = 4 * rho_k / d
            for y in (r0, Rat(1, 2), Rat(1), ymax / 2, ymax):
                ok = ok and y**CLOCK * y**Z_W <= r0 ** (-1)
            sup_apart = ymax**CLOCK * r0**Z_W
            ok = ok and sup_apart == 65536 * rho_k**2 / d**2
    return ok


@theorem
def the_chi_clock_is_y_squared_over_p_cubed_lambda():
    """R = |Y'|/p^2 and H = Lambda/p give R^2/H = |Y'|^2/(p^3 Lambda), exactly."""
    ok = True
    for y in (Rat(1, 16), Rat(3, 2), Rat(400)):
        for p in (Rat(1, 10), Rat(1, 3)):
            for lam in (Rat(1, 2), Rat(2)):
                big_r = y / p**2
                big_h = lam / p
                ok = ok and big_r**2 / big_h == y**2 / (p**3 * lam)
    return ok


def _fact(k):
    r = 1
    for i in range(2, k + 1):
        r *= i
    return r


@theorem
def relative_cauchy_costs_one_power_of_one_over_d_per_derivative():
    """Polydisc radius r0 d in tau and theta, r0 elsewhere (0 < r0 <= 1, 0 < d <= 1): the multi-index
    (i in tau or theta, j elsewhere) costs (i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9 for i + j <= 9."""
    ok = True
    for r0 in (Rat(1, 48), Rat(1, 5), Rat(1)):
        for d in (Rat(1, 1000), Rat(1, 10), Rat(1)):
            for i in range(0, 10):
                for j in range(0, 10 - i):
                    cost = _fact(i + j) * r0 ** (-(i + j)) * d ** (-i)
                    ok = ok and cost <= _fact(9) * r0 ** (-9) * d ** (-9)
    return ok


@theorem
def the_displacement_of_the_generators_sums_geometrically():
    """sum_{s=6}^{n-1} p^(s+1) <= 2 p^7 and sum p^s <= 2 p^6 for p <= 1/2, every n up to 60. No d."""
    ok = True
    for p in (Rat(1, 2), Rat(1, 3), Rat(1, 100)):
        for n in range(7, 61):
            ok = ok and sum(p ** (s + 1) for s in range(6, n)) <= 2 * p**7
            ok = ok and sum(p**s for s in range(6, n)) <= 2 * p**6
    return ok


@theorem
def one_minus_e_is_at_least_half_of_one_minus_e_squared():
    """1 - e >= (1 - e^2)/2 for e in [0, 1] (so the theta radius sigma'(1 - e0) is >= sigma' c1 d)."""
    return all(1 - e >= (1 - e * e) / 2 for e in (Rat(k, 64) for k in range(0, 65)))


@theorem
def the_ledger_with_beta0_nine_and_beta1_zero():
    """b0 = beta0 + 27 beta1 + 27, b1 = beta1 (contract section 4). P3: d^-(beta0 + 3) p^(n-3) <= c."""
    beta0, beta1 = 9, 0
    b1 = beta1
    b0 = beta0 + 27 * beta1 + 27
    ok = (b0, b1) == (36, 0)
    for n in range(4, 40):
        ok = ok and Rat(beta0 + beta1 * n + 3, n - 3) == Rat(12, n - 3)
    return ok


@theorem
def the_steps_that_are_shown_by_hand_or_inherited():
    return (
        sorry("H1 inherited: |Z_n| <= C_n p^n |y|^-3 and |G_s| <= C_s p^s |y|^-3 on T_(sigma/2), d-free, with the time-one flows moving each coordinate by <= delta/2 of its width (r3-k1-data-d-free-induction-constants, proved-conditional there: R, N, S incl. (S2), J, O, D1)")
        and sorry("H2 inherited: (I) of r3-k1-data-outer-relative-chart: Psi maps the chart tube T_sigma' (sigma' d in tau, sigma' (1 - e0) in theta, sigma' in Lambda and frame) into the Cartesian tube R_(C_I sigma'), with Lambda band J3 and constants not collected there")
        and sorry("hand: Cauchy on the induction tube for Z_n and G_s, the Cartesian partial bounds of tau, Lam, ev, Y'/|Y'| on the chart tube, and the bracket sums of section 3 of the .md")
        and sorry("JI: the inner chart functions (a, b, lambda, kappa, eta, k) have d-free Cartesian partials on the inner tube (inner part of CH_strip; saturated-tube leaf)")
        and sorry("JC: the contract chart (lambda, theta, t, z) is an analytic change of the chart used here with d-free Jacobian away from t, and t = tau; so its polydiscs of radius r0 d sit in T_sigma'")
        and sorry("JR: Z_n and G_s are invariant under the diagonal rotation (h21 equivariant), so the rates descend to the reduced flow on the slice g = g0, with the slice term of the same size")
        and sorry("reality: real chart point, real Z_n, real flows give real C^9 = complex derivatives (r3-k1-data-reality-of-generators)")
    )


# Prints:
#
#     row exponents after the clock: {'tau': Fraction(-5, 2), 'Lam': Fraction(-1, 1), 'ev': Fraction(-3, 2), 'dir': Fraction(-3, 2), 'theta': Fraction(-1, 1), 'inner': Fraction(-1, 1)}
#     beta0 = 9, beta1 = 0, beta0' = 9, p0 free of d
#
@main
def show():
    print("row exponents after the clock:", {k: CLOCK + v for k, v in row_exponents().items()})
    print("beta0 = 9, beta1 = 0, beta0' = 9, p0 free of d")
