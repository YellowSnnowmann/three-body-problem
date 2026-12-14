"""Micro-obligation g0891 for child h23-outer-eccentricity-drift (consumer H23-E07).

Canonical micro-obligation g0891.  Exact hypotheses: on the circle, q = x, r = y, rho = 1,
y^2 = 1 - x^2, and Phi = (2 q^2 - r^2) rho^-5.  Exact conclusion: -d/dq Phi on the circle is
x (15 x^2 - 9).

The coordinates q and r are written as x and y, so "q = x, r = y" is the naming.  rho is the
radius, and the derivative is the partial q derivative with r held fixed: the monomial rule of
the step differentiates rho as the radius, d rho/dq = q/rho = x/rho.  That rate is supplied to
`change`; with rho = 1 it is the rate the step's rule states.

What this program checks, exactly, under the stated circle assumptions:
  * `the_radius_rate_is_consistent_with_the_circle_relation`: the rate d rho/dq = x/rho keeps
    rho^2 moving like x^2 + y^2, so it is the radius's rate and not zero.
  * `the_derivative_before_reduction`: -d/dq Phi = -4x + 10 x^3 - 5 x y^2, the monomial
    differentiation on the unit circle.
  * `the_circle_reduction`: -4x + 10 x^3 - 5 x y^2 = x (15 x^2 - 9) after y^2 = 1 - x^2.
  * `g0891`: -d/dq Phi on the circle = x (15 x^2 - 9).

Joins made by reading: none beyond the statement of the micro-obligation.  No `sorry`, no cited
source, no A06 definite integral, no A15 trigonometry, no wave-integral composition, no float.
"""

from chemlean import *


@theorem
def the_radius_rate_is_consistent_with_the_circle_relation():
    """Under the circle assumptions: the rate d rho/dq = x / rho is the radius's rate.

    q = x varies at rate 1 and r = y is held fixed.  Differentiating rho^2 at this rate gives
    2 rho (x / rho) = 2 x, which is how x^2 + y^2 changes; so the rate is consistent with
    rho^2 = x^2 + y^2.  This is the rate the monomial rule of the step uses.
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        return show(change(rho * rho, [(x, 1), (rho, x / rho)]) == change(x * x + y * y, [(x, 1)]))


@theorem
def the_derivative_before_reduction():
    """Under the circle assumptions: -d/dq Phi = -4x + 10 x^3 - 5 x y^2.

    Phi = (2 x^2 - y^2) rho^-5.  Differentiating the monomials with d rho/dq = x / rho and
    rho = 1 gives 4x - 10 x^3 + 5 x y^2 for d/dq Phi, so its negative is the ledger polynomial.
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        Phi = (2 * x * x - y * y) / rho**5
        return show(-change(Phi, [(x, 1), (rho, x / rho)]) == -4 * x + 10 * x**3 - 5 * x * y * y)


@theorem
def the_circle_reduction():
    """Under the circle assumptions: -4x + 10 x^3 - 5 x y^2 = x (15 x^2 - 9).

    Reducing y^2 = 1 - x^2 gives -4x + 10 x^3 - 5x + 5 x^3 = 15 x^3 - 9 x = x (15 x^2 - 9).
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        return show(-4 * x + 10 * x**3 - 5 * x * y * y == x * (15 * x * x - 9))


@theorem
def g0891():
    """Under the circle assumptions: -d/dq Phi on the circle = x (15 x^2 - 9).

    Differentiate the monomials of Phi = (2 q^2 - r^2) rho^-5 by
    d(q^a r^b rho^-n) = a q^(a-1) r^b rho^-n - n q^(a+1) r^b rho^(-n-2), then reduce
    y^2 = 1 - x^2.  This is the exact conclusion of g0891, serving row H23-E07.
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        Phi = (2 * x * x - y * y) / rho**5
        return show(-change(Phi, [(x, 1), (rho, x / rho)]) == x * (15 * x * x - 9))
