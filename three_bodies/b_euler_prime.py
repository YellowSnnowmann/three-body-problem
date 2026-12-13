"""Finite-field root tests for the Euler characteristic quartic in note 150.

The interpretation of these modular roots in the note 150 obstruction is
joined by hand. A modular root test says nothing by itself about an orbit's
fate. Primality of each input to ``has_root`` is a caller precondition. No
external packages or sources are used.
"""

from collections.abc import Iterable

_D_NUMERATOR = 60224
_D_DENOMINATOR = 27675


def _trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def _poly_remainder(dividend, divisor, prime):
    remainder = _trim(list(dividend))
    divisor = _trim(list(divisor))
    inverse_lead = pow(divisor[-1], -1, prime)
    while len(remainder) >= len(divisor) and remainder != [0]:
        shift = len(remainder) - len(divisor)
        factor = remainder[-1] * inverse_lead % prime
        for index, coefficient in enumerate(divisor):
            remainder[index + shift] = (remainder[index + shift] - factor * coefficient) % prime
        _trim(remainder)
    return remainder


def _multiply_mod(left, right, modulus, prime):
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] = (product[i + j] + a * b) % prime
    return _poly_remainder(product, modulus, prime)


def _power_mod(base, exponent, modulus, prime):
    result = [1]
    while exponent:
        if exponent & 1:
            result = _multiply_mod(result, base, modulus, prime)
        base = _multiply_mod(base, base, modulus, prime)
        exponent >>= 1
    return result


def _gcd_degree(left, right, prime):
    while right != [0]:
        left, right = right, _poly_remainder(left, right, prime)
    return len(left) - 1


def has_root(prime):
    """Whether the note 150 quartic has a root modulo prime ``prime``.

    ``prime`` must be prime. This precondition is not tested. Non-integers,
    values below two, and primes dividing the coefficient denominator are
    rejected.
    """
    if type(prime) is not int:
        raise TypeError("prime must be an integer")
    if prime < 2:
        raise ValueError("prime must be at least two")
    if _D_DENOMINATOR % prime == 0:
        raise ValueError("prime divides the rational coefficient denominator")

    denominator_inverse = pow(_D_DENOMINATOR, -1, prime)
    D = _D_NUMERATOR * denominator_inverse % prime
    quadratic = (2 - D) % prime
    constant = ((1 + 2 * D) * (1 - D)) % prime
    quartic = [constant, 0, quadratic, 0, 1]

    # gcd(X^p-X, quartic) has positive degree exactly when the quartic has
    # an F_p root. All polynomials use ascending coefficients.
    frobenius = _power_mod([0, 1], prime, quartic, prime)
    if len(frobenius) < 2:
        frobenius.extend([0] * (2 - len(frobenius)))
    frobenius[1] = (frobenius[1] - 1) % prime
    _trim(frobenius)
    return _gcd_degree(quartic, frobenius, prime) > 0


def supported_part(n, primes: Iterable[int]):
    """Return the full listed prime powers in ``n`` whose primes have roots.

    ``n`` must be a positive integer. The candidate entries in ``primes``
    must be primes (caller precondition); duplicates are ignored. Candidate
    primes dividing the quartic coefficient denominator are skipped.
    """
    if type(n) is not int:
        raise TypeError("n must be an integer")
    if n <= 0:
        raise ValueError("n must be positive")
    try:
        candidates = iter(primes)
    except TypeError as error:
        raise TypeError("primes must be iterable") from error

    result = 1
    seen = set()
    for prime in candidates:
        if type(prime) is not int:
            raise TypeError("prime entries must be integers")
        if prime < 2:
            raise ValueError("prime entries must be at least two")
        if prime in seen:
            continue
        seen.add(prime)
        if _D_DENOMINATOR % prime == 0 or n % prime:
            continue
        if has_root(prime):
            power = 1
            while n % (power * prime) == 0:
                power *= prime
            result *= power
    return result
