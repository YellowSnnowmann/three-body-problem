"""Finite exact response jets for the parabolic Kepler flow.

I read notes 126 and 127. Their identification of the response with the
Kepler flow and the prime-denominator conclusions are hand joins. This test
checks only the finite derivatives j=1 through 8 using exact rational jets.
"""

from fractions import Fraction as F

_ZERO = (0, 0, 0, 0, 0)


def _clean(poly):
    return {exponent: value for exponent, value in poly.items() if value}


def _add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponent, value in polynomial.items():
            result[exponent] = result.get(exponent, F(0)) + value
    return _clean(result)


def _scale(poly, scalar):
    return _clean({exponent: scalar * value for exponent, value in poly.items()})


def _multiply(left, right, max_state_degree):
    result = {}
    for left_exp, left_value in left.items():
        for right_exp, right_value in right.items():
            exponent = tuple(a + b for a, b in zip(left_exp, right_exp, strict=True))
            if sum(exponent[:4]) > max_state_degree or exponent[4] > 1:
                continue
            result[exponent] = result.get(exponent, F(0)) + left_value * right_value
    return _clean(result)


def _derivative(poly, variable):
    result = {}
    for exponent, value in poly.items():
        power = exponent[variable]
        if not power:
            continue
        reduced = list(exponent)
        reduced[variable] -= 1
        key = tuple(reduced)
        result[key] = result.get(key, F(0)) + power * value
    return _clean(result)


def _falling(value, order):
    result = F(1)
    for index in range(order):
        result *= value - index
    return result


def _response_jets(max_order, w):
    """Return the delta-linear constants of B0^j(Vx,Vy) at Y=e,V=(w,delta)."""
    x = {(1, 0, 0, 0, 0): F(1)}
    y = {(0, 1, 0, 0, 0): F(1)}
    s = {(0, 0, 1, 0, 0): F(1)}
    t = {(0, 0, 0, 1, 0): F(1)}
    delta = {(0, 0, 0, 0, 1): F(1)}

    radius_perturbation = _add(
        _scale(x, 2),
        _multiply(x, x, max_order),
        _multiply(y, y, max_order),
    )
    inverse_cube = {_ZERO: F(1)}
    term = {_ZERO: F(1)}
    binomial = F(1)
    for degree in range(1, max_order + 1):
        term = _multiply(term, radius_perturbation, max_order)
        binomial *= (F(-3, 2) - degree + 1) / degree
        inverse_cube = _add(inverse_cube, _scale(term, binomial))

    K = w**2 / 2
    force_x = _scale(
        _multiply(_add({_ZERO: F(1)}, x), inverse_cube, max_order),
        -K,
    )
    force_y = _scale(_multiply(y, inverse_cube, max_order), -K)
    rates = (
        _add({_ZERO: w}, s),
        _add(delta, t),
        force_x,
        force_y,
    )

    def apply(operator, max_degree):
        return _add(
            *(
                _multiply(_derivative(operator, variable), rate, max_degree)
                for variable, rate in enumerate(rates)
            )
        )

    initial = (_add({_ZERO: w}, s), _add(delta, t))
    results = []
    for order in range(1, max_order + 1):
        components = []
        for polynomial in initial:
            value = polynomial
            for step in range(1, order + 1):
                value = apply(value, order - step)
            components.append(tuple(value.get((0, 0, 0, 0, power), F(0)) for power in (0, 1)))
        results.append(tuple(components))
    return tuple(results)


def test_exact_finite_jets_match_the_parabolic_radial_and_transverse_response():
    w = F(2)
    jets = _response_jets(8, w)
    for order, (first, second) in enumerate(jets, 1):
        a = w * _falling(F(-1, 3), order) * (3 * w / 2) ** order
        c = _falling(F(-2, 3), order) * (3 * w / 2) ** order
        b = 2 * a / w - c
        assert first == (a, F(0))
        assert second == (F(0), b)


def test_radial_and_inverse_radius_response_matrices_have_nonzero_determinants():
    w = F(2)
    jets = _response_jets(8, w)

    def coefficients(order):
        a = w * _falling(F(-1, 3), order) * (3 * w / 2) ** order
        c = _falling(F(-2, 3), order) * (3 * w / 2) ** order
        return a, c

    a1, c1 = coefficients(1)
    a2, c2 = coefficients(2)
    a3, c3 = coefficients(3)
    a4, c4 = coefficients(4)
    assert a1 * c3 - a3 * c1 != 0
    assert a2 * c4 - a4 * c2 != 0
    assert len(jets) == 8
