"""Exact modular checks for the quadratic bending obstruction in note 151.

The passage from the modular calculation to the characteristic-zero
obstruction is a hand join in note 151. No outside source is used.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_bending


def _multiply_mod(left, right, prime):
    return [
        [
            sum(left[i][k] * right[k][j] for k in range(len(right))) % prime
            for j in range(len(right[0]))
        ]
        for i in range(len(left))
    ]


def test_obstruction_residual_prefixes():
    assert b_euler_bending.obstruction(181, 19, 28)[:4] == [27, 115, 68, 45]
    assert b_euler_bending.obstruction(193, 81, 14)[:4] == [138, 186, 148, 82]


def test_obstruction_requires_unique_rank_solutions():
    with pytest.raises(ValueError, match="not unique"):
        b_euler_bending.obstruction(109, 33, 40)


@pytest.mark.parametrize(
    "args",
    ((181, 18, 28), (181, 19, 27), (7, 1, 1)),
)
def test_obstruction_rejects_invalid_field_roots(args):
    with pytest.raises(ValueError):
        b_euler_bending.obstruction(*args)


def test_projector_is_idempotent_with_trace_two_over_the_prime_field():
    prime = 181
    d, unit, root = 53, 19, 28
    for c in range(prime):
        projector = b_euler_bending._projector(c, d, unit, root, prime)
        square = _multiply_mod(projector, projector, prime)
        assert square == [[value % prime for value in row] for row in projector]
        assert sum(projector[i][i] for i in range(4)) % prime == 2
