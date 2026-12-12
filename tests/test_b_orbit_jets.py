"""Exact modular Taylor-rank checks for Newton orbit jets."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402
import b_orbit_jets as jets  # noqa: E402


def test_positive_radical_signs_are_selected_from_exact_relations() -> None:
    rows = [
        (F(1, 3), [F(0), F(0)], [F(0), F(0)]),
        (F(1, 3), [F(3), F(0)], [F(0), F(0)]),
        (F(1, 3), [F(0), F(4)], [F(0), F(0)]),
    ]
    prime, roots = jets.prime_and_roots(rows)
    assert prime % 4 == 3
    assert prime > 1000
    assert roots == (3, 4, 5)
    assert roots[0] * roots[1] * roots[2] % prime == 60


def test_shared_square_classes_agree():
    p = 1031
    roots = jets._root_assignment([F(2), F(8), F(4)], p)
    assert roots[0] * roots[1] % p == 4
    assert roots[2] == 2


def test_first_newton_accelerations_for_a_three_four_five_triangle():
    rows = [(1, [0, 0], [0, 0]), (2, [3, 0], [0, 0]), (3, [0, 4], [0, 0])]
    p, roots = jets.prime_and_roots(rows)
    state = jets._jets(rows, p, roots, 2)
    acc = [-F(3, 9) - F(9, 125), F(12, 125) - F(3, 16), F(6, 125) - F(2, 9), -F(4, 16) - F(8, 125)]
    for x, v, a in zip(state[:4], state[4:], acc, strict=True):
        assert v[1] == jets._mod(a, p) == 2 * x[2] % p
        assert v[2] == 0


def test_jet_matrix_supports_higher_monomial_degree() -> None:
    rows = any_start_map.draw("litmas", 89)
    prime, _roots, exponents, matrix = jets.jet_matrix(rows, 3, 3)
    assert prime % 4 == 3
    assert len(exponents) == 165  # C(8 + 3, 3), all monomials of degree at most three.
    assert len(matrix) == 4
    assert all(len(row) == len(exponents) for row in matrix)


def test_symmetric_orbit_has_extra_relations() -> None:
    rows = [
        (F(1, 3), [F(-1), F(0)], [F(-1), F(1)]),
        (F(1, 3), [F(1), F(0)], [F(1), F(1)]),
        (F(1, 3), [F(0), F(1)], [F(0), F(0)]),
    ]
    p, _, _, matrix = jets.jet_matrix(rows, 2, 60)
    assert jets._rank(matrix, p) < 44


def test_collisions_and_float_inputs_are_rejected() -> None:
    collision = [
        (F(1, 3), [F(0), F(0)], [F(0), F(0)]),
        (F(1, 3), [F(0), F(0)], [F(1), F(0)]),
        (F(1, 3), [F(0), F(1)], [F(0), F(1)]),
    ]
    with pytest.raises(ValueError, match="collision"):
        jets.prime_and_roots(collision)
    float_rows = [(1.0, [0, 0], [0, 0]), (1, [1, 0], [0, 0]), (1, [0, 1], [0, 0])]
    with pytest.raises(TypeError, match="float"):
        jets.prime_and_roots(float_rows)
