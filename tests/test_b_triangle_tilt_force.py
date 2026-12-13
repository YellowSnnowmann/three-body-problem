"""Signed tilt and threshold examples of note 167.

The direction choice and the link between a certified count and actual
motions are hand joins to notes 166 and 167. No outside sources are used.
"""

import sys
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify
from b_triangle_tilt import section
from b_triangle_tilt_force import _target, survivor_count, violation
from test_b_triangle_tilt import _case

# An integer shape direction, with the common dilation and rotation removed.
_VECTOR = (
    (0, 0, 0),
    (
        9053376715199783245011796995714452592,
        38564437992684617722593882882861212184,
        -29511061277484834477582085887146759592,
    ),
    (
        -12552331817991437203850812413743647104,
        23537376214725884579337161560818359664,
        -36089708032717321783187973974562006768,
    ),
)


def _near_threshold(factor):
    rows, gravity, floor, a = _case()
    h2 = section(rows, gravity, floor)[3]
    multiplier = factor * h2 / (312 * 10**35)
    result = []
    for (mass, q, v), direction in zip(rows, _VECTOR, strict=True):
        velocity = tuple(v[i] - a * q[i] / 5 + multiplier * direction[i] for i in range(3))
        result.append((mass, q, velocity))
    return result, gravity, floor


def test_tilt_threshold_on_both_sides():
    base, g, d, _ = _case()
    assert survivor_count(base, g, d) == 2
    expected = section(base, g, d)
    for sign, count in ((-1, 0), (0, None), (1, 2)):
        rows, g, d = _near_threshold(1 + F(sign, 10**20))
        r2, v2, u2, h2, s2 = section(rows, g, d)
        assert (r2, v2, u2, h2) == (expected[0], expected[1], 0, expected[3])
        assert F(23, 100) < s2 / h2**2 < F(24, 100)
        assert survivor_count(rows, g, d) == count
        assert violation(rows, g, d) == bool(sign)


def test_velocity_sign_and_relabeling(monkeypatch):
    correct, g, d = _near_threshold(1)
    reverse, _, _ = _near_threshold(-1)
    assert section(correct, g, d) == section(reverse, g, d)
    for rows, excluded in ((correct, False), (reverse, True)):
        for permuted in permutations(rows):
            magnitude, _, _ = _target(permuted, g, d)
            assert F(488599467025, 10**12) < magnitude.lo <= magnitude.hi < F(488599467026, 10**12)
            assert violation(permuted, g, d) == excluded
            # Note 172 also rejects the closer velocity. Keep the earlier
            # sign distinction as an independent check of note 167.
            assert classify(permuted, g, d) == "hit"
            with monkeypatch.context() as patch:
                patch.setattr("b_high_binding._local_violation", lambda *args: False)
                assert classify(permuted, g, d) == ("hit" if excluded else None)


def test_count_requires_the_spatial_domain():
    rows, g, d, _ = _case()
    with pytest.raises(ValueError, match="tilted"):
        survivor_count(rows, g, d / 2)
    with pytest.raises(ValueError, match="mass"):
        survivor_count([(100, *rows[0][1:]), *rows[1:]], g, d)
