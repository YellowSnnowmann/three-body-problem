"""Exact quadratic coefficient in the mixed cancellation family, note 175.

The Gram block formula and its membership in the kernel of the Newton
annihilator are hand joins to notes 173 and 175. No external sources are used.
"""

from fractions import Fraction as F

from b_critical_energy import _fraction
from b_gram_graph import _powers
from b_tilt_angle import rate_geometry
from b_tilt_shift import turn_coefficient


def _matrix_add(left, right):
    return tuple(
        tuple(left[i][j] + right[i][j] for j in range(len(left[0]))) for i in range(len(left))
    )


def _matrix_scale(matrix, scalar):
    return tuple(tuple(scalar * value for value in row) for row in matrix)


def _matrix_mul(left, right):
    return tuple(
        tuple(
            sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))
        )
        for i in range(len(left))
    )


def _transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def _coefficient(masses, heights):
    """Return the packed epsilon-zero coefficient of r in Q(sqrt(3))."""
    masses = tuple(map(_fraction, masses))
    heights = tuple(map(_fraction, heights))
    if len(masses) != 3 or len(heights) != 2 or any(mass <= 0 for mass in masses):
        raise ValueError("three positive masses and two rational heights are required")
    inner, apply_b, _, rho2 = rate_geometry(masses)
    h, k = heights
    squares = (h**2, k**2, (k - h) ** 2)
    mean = inner(squares, (1, 1, 1))
    centered = tuple(value - mean for value in squares)
    w = tuple(
        6 * (image - value) / (rho2 + 12)
        for value, image in zip(centered, apply_b(centered), strict=True)
    )
    xw = tuple(9 * image / rho2 - value for value, image in zip(w, apply_b(w), strict=True))
    ell = tuple(value - sum(w) / 3 for value in w)
    scalar = inner(ell, (1, 1, 1)) / 4

    e0 = ((F(2), F(1)), (F(1), F(2)))
    e1 = (
        (ell[0], (ell[0] + ell[1] - ell[2]) / 2),
        ((ell[0] + ell[1] - ell[2]) / 2, ell[1]),
    )
    turn = tuple(3 * value for value in turn_coefficient(masses, xw, 1))
    c = (
        (turn[0], (turn[0] + turn[1] - turn[2]) / 2),
        ((turn[0] + turn[1] - turn[2]) / 2, turn[1]),
    )
    skew = ((F(0), F(-3)), (F(3), F(0)))
    e0_inverse = ((F(2, 3), F(-1, 3)), (F(-1, 3), F(2, 3)))
    hh = ((h * h, h * k), (h * k, k * k))

    qq = _matrix_scale(_matrix_add(e1, _matrix_scale(e0, -2 * scalar)), F(1, 2))
    qv_base = _matrix_add(c, _matrix_scale(skew, -scalar / 2))
    qv = _matrix_scale(qv_base, F(1, 6))
    vv = _matrix_scale(
        _matrix_add(
            _matrix_add(
                _matrix_add(
                    _matrix_scale(e1, 3),
                    _matrix_mul(_transpose(skew), _matrix_mul(e0_inverse, c)),
                ),
                _matrix_mul(c, _matrix_mul(e0_inverse, skew)),
            ),
            _matrix_add(_matrix_scale(hh, 3), _matrix_scale(e0, 3 * scalar)),
        ),
        F(1, 6),
    )

    return (
        (qq[0][0], F(0)),
        (qq[0][1], F(0)),
        (F(0), qv[0][0]),
        (F(0), qv[0][1]),
        (qq[1][1], F(0)),
        (F(0), qv[1][0]),
        (F(0), qv[1][1]),
        (vv[0][0], F(0)),
        (vv[0][1], F(0)),
        (vv[1][1], F(0)),
    )


def _pair_add(left, right):
    return left[0] + right[0], left[1] + right[1]


def _pair_mul(left, right):
    return left[0] * right[0] + 3 * left[1] * right[1], left[0] * right[1] + left[1] * right[0]


def _poly_apply(matrix, vector):
    return tuple(
        _pair_sum(_pair_mul(matrix[i][j], vector[j]) for j in range(len(vector)))
        for i in range(len(vector))
    )


def _pair_sum(values):
    result = (F(0), F(0))
    for value in values:
        result = _pair_add(result, value)
    return result


def centered(masses):
    """Return whether the quadratic family coefficient lies in the Newton kernel."""
    masses = tuple(map(_fraction, masses))
    if len(masses) != 3 or any(mass <= 0 for mass in masses):
        raise ValueError("three positive masses are required")
    _, _, _, rho2 = rate_geometry(masses)
    powered = _powers(masses, rho2)
    if powered is None:
        return False
    powers, _ = powered
    for heights in ((1, 0), (0, 1), (1, 1)):
        coefficient = _coefficient(masses, heights)
        images = {degree: _poly_apply(powers[degree], coefficient) for degree in (1, 3, 5)}
        value = tuple(
            _pair_add(
                _pair_add(images[5][i], _pair_scale(images[3][i], 5)),
                _pair_scale(images[1][i], 4),
            )
            for i in range(10)
        )
        if any(real or radical for real, radical in value):
            return False
    return True


def _pair_scale(value, scalar):
    return value[0] * scalar, value[1] * scalar
