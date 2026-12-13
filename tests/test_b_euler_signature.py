"""Exact invariance checks for the normalized Euler signature."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_cone as cone
import b_euler_signature as signature
import b_euler_twins as twins


def _rotate(vector):
    x, y, z = vector
    return (3 * x - 4 * y) / 5, (4 * x + 3 * y) / 5, z


def _transform(rows, scale=F(1), shift=(0, 0, 0), boost=(0, 0, 0), rotate=True):
    output = []
    for mass, position, velocity in rows:
        position = tuple(scale**2 * x for x in position)
        velocity = tuple(x / scale for x in velocity)
        if rotate:
            position = _rotate(position)
            velocity = _rotate(velocity)
        output.append(
            (
                mass,
                tuple(x + y for x, y in zip(position, shift, strict=True)),
                tuple(x + y for x, y in zip(velocity, boost, strict=True)),
            )
        )
    return output


@pytest.mark.parametrize("sign", [-1, 1])
def test_signature_is_scale_and_euclidean_invariant(sign):
    rows = twins.critical(sign)
    expected = signature.signature(rows)
    transforms = (
        _transform(rows, scale=F(7, 5), rotate=False),
        _transform(rows),
        _transform(rows, shift=(F(2, 3), F(-5, 7), F(11, 4)), rotate=False),
        _transform(rows, boost=(F(-3, 8), F(13, 6), F(9, 10)), rotate=False),
        _transform(
            rows,
            scale=F(7, 5),
            shift=(F(2, 3), F(-5, 7), F(11, 4)),
            boost=(F(-3, 8), F(13, 6), F(9, 10)),
        ),
    )
    assert all(signature.signature(moved) == expected for moved in transforms)


def test_critical_twins_have_opposite_gap_signatures_and_outcomes():
    negative = twins.critical(-1)
    positive = twins.critical(1)
    negative_signature = signature.signature(negative)
    positive_signature = signature.signature(positive)
    assert negative_signature.position_gram[0] == positive_signature.position_gram[0]
    assert negative_signature.position_gram[1] == -positive_signature.position_gram[1]
    assert negative_signature.difference_area_squared == positive_signature.difference_area_squared
    negative_gap = negative_signature.gap_12_squared - F(1, 4)
    positive_gap = positive_signature.gap_12_squared - F(1, 4)
    assert negative_gap < 0 < positive_gap
    assert cone.classify(negative) == "hit"
    assert cone.classify(positive) == "escape"


def test_planar_inputs_and_exact_type_check():
    rows = twins.critical(1)
    planar = [(mass, position[:2], velocity[:2]) for mass, position, velocity in rows]
    assert isinstance(signature.signature(planar), signature.Signature)
    invalid = [
        (mass, (float(position[0]), position[1]), velocity[:2]) for mass, position, velocity in rows
    ]
    with pytest.raises(TypeError, match="exact rationals"):
        signature.signature(invalid)
