"""Fixed-point Taylor endpoints for triangle-relative coordinates in note 158.

The force equations and their use as a local approximation to the triangle
problem are hand joins to note 158. The returned error covers fixed-point
rounding in the Taylor polynomial only; it does not include a tail bound. No
outside source is used.
"""

from fractions import Fraction as F

from b_euler_time import _Series


def _fraction(value, name):
    if type(value) not in (int, F):
        raise TypeError(f"{name} entries must be exact rationals")
    return F(value)


def _add(left, right):
    return tuple(a + b for a, b in zip(left, right, strict=True))


def _subtract(left, right):
    return tuple(a - b for a, b in zip(left, right, strict=True))


def _scale(vector, scalar):
    return tuple(value.scale(scalar) for value in vector)


def _force(vector):
    square = vector[0] * vector[0] + vector[1] * vector[1]
    inverse_cube = square.inverse_power(3)
    return tuple(value * inverse_cube for value in vector)


def _rates(state, weights):
    m0, m1, m2 = weights
    x, y, v, w = state[:2], state[2:4], state[4:6], state[6:8]
    difference = _subtract(y, x)
    fx, fy, fdifference = _force(x), _force(y), _force(difference)

    # J(a,b)=(-b,a), so -2J(v1,v2)=(2v2,-2v1).
    jv = (v[1].scale(2), v[0].scale(-2))
    jw = (w[1].scale(2), w[0].scale(-2))
    accel_x = _add(
        _add(x, jv),
        _add(
            _scale(fx, -(m0 + m1)),
            _scale(_subtract(fdifference, fy), m2),
        ),
    )
    accel_y = _add(
        _add(y, jw),
        _add(
            _scale(fy, -(m0 + m2)),
            _scale(_add(_scale(fdifference, -1), _scale(fx, -1)), m1),
        ),
    )
    return (*v, *w, *accel_x, *accel_y)


def endpoint(start, weights, order, bits):
    """Return the time-one Taylor polynomial and fixed-point error bound.

    ``start`` is ``(X1,X2,Y1,Y2,V1,V2,W1,W2)`` with rational entries.
    ``weights`` are the three positive rational masses with sum one. The
    Taylor polynomial has degree ``order`` and coefficients use a fixed-point
    unit of ``2**bits``. The error bounds the maximum coordinate rounding in
    that polynomial and excludes its Taylor tail.
    """
    try:
        values = tuple(start)
    except TypeError as error:
        raise TypeError("start must contain eight exact rational entries") from error
    try:
        masses = tuple(weights)
    except TypeError as error:
        raise TypeError("weights must contain three exact rational entries") from error
    if len(values) != 8:
        raise ValueError("start must contain eight entries")
    if len(masses) != 3:
        raise ValueError("weights must contain three entries")
    values = tuple(_fraction(value, "start") for value in values)
    masses = tuple(_fraction(value, "weight") for value in masses)
    if any(mass <= 0 for mass in masses) or sum(masses) != 1:
        raise ValueError("weights must be positive and sum to one")
    if type(order) is not int or order < 0:
        raise ValueError("order must be a nonnegative integer")
    if type(bits) is not int or bits < 0:
        raise ValueError("bits must be a nonnegative integer")

    unit = 1 << bits
    ops = []
    state = tuple(_Series(ops, unit) for _ in values)
    rates = _rates(state, masses)
    for series, value in zip(state, values, strict=True):
        centre, remainder = divmod(value.numerator * unit, value.denominator)
        series.terms.append((centre, int(bool(remainder))))

    for degree in range(order):
        for terms, rule in ops:
            terms.append(rule(degree))
        coefficients = [series.terms[degree] for series in rates]
        for series, (centre, error) in zip(state, coefficients, strict=True):
            value, remainder = divmod(centre, degree + 1)
            series.terms.append((value, (error + remainder + degree) // (degree + 1)))

    end = tuple(F(sum(value for value, _ in series.terms), unit) for series in state)
    error = F(max(sum(bound for _, bound in series.terms) for series in state), unit)
    return end, error
