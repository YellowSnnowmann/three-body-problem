"""Exact polynomial checks for the Euler block words in note 145.

The relation from these matrix and polynomial identities to the geometric
monodromy argument is joined by hand in note 145. No external source is used.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_words


def test_dense_charpoly_has_exact_ascending_coefficients():
    matrix = [
        [2, 1, 1, 1],
        [1, 2, 1, 1],
        [1, 1, 2, 1],
        [1, 1, 1, 2],
    ]

    assert b_euler_words.charpoly(matrix) == [5, -16, 18, -8, 1]


def test_product_roots_keeps_multiplicity_and_ascending_order():
    # p has roots 1, 1, -2; q has roots -1, 3. Product roots are
    # -1, -1, 2, 3, 3, -6, with multiplicity.
    p = [2, -3, 0, 1]
    q = [-3, -2, 1]

    assert b_euler_words.poly_product_roots(p, q) == [-108, -108, 81, 52, -30, 0, 1]


def test_resultant_handles_repeated_roots_and_degree_64_second_polynomial():
    # p=(x-1)^2(x+1)^2, q=x^64+1, so resultant(p,q)=2^4.
    p = [1, 0, -2, 0, 1]
    q = [1] + [0] * 63 + [1]

    assert b_euler_words.resultant(p, q) == 16


def test_resultant_sign_for_linear_second_polynomial():
    # For the same p, product (root(p)-5) is (-4)^2*6^2.
    p = [1, 0, -2, 0, 1]
    q = [-5, 1]

    assert b_euler_words.resultant(p, q) == 576
