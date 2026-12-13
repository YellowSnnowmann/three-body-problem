"""R3 K1: d-free constants (r0, Rq0) read off the real set K of r2-g2-normal-form-domain-contains-arc.

Checks, in exact rational arithmetic (no floats):
  * Rq0: the largest value of a (1 + e) on a in [7/10, 13/10], e in [0, 3/10] is 169/100 = 1.69 (corner;
    the function is increasing in both). The smallest r is 49/100. 1.69 is attained, so it is sharp.
  * Kepler step in scalar form: with 1/a = 2/r - u2, s2 = r^2 u2 - m (m >= 0, m = (q.u)^2), e2 = 1 - s2/a,
    one has a^2 e2 - (r - a)^2 = a m. So (r - a)^2 <= a^2 e2, i.e. a(1-e) <= r <= a(1+e). Checked as an
    exact identity on a grid of rational points (the identity itself is polynomial; the .md shows it by hand).
  * r0 = 1/16 and Rq0 = 169/100 give t* = r0/(20 Rq0) = 5/2704, a pure number: no d, no outer ellipse.
  * |Y'| <= 4 rho K/d and |V'|^2/2 <= 16 K: the chain tau >= d/4 => K/|Y'| >= d/(4 rho), and
    |V'|^2/2 <= K/|Y'| <= 16 K when |Y'| >= 1/16. Checked on a grid of (rho, K, d), with the bounds as exact rationals.
  * the bounds on |V'|^2/2 and |Y'| are strict-compatible: 1/16 <= |Y'| <= 4 rho K/d is nonempty iff d <= 64 rho K,
    and the family constraint 24 d <= rho K implies it (so the |Y'| window of K is not empty).

What it does not check, and names by sorry: the vector facts |q| = r, |s| <= |q||u| (Cauchy-Schwarz for q x u),
the identity |b|^2 = 1 - |s|^2/a for b = u x s - q/r, the definition of tau as a function of (Y', V'), and
that the chart variables (a, b, c) have the meanings of the .md (read from h41 and r2-g2, not rederived).
"""

from fractions import Fraction as Rat

from chemlean import *

A_LO, A_HI = Rat(7, 10), Rat(13, 10)
E_HI = Rat(3, 10)
R0 = Rat(1, 16)


@theorem
def the_largest_outer_radius_on_k_is_169_over_100():
    top = A_HI * (1 + E_HI)
    ok = top == Rat(169, 100)
    # monotone: a (1 + e) <= A_HI (1 + E_HI) on a grid of the box
    for i in range(0, 13):
        for j in range(0, 7):
            a = A_LO + (A_HI - A_LO) * Rat(i, 12)
            e = E_HI * Rat(j, 6)
            ok = ok and a * (1 + e) <= top
    return ok


@theorem
def the_smallest_inner_radius_on_k_is_49_over_100():
    low = A_LO * (1 - E_HI)
    ok = low == Rat(49, 100)
    for i in range(0, 13):
        for j in range(0, 7):
            a = A_LO + (A_HI - A_LO) * Rat(i, 12)
            e = E_HI * Rat(j, 6)
            ok = ok and a * (1 - e) >= low
    return ok


@theorem
def the_kepler_range_identity():
    """a^2 e2 - (r - a)^2 = a m, with e2 = 1 - s2/a, s2 = r^2 u2 - m, u2 = 2/r - 1/a."""
    ok = True
    for a in (Rat(7, 10), Rat(1), Rat(13, 10)):
        for r in (Rat(49, 100), Rat(1, 2), Rat(1), Rat(3, 2), Rat(169, 100)):
            u2 = 2 / r - 1 / a
            if u2 < 0:
                continue
            for k in range(0, 5):
                m = r * r * u2 * Rat(k, 4)  # 0 <= m <= r^2 u2 (so s2 >= 0)
                s2 = r * r * u2 - m
                e2 = 1 - s2 / a
                ok = ok and a * a * e2 - (r - a) ** 2 == a * m and a * m >= 0
    return ok


@theorem
def the_branch_lemma_constants_are_pure_numbers():
    rq0 = Rat(169, 100)
    tstar = R0 / (20 * rq0)
    return tstar == Rat(5, 2704) and 2704 == 16 * 13 * 13 and tstar > 0


@theorem
def the_outer_bounds_follow_from_tau_at_least_d_over_4():
    """tau = rho (K/|Y'| - |V'|^2/2) >= d/4, |V'|^2/2 >= 0  =>  |Y'| <= 4 rho K/d; and |V'|^2/2 <= K/|Y'| <= 16 K."""
    ok = True
    for rho in (Rat(1, 4), Rat(1, 2), Rat(1), Rat(2)):
        for k in (Rat(1), Rat(9, 4), Rat(4), Rat(25, 4)):
            for d in (Rat(1, 100), Rat(1, 10), Rat(1, 4)):
                ymax = 4 * rho * k / d
                # at |Y'| = ymax with V' = 0: tau = rho K/ymax = d/4 exactly (the edge of K)
                ok = ok and rho * k / ymax == d / 4
                # any larger |Y'| gives tau < d/4 even with V' = 0
                for f in (Rat(11, 10), Rat(2), Rat(10)):
                    ok = ok and rho * k / (ymax * f) < d / 4
                # lower end: |Y'| = 1/16 gives K/|Y'| = 16 K
                ok = ok and k / R0 == 16 * k
    return ok


@theorem
def k_is_not_empty_for_the_family_constraint():
    """1/16 <= 4 rho K/d  <=>  d <= 64 rho K. The family has 24 d <= rho K, so d <= rho K/24 <= 64 rho K."""
    ok = True
    for rho_k in (Rat(1, 10), Rat(1), Rat(5)):
        d = rho_k / 24
        ok = ok and R0 <= 4 * rho_k / d and d <= 64 * rho_k
    return ok


@theorem
def the_vector_and_definition_joins():
    return (
        sorry("|q| = r; s = q x u, |s| <= |q||u|; |b|^2 = 1 - |s|^2/a for b = u x s - q/r (vector algebra, mu = 1)")
        and sorry("the chart variables (a, b, c, tau, |Y'|) mean what r2-g2 section 2 says (read, not rederived)")
        and sorry("rho > 0 and K > 0 (mass constants of the family)")
    )


@main
def show():
    print("Rq0 =", A_HI * (1 + E_HI), " r_min =", A_LO * (1 - E_HI), " r0 =", R0, " t* =", R0 / (20 * Rat(169, 100)))
