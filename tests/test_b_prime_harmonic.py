"""Independent exact checks for prime-order multipole coefficients."""

import sys
from fractions import Fraction as F
from math import comb
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_prime_harmonic as harmonic


def _legendre_laurent(degree):
    """Compute P_degree((z+z^-1)/2) by the Legendre recurrence."""
    previous = {0: F(1)}
    if degree == 0:
        return previous
    current = {-1: F(1, 2), 1: F(1, 2)}
    for order in range(1, degree):
        following = {}
        for exponent, coefficient in current.items():
            for shift in (-1, 1):
                key = exponent + shift
                following[key] = (
                    following.get(key, F(0)) + F(2 * order + 1, 2 * order + 2) * coefficient
                )
        for exponent, coefficient in previous.items():
            following[exponent] = following.get(exponent, F(0)) - F(order, order + 1) * coefficient
        previous, current = current, following
    return current


def _cosine_coefficient(degree, frequency):
    return 2 * _legendre_laurent(degree).get(frequency, F(0))


def _oblique_cosine_derivative(degree, frequency, b):
    """Differentiate the Laurent recurrence for P_degree(b cos(theta))."""
    previous = {0: F(1)}
    previous_derivative = {0: F(0)}
    if degree == 0:
        return F(0)
    current = {-1: b / 2, 1: b / 2}
    current_derivative = {-1: F(1, 2), 1: F(1, 2)}
    for order in range(1, degree):
        following = {}
        following_derivative = {}
        factor = F(2 * order + 1, 2 * order + 2)
        for exponent, coefficient in current.items():
            derivative = current_derivative[exponent]
            for shift in (-1, 1):
                key = exponent + shift
                following[key] = following.get(key, F(0)) + factor * b * coefficient
                following_derivative[key] = following_derivative.get(key, F(0)) + factor * (
                    coefficient + b * derivative
                )
        for exponent, coefficient in previous.items():
            factor_previous = F(-order, order + 1)
            following[exponent] = following.get(exponent, F(0)) + factor_previous * coefficient
            following_derivative[exponent] = (
                following_derivative.get(exponent, F(0))
                + factor_previous * previous_derivative[exponent]
            )
        previous, current = current, following
        previous_derivative, current_derivative = current_derivative, following_derivative
    return 2 * current_derivative.get(frequency, F(0))


@pytest.mark.parametrize("p", [7, 11, 13, 17, 19])
@pytest.mark.parametrize("alpha", [F(2, 5), F(1, 4)])
def test_exact_coefficients_match_legendre_recurrence(p, alpha):
    gamma = 1 - alpha
    nu = alpha * gamma
    top = _cosine_coefficient(p, p)
    near_top = _cosine_coefficient(p + 2, p)
    assert top == F(2 * comb(2 * p, p), 4**p)
    assert near_top == F(comb(2 * p + 2, p + 1), 4 ** (p + 1))
    assert harmonic.degree_p_coefficient(p, alpha) == top * nu * (
        alpha ** (p - 1) - gamma ** (p - 1)
    )
    assert harmonic.degree_p_plus_two_coefficient(p, alpha) == near_top * nu * (
        alpha ** (p + 1) - gamma ** (p + 1)
    )


@pytest.mark.parametrize("p", [7, 11, 13, 17, 19])
@pytest.mark.parametrize("alpha", [F(2, 5), F(1, 4)])
def test_modular_congruence_and_vanishing(p, alpha):
    gamma = 1 - alpha
    nu = alpha * gamma
    assert harmonic.modulo_p(
        harmonic.degree_p_plus_two_coefficient(p, alpha), p
    ) == harmonic.modulo_p(nu * (alpha**2 - gamma**2) / 4, p)
    assert harmonic.modulo_p(harmonic.degree_p_coefficient(p, alpha), p) == 0


def test_modular_preconditions():
    with pytest.raises(ValueError):
        harmonic.degree_p_coefficient(9, F(1, 3))
    with pytest.raises(ValueError):
        harmonic.modulo_p(F(1, 7), 7)
    with pytest.raises(ValueError):
        harmonic.degree_p_plus_two_coefficient(7, F(1))
    with pytest.raises(TypeError):
        harmonic.degree_p_coefficient(7, 0.5)


@pytest.mark.parametrize("p", [7, 11, 13, 17, 19])
def test_oblique_angular_derivative(p):
    b = F(3, 5)
    derivative = _oblique_cosine_derivative(p + 2, p, b)
    assert harmonic.modulo_p(derivative, p) == harmonic.modulo_p(3 * b ** (p + 1) / 2, p)

    lower_highest = _cosine_coefficient(p - 1, p - 1)
    assert harmonic.modulo_p(lower_highest, p) == 0
