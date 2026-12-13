"""Leaf r2-g10-textbook-legendre-bernstein-gradient: |d/dg P_l(cos g)| <= l, by the Laplace integral.

Joins by reading (no program checks them):
  1. The Laplace first integral P_l(cos g) = (1/pi) int_0^pi (cos g + i sin g cos t)^l dt is a
     textbook fact (Szego), recalled and not read. The .md derives it from the generating
     function; that derivation uses two more recalled facts. Here it is a named sorry, though
     the program checks it exactly at a rational point for l <= 30 (check 3).
  2. Differentiation under the integral sign (smooth integrand on a compact interval) and
     |int f| <= int |f| are standard calculus, not checked here.
  3. The reduction |q x grad(|q|^l P_l(cos g))| = |q|^l |T'(g)| is vector calculus in the .md.
  4. The sup bound over all real g is argued in the .md; the program checks a finite grid only.
  5. Float or exact grid checks below are evidence, never proof.
No outside source was read.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *

# ------------------------------------------------------------------ the two modulus bounds


@theorem
def the_base_has_modulus_at_most_one():
    """|c + i s u|^2 = c^2 + s^2 u^2 = (c^2 + s^2) - s^2 (1 - u^2), with c^2 + s^2 = 1 and |u| <= 1."""
    c, s, u = (unknown(n) for n in ("c", "s", "u"))
    return show(c**2 + s**2 * u**2 == (c**2 + s**2) - s**2 * (1 - u**2))


@theorem
def the_base_derivative_has_modulus_at_most_one():
    """|-s + i c u|^2 = s^2 + c^2 u^2 = (c^2 + s^2) - c^2 (1 - u^2)."""
    c, s, u = (unknown(n) for n in ("c", "s", "u"))
    return show(s**2 + c**2 * u**2 == (c**2 + s**2) - c**2 * (1 - u**2))


@theorem
def the_derivative_of_the_base_is_minus_sin_plus_i_cos_u():
    """d/dg (cos g + i sin g u) = -sin g + i cos g u: the derivative of cos is -sin, of sin is cos."""
    return sorry("d/dg cos = -sin and d/dg sin = cos: elementary calculus, not encoded")


# ------------------------------------------------------------------ the general claim


@theorem
def the_laplace_integral_is_the_legendre_polynomial():
    """P_l(cos g) = (1/pi) int_0^pi (cos g + i sin g cos t)^l dt, for every l >= 0 and real g."""
    return sorry("Laplace first integral (Szego); the .md derives it from the generating function")


@theorem
def the_gradient_of_the_legendre_trig_polynomial_is_at_most_l():
    """|d/dg P_l(cos g)| <= l for every real g and l >= 0.

    T'(g) = (l/pi) int_0^pi z^{l-1} w dt with z = cos g + i sin g cos t, w = -sin g + i cos g cos t.
    |z| <= 1 and |w| <= 1 (the two theorems above), so |T'| <= (l/pi) * pi = l.
    """
    return sorry(
        "differentiate under the integral and bound the modulus: calculus, in the .md section 3"
    )


# ------------------------------------------------------------------ exact evidence on a grid


def legendre(l, x):
    p0, p1 = Q(1), x
    if l == 0:
        return p0
    for n in range(1, l):
        p0, p1 = p1, ((2 * n + 1) * x * p1 - n * p0) / (n + 1)
    return p1


def legendre_prime(l, x):
    """P_l'(x) from (x^2 - 1) P_l' = l (x P_l - P_{l-1}), valid for |x| < 1."""
    if l == 0:
        return Q(0)
    return l * (x * legendre(l, x) - legendre(l - 1, x)) / (x * x - 1)


def laplace(l, c, s2):
    """(1/pi) int (c + i s u)^l dt, u = cos t, with moments (1/pi) int u^{2k} dt = C(2k,k)/4^k.

    Odd powers of u integrate to 0, and (i s)^{2k} = (-s^2)^k, so the result is real.
    """
    return sum(
        comb(l, 2 * k) * c ** (l - 2 * k) * (-s2) ** k * Q(comb(2 * k, k), 4**k)
        for k in range(l // 2 + 1)
    )


GRID = [Q(k, 20) for k in range(-19, 20)]


@theorem
def the_laplace_sum_matches_the_recurrence_exactly_for_l_up_to_30():
    """Check 3: exact equality at every grid point, l = 0..30. Evidence for the textbook formula."""
    return all(laplace(l, c, 1 - c * c) == legendre(l, c) for l in range(31) for c in GRID)


@theorem
def the_squared_gradient_is_at_most_l_squared_on_the_grid_for_l_up_to_30():
    """Check 4: (1 - c^2) P_l'(c)^2 <= l^2 at every grid point c = k/20, exactly. Evidence only."""
    return all((1 - c * c) * legendre_prime(l, c) ** 2 <= l * l for l in range(1, 31) for c in GRID)


@main
def show_the_ratio():
    worst = max(
        ((1 - c * c) * legendre_prime(l, c) ** 2 / (l * l), l, c)
        for l in range(1, 31)
        for c in GRID
    )
    print(
        "largest (|T'|/l)^2 on the grid (exact fraction as float, for display):",
        float(worst[0]),
        "at l, c =",
        worst[1:],
    )
