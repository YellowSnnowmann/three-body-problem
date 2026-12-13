"""Quadratic Taylor field for the relative Newton Gram system, note 173.

Newton's relative-vector equations and the packed Gram derivative are hand
joins to note 173. No external sources are used.
"""

from fractions import Fraction as F

PAIRS = ((0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3))


def base(root3):
    """Return the packed Gram matrix of the positive equilateral rotation."""
    half_root3 = root3 * F(1, 2)
    return (1, F(1, 2), 0, -half_root3, 1, half_root3, 0, 1, F(1, 2), 1)


def _unpack(values):
    matrix = [[0] * 4 for _ in range(4)]
    for value, (i, j) in zip(values, PAIRS, strict=True):
        matrix[i][j] = value
        matrix[j][i] = value
    return matrix


def _pack(matrix):
    return tuple(matrix[i][j] for i, j in PAIRS)


def _transpose(matrix):
    return [list(row) for row in zip(*matrix, strict=True)]


def _matmul(left, right):
    return [
        [sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))]
        for i in range(len(left))
    ]


def _add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def _zero_matrix():
    return [[0 for _ in range(4)] for _ in range(4)]


def _linear_matrix(masses, coefficients, *, kinematic=True):
    m0, m1, m2 = masses
    total = sum(masses)
    f01, f02, f12 = coefficients
    result = _zero_matrix()
    if kinematic:
        result[0][2] = 1
        result[1][3] = 1
    result[2][0] = -((m0 + m1) / total * f01 + m2 / total * f12)
    result[2][1] = m2 / total * (f12 - f02)
    result[3][0] = m1 / total * (f12 - f01)
    result[3][1] = -((m0 + m2) / total * f02 + m1 / total * f12)
    return result


def _gap_terms(x):
    return x[0], x[4], x[0] + x[4] - 2 * x[1]


def field(masses, root3, x):
    """Return linear and homogeneous quadratic derivatives for Gram perturbation ``x``."""
    if len(masses) != 3 or len(x) != 10:
        raise ValueError("three masses and ten packed Gram perturbations are required")
    masses = tuple(F(mass) for mass in masses)
    if any(mass <= 0 for mass in masses):
        raise ValueError("masses must be positive")
    gram0 = _unpack(base(root3))
    delta = _unpack(x)
    e01, e02, e12 = _gap_terms(x)
    gaps = (e01, e02, e12)
    inv1 = tuple(-F(3, 2) * e for e in gaps)
    inv2 = tuple(F(15, 8) * e * e for e in gaps)
    l0 = _linear_matrix(masses, (1, 1, 1))
    l1 = _linear_matrix(masses, inv1, kinematic=False)
    l2 = _linear_matrix(masses, inv2, kinematic=False)

    linear_matrix = _add(_matmul(l0, delta), _matmul(delta, _transpose(l0)))
    linear_matrix = _add(linear_matrix, _matmul(l1, gram0))
    linear_matrix = _add(linear_matrix, _matmul(gram0, _transpose(l1)))
    quadratic_matrix = _add(_matmul(l1, delta), _matmul(delta, _transpose(l1)))
    quadratic_matrix = _add(quadratic_matrix, _matmul(l2, gram0))
    quadratic_matrix = _add(quadratic_matrix, _matmul(gram0, _transpose(l2)))
    return _pack(linear_matrix), _pack(quadratic_matrix)


def matrix(masses, root3):
    """Return the 10 by 10 matrix of the linear Gram field."""
    columns = []
    for column in range(10):
        unit = tuple(int(index == column) for index in range(10))
        linear, _ = field(masses, root3, unit)
        columns.append(linear)
    return tuple(tuple(columns[column][row] for column in range(10)) for row in range(10))
