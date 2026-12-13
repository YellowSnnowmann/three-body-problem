"""Exact rational subspace checks for note 155.

The admissibility criterion and its spectral interpretation are hand joins
to note 155. No outside source is used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_frame

X = (1, 0, 0, 0, 0, 0)
Y = (0, 1, 0, 0, 0, 0)
P = (0, 0, 1, 0, 0, 0)
Q = (0, 0, 0, 1, 0, 0)
Z = (0, 0, 0, 0, 1, 0)
K = (0, 0, 0, 0, 0, 1)

CHANGE = (
    (F(1), F(0), F(1)),
    (F(1), F(2), F(0)),
    (F(0), F(1), F(1)),
)


def _changed_basis(columns):
    return tuple(
        tuple(
            sum(CHANGE[row][column] * columns[row][coordinate] for row in range(3))
            for coordinate in range(6)
        )
        for column in range(3)
    )


def test_admissibility_of_the_named_coordinate_frames():
    assert b_euler_frame.admissible((X, Y, Z))
    assert not b_euler_frame.admissible((X, Q, Z))
    assert b_euler_frame.admissible((P, Q, K))
    assert not b_euler_frame.admissible((P, Z, K))
    assert not b_euler_frame.admissible((X, Y, X))


def test_admissibility_is_invariant_under_invertible_rational_basis_changes():
    assert b_euler_frame.admissible(_changed_basis((X, Y, Z)))
    assert not b_euler_frame.admissible(_changed_basis((X, Q, Z)))
    assert b_euler_frame.admissible(_changed_basis((P, Q, K)))
    assert not b_euler_frame.admissible(_changed_basis((P, Z, K)))


def test_six_independent_coordinate_columns_are_admissible():
    assert b_euler_frame.admissible((X, Y, P, Q, Z, K))
