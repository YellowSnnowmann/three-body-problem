"""Independent vector Newton checks for the note-173 Gram Taylor field."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_gram_field import PAIRS, base, field, matrix


def _dot(left, right):
    return sum((x * y for x, y in zip(left, right, strict=True)), Interval(0, left[0].bits))


def _sub(left, right):
    return tuple(x - y for x, y in zip(left, right, strict=True))


def _mul(vector, scalar):
    return tuple(x * scalar for x in vector)


def _gram_pack(vectors):
    return tuple(_dot(vectors[i], vectors[j]) for i, j in PAIRS)


def _direct_newton_field(masses, vectors):
    m0, m1, m2 = masses
    total = sum(masses)
    q1, q2, v1, v2 = vectors
    d01 = _dot(q1, q1)
    d02 = _dot(q2, q2)
    d12 = _dot(_sub(q2, q1), _sub(q2, q1))
    f01 = 1 / (d01 * d01.root())
    f02 = 1 / (d02 * d02.root())
    f12 = 1 / (d12 * d12.root())
    acceleration1 = tuple(
        -F(m0 + m1, total) * f01 * x - F(m2, total) * f12 * x + F(m2, total) * (f12 - f02) * y
        for x, y in zip(q1, q2, strict=True)
    )
    acceleration2 = tuple(
        F(m1, total) * (f12 - f01) * x - F(m0 + m2, total) * f02 * y - F(m1, total) * f12 * y
        for x, y in zip(q1, q2, strict=True)
    )
    derivatives = (v1, v2, acceleration1, acceleration2)
    return tuple(
        _dot(derivatives[i], vectors[j]) + _dot(vectors[i], derivatives[j]) for i, j in PAIRS
    )


def test_base_is_equilateral_rotation_and_linear_matrix_columns():
    root3 = Interval(3, 192).root()
    assert all(
        not isinstance(value, float) for candidate in (base(0), base(1)) for value in candidate
    )
    packed = base(root3)
    expected = (1, F(1, 2), 0, -root3 / 2, 1, root3 / 2, 0, 1, F(1, 2), 1)
    for actual, target in zip(packed, expected, strict=True):
        if isinstance(actual, Interval):
            assert actual.lo == target.lo and actual.hi == target.hi
        else:
            assert actual == target

    for masses in ((1, 2, 3), (1, 1, 1)):
        assert all(
            linear.lo <= 0 <= linear.hi and quadratic.lo <= 0 <= quadratic.hi
            for linear, quadratic in zip(*field(masses, root3, (0,) * 10), strict=True)
        )
        operator = matrix(masses, root3)
        for column in range(10):
            unit = tuple(int(i == column) for i in range(10))
            actual = tuple(operator[row][column] for row in range(10))
            expected = field(masses, root3, unit)[0]
            assert all(
                (a.lo, a.hi) == (b.lo, b.hi) if isinstance(a, Interval) else a == b
                for a, b in zip(actual, expected, strict=True)
            )


def test_taylor_field_matches_independent_newton_vectors():
    bits = 224
    root3 = Interval(3, bits).root()
    eps = F(1, 10**4)
    for masses in ((1, 2, 3), (1, 1, 1)):
        vectors = (
            (Interval(1 + eps, bits), Interval(eps / 3, bits), Interval(eps / 11, bits)),
            (
                Interval(F(1, 2) - eps / 4, bits),
                root3 / 2 + Interval(eps / 5, bits),
                Interval(eps / 13, bits),
            ),
            (Interval(-eps / 6, bits), Interval(1 + eps / 7, bits), Interval(eps / 17, bits)),
            (
                -root3 / 2 + Interval(eps / 8, bits),
                Interval(F(1, 2) - eps / 9, bits),
                Interval(-eps / 19, bits),
            ),
        )
        delta = tuple(
            value - target for value, target in zip(_gram_pack(vectors), base(root3), strict=True)
        )
        linear, quadratic = field(masses, root3, delta)
        approximation = tuple(a + b for a, b in zip(linear, quadratic, strict=True))
        direct = _direct_newton_field(masses, vectors)
        tolerance = F(1, 10**8)
        assert all(
            (value - approx).lo >= -tolerance and (value - approx).hi <= tolerance
            for value, approx in zip(direct, approximation, strict=True)
        )
