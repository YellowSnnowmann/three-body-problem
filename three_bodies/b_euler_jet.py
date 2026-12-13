"""All energy levels near the rotating solution, quadratic test in note 72.

I read the linear modes in notes 65 and 66 and the exits in note 68.
The differential annihilator, orbit estimates, error constant and
connection to the two branch certificates are hand joins. All arithmetic
uses the field of the positive growing rate, including the sign test.
"""

from fractions import Fraction as F
from functools import cache
from math import comb

from b_euler_exit import MODE, _modes
from b_euler_field import ONE, RATE, ZERO
from b_euler_quadratic import force
from b_euler_space import _vertical

_W2 = RATE**2 + 2 - MODE
_SCALE = 2 * RATE * (RATE**2 + _W2)
_SLOPE = -2 * RATE / (RATE**2 + MODE - 1)
_GROWING = (ONE, _SLOPE, RATE, RATE * _SLOPE)
_RADIUS = F(1, 10**90)


def _row(shape):
    x, y, p, q = shape
    return (
        x * RATE**3 + p * RATE**2 + ((3 + MODE) * x + 2 * q) * RATE + (MODE - 1) * (p - 2 * y)
    ) / _SCALE


def _linear(state):
    def horizontal(k, block):
        x, y, p, q = block
        return p, q, (1 + 2 * k) * x + 2 * q, (1 - k) * y - 2 * p

    common, shape, (a, b, z, u) = state
    return horizontal(1, common), horizontal(MODE, shape), (b, -a, u, -MODE * z)


def _add(left, right):
    return tuple(
        tuple(a + b for a, b in zip(x, y, strict=True)) for x, y in zip(left, right, strict=True)
    )


def _forcing(state):
    f, g = force(*state)
    return _row((0, 0, f, g))


def _product(*factors):
    out = [ONE]
    for factor in factors:
        new = [ZERO] * (len(out) + len(factor) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(factor):
                new[i + j] += a * b
        out = new
    return out


@cache
def _weights():
    """Coefficients of (M(lambda)-M(T))/((lambda-T) M(lambda))."""
    decay = (RATE, 1)
    wave = (_W2, 0, 1)
    polynomial = _product(
        decay,
        decay,
        wave,
        wave,
        (RATE**2 + 1, 2 * RATE, 1),
        ((_W2 - 1) ** 2, 0, 2 * (_W2 + 1), 0, 1),
        (2 * RATE, 1),
        (RATE**2 + _W2, 2 * RATE, 1),
        (0, 1),
        (4 * _W2, 0, 1),
        ((MODE - 1) ** 2, 0, 2 * (MODE + 1), 0, 1),
        (4 * MODE, 0, 1),
    )
    quotient = []
    value = polynomial[-1]
    for coeff in reversed(polynomial[:-1]):
        quotient.append(value)
        value = coeff + RATE * value
    return tuple(q / value for q in reversed(quotient))


def _correction(state):
    """Integrate the projected quadratic force on the nongrowing linear path."""
    weights = _weights()
    states = [state]
    for _ in weights[1:]:
        states.append(_linear(states[-1]))
    values = tuple(_forcing(s) for s in states)
    result = ZERO
    for n, weight in enumerate(weights):
        derivative = ZERO
        for i in range(n // 2 + 1):
            j = n - i
            # Polarization combines the two terms with reversed indices.
            term = (
                values[i]
                if i == j
                else (_forcing(_add(states[i], states[j])) - values[i] - values[j])
            )
            derivative += comb(n, i) * term
        result += weight * derivative
    return result


def _jet(common, shape, vertical):
    amplitude = _row(shape)
    projected = tuple(z - amplitude * v for z, v in zip(shape, _GROWING, strict=True))
    return amplitude + _correction((common, projected, vertical))


def classify(rows):
    """Certify stay, escape or hit at floor .001, or return None."""
    dims = {len(z) for _, r, v in rows for z in (r, v)}
    if dims not in ({2}, {3}):
        raise ValueError("common dimension two or three required")
    if any(type(z) not in (F, int) for _, r, v in rows for z in (*r, *v)):
        raise TypeError("exact rationals required")
    common, shape = _modes([(m, r[:2], v[:2]) for m, r, v in rows])
    vertical = _vertical(rows) if dims == {3} else (0, 0, 0, 0)
    size = max(map(abs, (*common, *shape, *vertical)))
    if size > _RADIUS:
        return None
    if not any((*shape, *vertical[2:])):
        return "stay"
    signed = _jet(common, shape, vertical)
    error = 10**80 * size**3
    if (signed - error).sign() > 0:
        return "escape"
    if (signed + error).sign() < 0:
        return "hit"
    return None
