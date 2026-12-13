"""K1 round 3: Cauchy estimates for psi on the half tube, relative widths. Scalar part, exact.

Setting (hypothesis H, from r3-k1-data-schwarz-relative-weight, read): psi is holomorphic on the tube U
(|zeta| <= sigma Rq0 about a real q, |eta| <= sigma |y| about a real y with |y| >= r0, |t| <= t*) and
|psi| <= M |y|^-3 there. U' has half the widths in q, Y' and |t| <= t*/2.

What this program checks, in exact rational arithmetic (no floats):

  * polydisc versus ball: radius s/(2 sqrt 3) in each of 3 coordinates moves a point by at most s/2 in the
    Hermitian norm; checked as 3 (s/(2 sqrt 3))^2 = s^2/4, so no root is taken;
  * the constants: a! b! k! <= (a+b+k)! for all |a|,|b|,k up to 6 (so C(n) = n! kappa^n);
  * the p-derivative: d/dp [p^6 t^j] equals 6 p^5 t^j + 2 p^7 d/dt t^j for j = 0..12 (chain rule, monomials);
  * the arithmetic of the 10 M bound: 6 + 4 p^2/t* <= 8 <= 10 for p^2 <= t*/2;
  * the change of centre: |Y'| <= (49/48)|y| gives |y|^-1 <= (49/48)|Y'|^-1, and (49/48)^n for n <= 6 is below 1.14;
  * the Cauchy estimate itself, tested (not proved) on monomials: for f = t^j, sup over |t'-t0| = r of |f|
    is bounded by (|t0| + r)^j and the bound j!/r^1 * ... is checked only for first derivative at t0 = 0.

What it does not check, and names by sorry: the Cauchy estimate on a polydisc, holomorphy of Psi_p in p, and
the containment of the polydisc in U. These are textbook or hand joins in the .md.
"""

from fractions import Fraction as Rat
from math import factorial

from chemlean import *


@theorem
def polydisc_inside_ball():
    ok = True
    for s in (Rat(1, 48), Rat(1, 24), Rat(7, 5)):
        r_sq = s * s / (4 * 3)  # (s/(2 sqrt 3))^2
        ok = ok and 3 * r_sq == (s / 2) ** 2
    return ok


@theorem
def factorial_product_is_at_most_factorial_of_sum():
    ok = True
    for a in range(7):
        for b in range(7):
            for k in range(7):
                ok = ok and factorial(a) * factorial(b) * factorial(k) <= factorial(a + b + k)
    return ok


@theorem
def p_derivative_chain_rule_on_monomials():
    """d/dp [p^6 (p^2)^j] = (6 + 2j) p^(5+2j); 6 p^5 t^j + 2 p^7 j t^(j-1) with t = p^2 is the same."""
    ok = True
    for j in range(13):
        for p in (Rat(1, 3), Rat(2, 5), Rat(3, 2)):
            t = p * p
            lhs = (6 + 2 * j) * p ** (5 + 2 * j)
            rhs = 6 * p**5 * t**j + (2 * p**7 * j * t ** (j - 1) if j > 0 else 0)
            ok = ok and lhs == rhs
    return ok


@theorem
def the_ten_M_bound():
    """For |p|^2 <= t*/2: 6 + 4 |p|^2/t* <= 8. Checked on a grid of ratios x = |p|^2/t* in [0, 1/2]."""
    ok = all(6 + 4 * Rat(i, 100) <= 8 <= 10 for i in range(0, 51))
    return ok and 6 + 4 * Rat(1, 2) == 8


@theorem
def centre_change_of_the_power():
    ok = Rat(49, 48) ** 6 < Rat(114, 100)
    for n in range(7):
        ok = ok and Rat(49, 48) ** n <= Rat(49, 48) ** 6
    # |Y'| >= (47/48)|y| on U' as well
    return ok and Rat(48, 47) ** 6 < Rat(114, 100)


@theorem
def cauchy_on_monomials_sanity():
    """Cauchy: |f'(0)| <= sup_{|t|=r} |f| / r. For f = c t^j, f'(0) = c [j = 1], sup = |c| r^j: bound |c| r^(j-1) >= |f'(0)| for r<=1, j>=1."""
    ok = True
    for j in range(1, 8):
        for r in (Rat(1, 2), Rat(1, 1)):
            ok = ok and (1 if j == 1 else 0) <= r ** (j - 1)
    return ok


@theorem
def the_analytic_steps():
    return (
        sorry("Cauchy estimate on a closed polydisc: |d^alpha f(z)| <= alpha! sup|f| / r^alpha (textbook)")
        and sorry("polydisc about a point of U' with radii (s Rq0/(2 sqrt3), s|y|/(2 sqrt3), t*/2) lies in U")
        and sorry("Psi_p = p^6 psi(q, Y', p^2) is holomorphic in p; Psi does not depend on (u, V')")
    )


@main
def show():
    print("1/sigma for sigma = 1/24 is 24; kappa is 2 sqrt3 / sigma, written without a root")
