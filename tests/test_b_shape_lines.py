"""Exact shape restriction of B0; the identification is joined to note 80."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_shape_lines import _nested_sign, _shape_matrix


def _q_add(x, y):
    return x[0] + y[0], x[1] + y[1]


def _q_neg(x):
    return -x[0], -x[1]


def _q_sub(x, y):
    return _q_add(x, _q_neg(y))


def _q_mul(x, y):
    return x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def _q_scale(x, value):
    return value * x[0], value * x[1]


def _complex_add(x, y):
    return _q_add(x[0], y[0]), _q_add(x[1], y[1])


def _complex_neg(x):
    return _q_neg(x[0]), _q_neg(x[1])


def _complex_sub(x, y):
    return _complex_add(x, _complex_neg(y))


def _complex_mul(x, y):
    real = _q_sub(_q_mul(x[0], y[0]), _q_mul(x[1], y[1]))
    imag = _q_add(_q_mul(x[0], y[1]), _q_mul(x[1], y[0]))
    return real, imag


def _xi(orientation):
    zero, one = (F(0), F(0)), (F(1), F(0))
    half = (F(1, 2), F(0))
    return ((zero, zero), (one, zero), (half, (F(0), F(orientation, 2))))


def _linear_shape(configuration, orientation):
    zeta = ((F(1, 2), F(0)), (F(0), F(orientation, 2)))
    first = _complex_sub(configuration[1], configuration[0])
    second = _complex_sub(configuration[2], configuration[0])
    return _complex_sub(second, _complex_mul(zeta, first))


def _b0(configuration, masses, orientation):
    xi = _xi(orientation)
    total = sum(masses)
    result = []
    for i in range(3):
        value = ((F(0), F(0)), (F(0), F(0)))
        for j in range(3):
            if i == j:
                continue
            dxi = _complex_sub(xi[i], xi[j])
            dx = _complex_sub(configuration[i], configuration[j])
            dot = _q_add(_q_mul(dxi[0], dx[0]), _q_mul(dxi[1], dx[1]))
            scalar = _q_scale(dot, F(masses[j], total))
            value = _complex_add(
                value,
                tuple(_q_mul(component, scalar) for component in dxi),
            )
        result.append(value)
    return tuple(result)


def _basis(index):
    zero, one = (F(0), F(0)), (F(1), F(0))
    body, axis = divmod(index, 2)
    configuration = [(zero, zero) for _ in range(3)]
    configuration[body] = (one, zero) if axis == 0 else (zero, one)
    return tuple(configuration)


def _matrix_entry(entry):
    return F(entry[0]), F(entry[1])


def _matrix_action(matrix, vector):
    return tuple(
        _q_add(_q_mul(_matrix_entry(row[0]), vector[0]), _q_mul(_matrix_entry(row[1]), vector[1]))
        for row in matrix
    )


def test_shape_matrix_symmetry_trace_determinant_and_independent_action():
    for masses in ((1, 2, 3), (1, 1, 1), (2, 3, 5)):
        total = sum(masses)
        pair_sum = sum(masses[i] * masses[j] for i, j in ((0, 1), (0, 2), (1, 2)))
        for orientation in (-1, 1):
            matrix = _shape_matrix(masses, orientation)
            assert matrix[0][1] == matrix[1][0]
            assert _q_add(_matrix_entry(matrix[0][0]), _matrix_entry(matrix[1][1])) == (
                F(1),
                F(0),
            )
            determinant = _q_sub(
                _q_mul(_matrix_entry(matrix[0][0]), _matrix_entry(matrix[1][1])),
                _q_mul(_matrix_entry(matrix[0][1]), _matrix_entry(matrix[1][0])),
            )
            assert determinant == (F(3 * pair_sum, 4 * total**2), F(0))

            for configuration in (_basis(index) for index in range(6)):
                source = _linear_shape(configuration, orientation)
                transformed = _linear_shape(_b0(configuration, masses, orientation), orientation)
                assert _matrix_action(matrix, source) == transformed


def test_nested_radical_sign_zero_equal_and_opposite_sign_cases():
    half = ((F(1, 2), F(9, 4)), (F(-1, 4), F(1)))
    irrational = ((F(1, 2), F(33, 16)), (F(-1, 4), F(1)))

    assert _nested_sign(((F(2), F(1)),), (), half) == 1
    assert _nested_sign((), (), irrational) == 0
    assert _nested_sign(((F(1), F(1)),), ((F(2), F(1)),), half) == 1
    assert _nested_sign(((F(-1), F(1)),), ((F(-2), F(1)),), irrational) == -1

    # For alpha^2=1/2, 1 - sqrt(2)*sqrt(alpha^2) is exactly zero.
    assert _nested_sign(((F(1), F(1)),), ((F(-1), F(2)),), half) == 0

    # With irrational alpha^2, the same opposite signs lie on either side.
    assert _nested_sign(((F(1), F(1)),), ((F(-1), F(2)),), irrational) == 1
    assert _nested_sign(((F(1, 2), F(1)),), ((F(-1), F(2)),), irrational) == -1
