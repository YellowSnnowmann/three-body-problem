"""Finite algebra shadows for the shared join h6-shared-join-4-h-weierstrass-theorem.

The shared join is the several-variable Weierstrass convergence theorem: if holomorphic
functions on a domain in C^N converge locally uniformly to f, then f is holomorphic and
every derivative D^alpha f_n converges locally uniformly to D^alpha f.  The proof is in
the .md beside this file; it uses the Cauchy integral formula on a polydisc, the expansion
of the Cauchy kernel, and the Cauchy derivative estimate.  It is a hand proof; no new
chemlean rule is added.

This program checks only the finite exact algebra:
  * the finite geometric factorisation (1-q)(1+q+...+q^{n-1}) = 1-q^n, in degrees
    three and four, and the two-variable product of two such factors;
  * the factored Cauchy kernel (zeta-z)(zeta^{n-1}+...+z^{n-1}) = zeta^n-z^n,
    which is the finite core of the kernel expansion;
  * the cleared difference-quotient identity used when differentiating the kernel;
  * exact samples of the derivative estimate
    |D^alpha f| <= alpha! sup|f| prod r_j/delta_j^{alpha_j+1}.

It proves no complex-analysis statement: the limit, the contour integral, holomorphy and
uniform convergence are the hand proof.  No float run is made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *

# ------------------------------------------------ the finite geometric factorisation


@theorem
def the_geometric_series_factorises_in_degree_three():
    """(1 - q)(1 + q + q^2) = 1 - q^3, the finite geometric identity behind the kernel
    expansion 1/(zeta-z) = (1/zeta) sum (z/zeta)^k."""
    q = unknown("q")
    return show((1 - q) * (1 + q + q**2) == 1 - q**3)


@theorem
def the_geometric_series_factorises_in_degree_four():
    """(1 - q)(1 + q + q^2 + q^3) = 1 - q^4."""
    q = unknown("q")
    return show((1 - q) * (1 + q + q**2 + q**3) == 1 - q**4)


@theorem
def the_two_variable_kernel_factorises():
    """The product of two finite geometric factors factors as the product of the two
    differences: (1-x)(1-y)(1+x)(1+y) = (1-x^2)(1-y^2).  This is the degree-two shadow of
    the product series in N=2."""
    x, y = unknown("x"), unknown("y")
    return show((1 - x) * (1 - y) * (1 + x) * (1 + y) == (1 - x**2) * (1 - y**2))


# ------------------------------------------------ the Cauchy kernel


@theorem
def the_cauchy_kernel_factorises_in_degree_three():
    """(zeta - z)(zeta^2 + zeta z + z^2) = zeta^3 - z^3.  This is the finite form of
    the kernel expansion whose coefficients are the Cauchy coefficients."""
    zeta, z = unknown("zeta"), unknown("z")
    return show((zeta - z) * (zeta**2 + zeta * z + z**2) == zeta**3 - z**3)


@theorem
def the_cauchy_kernel_factorises_in_degree_four():
    """(zeta - z)(zeta^3 + zeta^2 z + zeta z^2 + z^3) = zeta^4 - z^4."""
    zeta, z = unknown("zeta"), unknown("z")
    return show((zeta - z) * (zeta**3 + zeta**2 * z + zeta * z**2 + z**3) == zeta**4 - z**4)


# ------------------------------------------------ differentiation under the integral


@theorem
def the_difference_quotient_clears_to_the_numerator():
    """The cleared form of the difference-quotient identity used to differentiate the
    Cauchy kernel:
    (a-b) - (a-b-t) = t, i.e. [1/(a-b-t) - 1/(a-b)]/t = 1/[(a-b-t)(a-b)].
    The displayed polynomial identity is the numerator after multiplying by the two
    denominators; it is the finite algebra of Lemma A.2."""
    a, b, t = unknown("a"), unknown("b"), unknown("t")
    return show((a - b) - (a - b - t) == t)


# ------------------------------------------------ the Cauchy derivative estimate


@theorem
def the_cauchy_derivative_bound_sample():
    """A sample of the derivative estimate (A.6): for alpha=1, eps=1/100, r=2 and
    delta=1/4, the bound is 1! * eps * r / delta^2 = 8/25, which is positive.  The
    sample is exact rational arithmetic, not a float run."""
    eps = Fraction(1, 100)
    r = Fraction(2)
    delta = Fraction(1, 4)
    bound = eps * r / delta**2
    return show(bound == Fraction(8, 25)) and show(bound > 0)


@theorem
def the_cauchy_derivative_bound_is_nonnegative():
    """If eps >= 0, r >= 0 and delta > 0, then eps * r / delta^2 >= 0: the derivative
    estimate can only shrink the boundary error, never reverse its sign."""
    eps, r, delta = unknown("eps"), unknown("r"), unknown("delta")
    with given(eps >= 0, r >= 0, delta > 0):
        return show(eps * r / delta**2 >= 0)
