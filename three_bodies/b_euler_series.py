"""Truncated exact power series for note 70.

Coefficients are in ascending order. These routines do only finite field or
rational arithmetic; the series identities and their use in the note are
hand joins. No external sources are used.
"""

from fractions import Fraction as F


def _degree(n):
    if type(n) is not int or n < 0:
        raise ValueError("degree must be a nonnegative integer")
    return n


def _at(a, i):
    return a[i] if i < len(a) else F(0)


def add(a, b, n):
    """Add two ascending coefficient sequences through degree n."""
    n = _degree(n)
    return tuple(_at(a, i) + _at(b, i) for i in range(n + 1))


def subtract(a, b, n):
    """Subtract b from a through degree n."""
    n = _degree(n)
    return tuple(_at(a, i) - _at(b, i) for i in range(n + 1))


def scale(a, x, n):
    """Multiply a series by scalar x through degree n."""
    n = _degree(n)
    return tuple(_at(a, i) * x for i in range(n + 1))


def mul(a, b, n):
    """Multiply two series, discarding terms above degree n."""
    n = _degree(n)
    return tuple(sum((_at(a, j) * _at(b, i - j) for j in range(i + 1)), F(0)) for i in range(n + 1))


def power(a, exponent, n):
    """Raise a series to an integer power at least zero, through degree n."""
    n = _degree(n)
    if type(exponent) is not int or exponent < 0:
        raise ValueError("exponent must be a nonnegative integer")
    result = (F(1),) + (F(0),) * n
    base = tuple(_at(a, i) for i in range(n + 1))
    while exponent:
        if exponent & 1:
            result = mul(result, base, n)
        exponent >>= 1
        if exponent:
            base = mul(base, base, n)
    return result


def inv(a, n):
    """Invert a series whose constant coefficient is nonzero."""
    n = _degree(n)
    if not a or a[0] == 0:
        raise ValueError("series must have nonzero constant coefficient")
    out = [F(1) / a[0]]
    for k in range(1, n + 1):
        known = sum((_at(a, j) * out[k - j] for j in range(1, k + 1)), F(0))
        out.append(-(F(1) / a[0]) * known)
    return tuple(out)


def root(a, initial, n):
    """Take a square root with the specified exact, positive constant term."""
    n = _degree(n)
    if not a or initial == 0 or initial * initial != a[0]:
        raise ValueError("initial must be a nonzero square root of the constant")
    if isinstance(initial, (int, F)) and initial < 0:
        raise ValueError("initial must be the positive square root")
    sign = getattr(initial, "sign", None)
    if callable(sign) and sign() <= 0:
        raise ValueError("initial must be the positive square root")
    out = [initial]
    reciprocal = F(1) / (2 * initial)
    for k in range(1, n + 1):
        known = sum((out[j] * out[k - j] for j in range(1, k)), F(0))
        out.append(reciprocal * (_at(a, k) - known))
    return tuple(out)


def compose(a, b, n):
    """Compose a(b(x)) through degree n; b must have zero constant term."""
    n = _degree(n)
    if b and b[0]:
        raise ValueError("inner series must have zero constant coefficient")
    result = (F(0),) * (n + 1)
    for coefficient in reversed(a):
        result = add(mul(result, b, n), (coefficient,), n)
    return result


def revert(a, n):
    """Return the compositional inverse through degree n.

    The input must have zero constant and unit linear coefficient.
    """
    n = _degree(n)
    if _at(a, 0) or _at(a, 1) != 1:
        raise ValueError("series must have zero constant and unit linear terms")
    out = [F(0), F(1)]
    for k in range(2, n + 1):
        out.append(F(0))
        known = compose(a, out, k)[k]
        out[k] = -known
    return tuple(out[: n + 1])
