"""K1 round 3: the constants of the H21 induction in the relative form do not depend on d.

Exact rational arithmetic, no floats. Hypotheses are named in the .md (N, S, J, O, R).

Checked here:
  * the power of |y| in every product the induction forms (inner bracket, outer bracket,
    the rho B bracket, the flow displacement ratios) is <= 0, so each is bounded by a power
    of r0, which is d-free; no positive power of |y| (which could reach 1/d) occurs;
  * the same exponent check for a general weight |y|^-w, w >= 0, and the room left in the
    outer widths (a_Y, a_V) = (|y|^x, |y|^z): the outer exponent is -w - x - z;
  * the loss budget 3 (n-6) delta < sigma/2 for delta = sigma/(6n), n = 7 .. 400;
  * the weight inequalities of the step (all >= s+6 for s >= 6, j >= 2);
  * the mean of (t - pi) against 2 pi-periodic data: (1/2pi) int |t-pi| dt = pi/2 (exactly,
    by the integral of |t-pi| over [0, 2 pi] = pi^2), so the primitive has norm <= pi/omega_min;
  * the recursion of constants is a function of d-free numbers only: it is run on a list of
    sample building-block constants; d is not an argument of any function here.
"""

from fractions import Fraction as Rat

from chemlean import *

H = Rat(1, 2)


def exps(w, x, z):
    """Exponent of |y| in |y|^w * (product of two weight-|y|^-w functions, one derivative each,
    divided by the widths), for each term of the induction."""
    inner = -w - w + w  # F_q G_u / (a_q a_u): widths do not depend on y
    outer_yv = -w - w - x - z + w  # F_Y' G_V' / (a_Y a_V)
    outer_vy = outer_yv
    # rho B: |J'_V'| <= |y|^(-1/2), |J'_Y'| <= |y|^-2.  G weight -w.
    rb_1 = -w - x - H + w  # G_Y' J'_V'  (G_Y' has 1/a_Y)
    rb_2 = -w - z - 2 + w  # G_V' J'_Y'  (G_V' has 1/a_V)
    return inner, outer_yv, outer_vy, rb_1, rb_2


@theorem
def no_positive_power_of_y_with_the_given_widths():
    # w = 3, a_Y = |y|, a_V = |y|^(-1/2)
    e = exps(3, 1, -H)
    return all(v <= 0 for v in e) and e == (-3, -Rat(7, 2), -Rat(7, 2), -Rat(3, 2), -Rat(3, 2))


@theorem
def flow_displacement_ratios_are_not_positive():
    # |X_x| / a_x, G weight -3.  X^q = G_u, X^u = G_q: |y|^-3 (widths constant).
    # X^Y' = (p/rho) G_V' : |y|^-3 * |y|^(1/2) / a_Y ;  X^V' = (p/rho) G_Y' : |y|^-3 / |y| / a_V.
    inner = -3
    ratio_Y = -3 + H - 1
    ratio_V = -3 - 1 - (-H)
    return inner <= 0 and ratio_Y <= 0 and ratio_V <= 0 and ratio_Y == ratio_V == -Rat(7, 2)


@theorem
def room_in_the_outer_widths():
    # outer exponent -w - x - z <= 0 iff x + z >= -w. For w = 3 that is x + z >= -3.
    # The widths used have x + z = 1/2: room of 7/2 powers.
    ok = True
    for xi in range(-12, 13):
        for zi in range(-12, 13):
            x, z = Rat(xi, 2), Rat(zi, 2)
            ok = ok and ((-3 - x - z <= 0) == (x + z >= -3))
    return ok and (1 - H) - (-3) == Rat(7, 2)


@theorem
def width_loss_budget():
    ok = True
    for n in range(7, 401):
        delta = Rat(1, 6 * n)  # sigma = 1
        ok = ok and 3 * (n - 6) * delta < Rat(1, 2)
        ok = ok and 3 * (n - 6) * Rat(1, 2 * n) >= Rat(1, 2) * (1 if n >= 10 else 0)
    return ok


@theorem
def weight_inequalities_of_one_step():
    ok = True
    for s in range(6, 120):
        ok = ok and 2 * s >= s + 6  # ad^2 H0, ad Z_s
        ok = ok and s + 6 >= s + 6  # ad Psibar
        ok = ok and s + 12 >= s + 6  # ad M_s
        ok = ok and 2 * s + 3 >= s + 6  # ad^2 rho B
        ok = ok and 3 * s >= s + 6  # ad^2 Z_s
        ok = ok and 2 * s + 6 >= s + 6  # ad^2 Psibar
        ok = ok and 2 * s + 12 >= s + 6  # ad^2 M_s
        ok = ok and s + 6 >= 12  # A rest lies in Hol_12
    return ok and not (2 * 5 >= 5 + 6)


@theorem
def mean_of_the_sawtooth():
    # int_0^{2 pi} |t - pi| dt = pi^2 ; divided by 2 pi gives pi/2. Pi cancels: use u = t/pi.
    # int_0^2 |u - 1| du = 1  (so pi^2 * 1 / (2 pi) = pi / 2).
    n = 200  # midpoint rule is exact on |u-1| for even n
    s = sum(abs(Rat(2 * i + 1, n) - 1) * Rat(2, n) for i in range(n))  # midpoint rule, exact on |u-1|
    return s == 1


def step(consts, n_steps_left, s, z, m, beta, beta_rho, c_chi, M):
    """One step of the recursion of norms, from d-free numbers only. Returns (z', m', rest)."""
    g = c_chi * z
    rest = (
        Rat(1, 2) * beta * c_chi * z * z  # remainder of H0
        + beta_rho * Rat(1, 2) * beta * g * g  # remainder of rho B
        + beta * M * g + Rat(1, 2) * beta * beta * M * g * g  # Psibar
        + beta * m * g + Rat(1, 2) * beta * beta * m * g * g  # M_s
        + beta * z * g + Rat(1, 2) * beta * beta * z * g * g  # Z_s
    )
    return beta_rho * g + 2 * rest, m + rest, rest


@theorem
def recursion_runs_on_d_free_numbers_only():
    """The map (z_s, m_s) -> (z_(s+1), m_(s+1)) takes beta, beta_rho, c_chi, M, delta and no d.
    Run it for n = 7 .. 11 (exact rationals grow like a tower) with sample constants: every value is a finite rational that is a
    function of (n, the constants) only. (Sample numbers; the point is the signature.)"""
    ok = True
    for n in range(7, 12):
        delta = Rat(1, 6 * n)
        beta = 4 * Rat(7, 3) / delta**2
        beta_rho = 2 * Rat(5, 2) / delta
        c_chi, M = Rat(10, 3), Rat(2)
        z, m = 2 * M, Rat(0)
        for s in range(6, n):
            z, m, r = step(None, n - s, s, z, m, beta, beta_rho, c_chi, M)
            ok = ok and z > 0 and m >= 0 and r >= 0
    return ok


@theorem
def the_analytic_steps():
    return (
        sorry("relative Cauchy on the nested saturated tubes with widths (a_q, a_u, |y|, c_m |y|^(-1/2)), hypothesis S")
        and sorry("existence of the time-one flow, displacement <= delta/2 of each width; Taylor with integral remainder")
        and sorry("D1 to D4 in the relative form and the hypotheses N, O, R of the .md: read, not proved here")
    )


@main
def show():
    print("d is not an argument of any function above")
