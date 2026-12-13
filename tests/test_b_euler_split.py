"""Exact split-form identities for note 148.

The polynomial splitting and its interpretation are hand joins to note 148;
the zero-phase matrix formula is joined by reading to note 65. No outside
source is used.
"""

from fractions import Fraction as F

D = F(60224, 27675)
J_INVERSE = (
    (0, 0, -1, 0),
    (0, 0, 0, -1),
    (1, 0, 0, -2),
    (0, 1, 2, 0),
)


def _multiply(left, right):
    return tuple(
        tuple(sum(a * b for a, b in zip(row, col, strict=True)) for col in zip(*right, strict=True))
        for row in left
    )


def _split_matrix(C, P):
    m = 3 * D + 1
    b = (1 + C) * (m + C)
    c = 3 * D * m / 4 + D * C - (C**2 - P**2) / 2
    a = ((2 - D) * m + (3 * m + 1 - D) * C + 2 * (C**2 + P**2)) / 2

    b_C, b_P = m + 1 + 2 * C, F(0)
    c_C, c_P = D - C, P
    p = b + c
    s = b - c
    p_C, p_P = b_C + c_C, b_P + c_P
    s_C, s_P = b_C - c_C, b_P - c_P
    p_prime = -P * p_C + C * p_P
    s_prime = -P * s_C + C * s_P
    q, r = p_prime / 2, -s_prime / 2
    K = (
        (0, -a, p, q),
        (a, 0, r, s),
        (-p, -r, 0, -b),
        (-q, -s, b, 0),
    )
    return a, b, p, q, r, s, K


def test_split_skew_form_squares_to_the_scalar_identity():
    for C, P in (
        (F(1, 100), F(1, 200)),
        (F(-1, 150), F(1, 250)),
        (F(1, 300), F(-1, 400)),
    ):
        a, b, p, q, r, s, K = _split_matrix(C, P)
        matrix = _multiply(J_INVERSE, K)
        square = _multiply(matrix, matrix)
        scalar = a * b - p * s + q * r
        assert square == tuple(
            tuple(scalar if i == j else F(0) for j in range(4)) for i in range(4)
        )


def test_zero_phase_matrix_matches_the_note_65_shape_flow_formula():
    _, _, _, q, r, _, K = _split_matrix(F(0), F(0))
    matrix = _multiply(J_INVERSE, K)
    flow = (
        (0, 0, 1, 0),
        (0, 0, 0, 1),
        (1 + 2 * D, 0, 0, 2),
        (0, 1 - D, -2, 0),
    )
    flow_square = _multiply(flow, flow)
    expected = tuple(
        tuple((3 * D + 1) / 2 * (flow_square[i][j] - (D - 2) / 2 * int(i == j)) for j in range(4))
        for i in range(4)
    )

    assert (q, r) == (0, 0)
    assert matrix == expected
