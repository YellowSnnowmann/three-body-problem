"""Exact circle mean checks for the polar torque calculation in note 183.

The circle mean is evaluated by the polynomial moment rule in this file.
Its connection to the geometric torque argument is a hand join. No external
sources were used.
"""

from chemlean import *


def _add(left, right):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + coefficient
    return result


def _scale(polynomial, factor):
    return {monomial: coefficient * factor for monomial, coefficient in polynomial.items()}


def _multiply(left, right):
    result = {}
    for (a, b), first in left.items():
        for (c, d), second in right.items():
            monomial = (a + c, b + d)
            result[monomial] = result.get(monomial, 0) + first * second
    return result


def _circle_derivative(polynomial):
    result = {}
    for (a, b), coefficient in polynomial.items():
        if a:
            monomial = (a - 1, b + 1)
            result[monomial] = result.get(monomial, 0) - a * coefficient
        if b:
            monomial = (a + 1, b - 1)
            result[monomial] = result.get(monomial, 0) + b * coefficient
    return result


def _double_factorial(n):
    result = 1
    for value in range(n, 0, -2):
        result *= value
    return result


def _circle_moment(a, b):
    if a % 2 or b % 2:
        return 0
    return _double_factorial(a - 1) * _double_factorial(b - 1) / _double_factorial(a + b)


def _mean(polynomial):
    return sum(
        coefficient * _circle_moment(*monomial) for monomial, coefficient in polynomial.items()
    )


@theorem
def the_first_polar_torque_term_has_zero_circle_mean():
    """Mean of -W/3 times the circle derivative of 3x^2z^2+15z^2y^2."""
    X, Y, w = [unknown(name) for name in ("X", "Y", "w")]
    z = -w * Y / 8
    x = {(1, 0): 1}
    y = {(0, 1): 1}
    W = _add({(0, 0): 1}, _add(_scale(x, X), _scale(y, Y)))
    expression = _add(_scale(_multiply(x, x), 3 * z**2), _scale(_multiply(y, y), 15 * z**2))
    average = _mean(_scale(_multiply(W, _circle_derivative(expression)), -1 / 3))
    return show(average == 0)


@theorem
def the_second_polar_torque_term_has_the_stated_circle_mean():
    """Mean of -w W^2 times the derivative of (5x^2-1)zy."""
    X, Y, w = [unknown(name) for name in ("X", "Y", "w")]
    z = -w * Y / 8
    x = {(1, 0): 1}
    y = {(0, 1): 1}
    W = _add({(0, 0): 1}, _add(_scale(x, X), _scale(y, Y)))
    five_x_squared_minus_one = _add(_scale(_multiply(x, x), 5), {(0, 0): -1})
    expression = _scale(_multiply(_multiply(five_x_squared_minus_one, y), {(0, 0): z}), 1)
    average = _mean(_scale(_multiply(_multiply(W, W), _circle_derivative(expression)), -w))
    return show(average == w**2 * X * Y / 32)


@theorem
def the_two_cubic_derivatives_have_the_stated_values():
    """Use x'=-y and y'=x for the two derivative identities."""
    x, y = unknown("x"), unknown("y")
    return show(change(-(x**3) / 3, [(x, -y)]) == x**2 * y) and show(
        change(y**3 / 3, [(y, x)]) == x * y**2
    )
