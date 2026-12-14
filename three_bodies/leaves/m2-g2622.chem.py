"""Micro-obligation g2622 for child h23-outer-eccentricity-drift (consumer H23-E08).

Canonical micro-obligation g2622.  Exact hypotheses: on the circle, q = x, r = y, rho = 1,
y^2 = 1 - x^2, and Phi = (2 q^2 - r^2) rho^-5.  Exact conclusion: -d/dr Phi on the circle is
y (15 x^2 - 3).

The coordinates q and r are written as x and y, so "q = x, r = y" is the naming, and rho is the
radius with rho^2 = x^2 + y^2 and rho = 1 on the circle.  The derivative is the partial r
derivative with q held fixed; its rate is the one the radius relation forces, d rho/dr = y/rho.

What this program checks, exactly, under the stated circle assumptions:
  * `the_radius_rate_is_consistent_with_the_circle_relation`: the rate d rho/dr = y/rho keeps
    rho^2 = x^2 + y^2 consistent while q is held fixed.
  * `the_derivative_before_reduction`: -d/dr Phi = 10 x^2 y + 2 y - 5 y^3, the monomial
    differentiation on the unit circle.
  * `the_circle_reduction`: 10 x^2 y + 2 y - 5 y^3 = y (15 x^2 - 3) after y^2 = 1 - x^2.
  * `g2622`: -d/dr Phi on the circle = y (15 x^2 - 3).

Joins made by reading: none beyond the statement of the micro-obligation.  No `sorry`, no cited
source, no A06 definite integral, no A15 trigonometry, no wave-integral composition, no float.
"""

from chemlean import *


@theorem
def the_radius_rate_is_consistent_with_the_circle_relation():
    """Under the circle assumptions: the rate d rho/dr = y / rho is the radius's rate.

    r = y varies at rate 1 and q = x is held fixed.  Differentiating rho^2 at this rate gives
    2 rho (y / rho) = 2 y, which is how x^2 + y^2 changes; so the rate is consistent with
    rho^2 = x^2 + y^2.  This is the rate the monomial rule of the step uses.
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        return show(change(rho * rho, [(y, 1), (rho, y / rho)]) == change(x * x + y * y, [(y, 1)]))


@theorem
def the_derivative_before_reduction():
    """Under the circle assumptions: -d/dr Phi = 10 x^2 y + 2 y - 5 y^3.

    Phi = (2 x^2 - y^2) rho^-5.  Differentiating the monomials with d rho/dr = y / rho and
    rho = 1 gives -2 y - 10 x^2 y + 5 y^3 for d/dr Phi, so its negative is the ledger polynomial.
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        Phi = (2 * x * x - y * y) / rho**5
        return show(-change(Phi, [(y, 1), (rho, y / rho)]) == 10 * x * x * y + 2 * y - 5 * y**3)


@theorem
def the_circle_reduction():
    """Under the circle assumptions: 10 x^2 y + 2 y - 5 y^3 = y (15 x^2 - 3).

    Reducing y^3 = y (1 - x^2) gives 10 x^2 y + 2 y - 5 y + 5 x^2 y = 15 x^2 y - 3 y.
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        return show(10 * x * x * y + 2 * y - 5 * y**3 == y * (15 * x * x - 3))


@theorem
def g2622():
    """Under the circle assumptions: -d/dr Phi on the circle = y (15 x^2 - 3).

    Differentiate the monomials of Phi = (2 q^2 - r^2) rho^-5 by
    d(q^a r^b rho^-n) = b q^a r^(b-1) rho^-n - n q^a r^(b+1) rho^(-n-2), then reduce
    y^3 = y (1 - x^2).  This is the exact conclusion of g2622, serving row H23-E08.
    """
    x, y, rho = (unknown(name) for name in ("x", "y", "rho"))
    with given(rho == 1, y * y == 1 - x * x):
        Phi = (2 * x * x - y * y) / rho**5
        return show(-change(Phi, [(y, 1), (rho, y / rho)]) == y * (15 * x * x - 3))
