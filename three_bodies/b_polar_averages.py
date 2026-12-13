"""Exact circle averages for the polar expansion in note 183.

The extraction of circle means and their connection to the polar expansion
are hand joins to note 183. The calculations are exact polynomial algebra;
no external sources or dependencies are used.
"""

from fractions import Fraction as F
from math import comb

# Monomials use exponent order (X, Y, x, y); X and Y are parameters.
ZERO = {}
ONE = {(0, 0, 0, 0): F(1)}
X = {(1, 0, 0, 0): F(1)}
Y = {(0, 1, 0, 0): F(1)}
x = {(0, 0, 1, 0): F(1)}
y = {(0, 0, 0, 1): F(1)}


def add(left, right):
    """Add two sparse multivariate polynomials."""
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, F(0)) + coefficient
        if not result[monomial]:
            del result[monomial]
    return result


def scale(poly, scalar):
    """Multiply a sparse polynomial by an exact scalar."""
    scalar = F(scalar)
    return {
        monomial: scalar * coefficient
        for monomial, coefficient in poly.items()
        if scalar * coefficient
    }


def multiply(left, right):
    """Multiply two sparse multivariate polynomials."""
    result = {}
    for a, left_coefficient in left.items():
        for b, right_coefficient in right.items():
            monomial = tuple(i + j for i, j in zip(a, b, strict=True))
            result[monomial] = result.get(monomial, F(0)) + left_coefficient * right_coefficient
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def power(poly, exponent):
    """Raise a sparse polynomial to a nonnegative integer power."""
    if type(exponent) is not int or exponent < 0:
        raise ValueError("nonnegative integer powers required")
    result = ONE
    for _ in range(exponent):
        result = multiply(result, poly)
    return result


def derivative(poly, variable):
    """Differentiate by variable index 0=X, 1=Y, 2=x, or 3=y."""
    if type(variable) is not int or variable not in range(4):
        raise ValueError("variable index must be 0, 1, 2, or 3")
    result = {}
    for monomial, coefficient in poly.items():
        degree = monomial[variable]
        if degree:
            reduced = list(monomial)
            reduced[variable] -= 1
            result[tuple(reduced)] = coefficient * degree
    return result


def circle_average(poly):
    """Return the exact average over x=cos(theta), y=sin(theta)."""
    result = {}
    for (degree_x, degree_y, degree_cos, degree_sin), coefficient in poly.items():
        if degree_cos % 2 or degree_sin % 2:
            continue
        a, b = degree_cos // 2, degree_sin // 2
        moment = F(comb(2 * a, a) * comb(2 * b, b), 4 ** (a + b) * comb(a + b, a))
        monomial = (degree_x, degree_y, 0, 0)
        result[monomial] = result.get(monomial, F(0)) + coefficient * moment
    return {monomial: value for monomial, value in result.items() if value}


def polynomials():
    """Return ``(F, G, mean_F, mean_G, mean_residual, mean_P4_term)``."""
    W = add(ONE, add(multiply(X, x), multiply(Y, y)))
    orbit_term = scale(multiply(W, power(x, 2)), F(-3, 4))
    T1 = multiply(add(scale(power(x, 2), 15), scale(ONE, -9)), x)
    T2 = multiply(add(scale(power(x, 2), 15), scale(ONE, -3)), y)
    F_poly = add(
        scale(
            add(
                multiply(power(W, 2), T2),
                scale(multiply(multiply(W, multiply(x, y)), add(X, x)), 6),
            ),
            F(1, 4),
        ),
        multiply(orbit_term, Y),
    )
    G_poly = add(
        scale(
            add(
                scale(multiply(power(W, 2), T1), -1),
                scale(multiply(multiply(W, multiply(x, y)), add(Y, y)), 6),
            ),
            F(1, 4),
        ),
        scale(multiply(orbit_term, X), -1),
    )
    residual = scale(
        add(
            add(
                multiply(multiply(x, y), multiply(W, orbit_term)),
                scale(multiply(power(x, 3), F_poly), F(1, 3)),
            ),
            scale(multiply(power(y, 3), G_poly), F(-1, 3)),
        ),
        -2,
    )
    p4 = scale(add(add(scale(power(x, 4), 35), scale(power(x, 2), -30)), scale(ONE, 3)), F(1, 8))
    p4_theta_derivative = scale(multiply(y, derivative(p4, 2)), F(-1))
    p4_term = scale(multiply(power(W, 3), p4_theta_derivative), F(-1, 2))
    return (
        F_poly,
        G_poly,
        circle_average(F_poly),
        circle_average(G_poly),
        circle_average(residual),
        circle_average(p4_term),
    )
