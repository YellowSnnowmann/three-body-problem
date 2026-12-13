"""Exact matrix checks for the triangle split identities in note 156.

The connection to the triangle shape flow is a hand join in note 156. These
checks use rational samples and independent matrix arithmetic. No outside
source is used.
"""

import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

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


def _transpose(matrix):
    return tuple(zip(*matrix, strict=True))


def _add(left, right):
    return tuple(
        tuple(a + b for a, b in zip(row_a, row_b, strict=True))
        for row_a, row_b in zip(left, right, strict=True)
    )


def _triangle_matrices(C, P, d):
    h, k = (3 + d) / 2, (3 - d) / 2
    b = 4 * d * (1 + C)
    c = d**2 - 3 * (C**2 - P**2)
    a = 2 * d * (1 + 3 * C)
    b_prime, c_prime, a_prime = -4 * d * P, 12 * C * P, -6 * d * P
    p, s = b + c, b - c
    p_prime, s_prime = b_prime + c_prime, b_prime - c_prime
    q, r = p_prime / 2, -s_prime / 2
    q_prime = 6 * C**2 - 2 * d * C - 6 * P**2
    r_prime = 2 * d * C + 6 * C**2 - 6 * P**2

    B = ((F(0), F(-1)), (F(1), F(0)))
    zero = ((F(0), F(0)), (F(0), F(0)))
    identity = ((F(1), F(0)), (F(0), F(1)))
    lower_left = ((h / (1 + C), F(0)), (F(0), k / (1 + C)))
    lower_right = ((F(0), F(2)), (F(-2), F(0)))
    A = tuple(
        tuple(zero[i][j] for j in range(2)) + tuple(identity[i][j] for j in range(2))
        for i in range(2)
    ) + tuple(
        tuple(lower_left[i][j] for j in range(2)) + tuple(lower_right[i][j] for j in range(2))
        for i in range(2)
    )

    L = ((p, q), (r, s))
    L_prime = ((p_prime, q_prime), (r_prime, s_prime))
    aB = tuple(tuple(a * entry for entry in row) for row in B)
    bB = tuple(tuple(b * entry for entry in row) for row in B)
    aB_prime = tuple(tuple(a_prime * entry for entry in row) for row in B)
    bB_prime = tuple(tuple(b_prime * entry for entry in row) for row in B)
    K = tuple(tuple(aB[i]) + tuple(L[i]) for i in range(2)) + tuple(
        tuple(-L[i][j] for i in range(2)) + tuple(bB[j]) for j in range(2)
    )
    K_prime = tuple(tuple(aB_prime[i]) + tuple(L_prime[i]) for i in range(2)) + tuple(
        tuple(-L_prime[i][j] for i in range(2)) + tuple(bB_prime[j]) for j in range(2)
    )
    return a, b, p, q, r, s, A, K, K_prime


def _zero_matrix(size):
    return tuple(tuple(F(0) for _ in range(size)) for _ in range(size))


def test_triangle_split_certificate_evidence():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--evidence",
            "b_triangle_split.chem.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "4 theorems" in result.stdout


def test_skew_form_is_transported_and_squares_to_scalar():
    for C, P, d in (
        (F(1, 8), F(1, 7), F(2, 3)),
        (F(-1, 9), F(1, 11), F(3, 4)),
        (F(1, 13), F(-1, 10), F(5, 6)),
    ):
        a, b, p, q, r, s, A, K, K_prime = _triangle_matrices(C, P, d)
        transport = _add(
            _add(K_prime, _multiply(_transpose(A), K)),
            _multiply(K, A),
        )
        R = _multiply(J_INVERSE, K)
        R_square = _multiply(R, R)
        E = C**2 + P**2
        delta = d**4 - 8 * d**2 + 2 * d**2 * E + 9 * E**2

        assert transport == _zero_matrix(4)
        assert a * b - p * s + q * r == delta
        assert R_square == tuple(
            tuple(delta if i == j else F(0) for j in range(4)) for i in range(4)
        )
