"""Finite modular checks for the even Legendre sums in note 127.

These checks use reduced Legendre polynomials and honest polynomial products.
The all-prime identities and their proof remain hand joins to note 127.
"""

from math import comb


def _trim(poly, p):
    poly = [coefficient % p for coefficient in poly]
    while poly and poly[-1] == 0:
        poly.pop()
    return tuple(poly)


def _add(left, right, p):
    size = max(len(left), len(right))
    return _trim(
        [
            (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
            for i in range(size)
        ],
        p,
    )


def _scale(poly, factor, p):
    return _trim([factor * coefficient for coefficient in poly], p)


def _multiply(left, right, p):
    if not left or not right:
        return ()
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return _trim(product, p)


def _derivative(poly, p):
    return _trim([i * poly[i] for i in range(1, len(poly))], p)


def _legendre_polynomials(p, degree):
    """Return reduced Legendre polynomials through the requested degree."""
    values = [(1,), (0, 1)]
    for n in range(1, degree):
        first = _scale((0, *values[n]), 2 * n + 1, p)
        second = _scale(values[n - 1], -n, p)
        numerator = _add(first, second, p)
        values.append(_scale(numerator, pow(n + 1, -1, p), p))
    return values[: degree + 1]


def _t(p, delta):
    """Build t(delta) from the reduced polynomial products in note 127."""
    top = max((degree + delta for degree in range(2, p - 2 - delta, 2)), default=0)
    legendre = _legendre_polynomials(p, top)
    result = ()
    for degree in range(2, p - 2 - delta, 2):
        left, right = legendre[degree], legendre[degree + delta]
        product = _scale(_multiply(left, right, p), -1, p)
        derivatives = _multiply(_derivative(left, p), _derivative(right, p), p)
        weighted = _add(derivatives, (0, 0, *(-coefficient for coefficient in derivatives)), p)
        denominator = (degree + 1) * (degree + delta)
        numerator = _add(product, _scale(weighted, pow(denominator, -1, p), p), p)
        result = _add(result, _scale(numerator, pow(2, -1, p), p), p)
    return result


def _first_identity_rhs(p):
    """Compute 1-(-1)^m/2 times the stated central-binomial polynomial."""
    m = (p - 1) // 2
    coefficients = [0] * (2 * m + 1)
    coefficients[0] = 1
    sign = 1 if m % 2 == 0 else -1
    for j in range(m + 1):
        central = comb(2 * j, j)
        coefficient = -sign * pow(2, -1, p) * (2 * j + 1) * central**2
        coefficient *= pow(pow(16, j, p), -1, p)
        coefficients[2 * j] += coefficient
    return _trim(coefficients, p)


def test_even_legendre_sum_identities_for_small_primes():
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        t0 = _t(p, 0)
        t2 = _t(p, 2)
        assert t0 == _first_identity_rhs(p), (p, "t(0)", t0, _first_identity_rhs(p))
        assert _add(t0, t2, p) == (pow(2, -1, p), 0, 3 * pow(2, -1, p) % p), (
            p,
            "t(0)+t(2)",
            _add(t0, t2, p),
        )
