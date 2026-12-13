"""Exact interval covers for note 175.

The limiting equations and the implication for all sufficiently small
launches are hand joins. No external sources are used.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_gram_clearance import cover


@pytest.mark.parametrize(
    ("masses", "expected"),
    [
        ((1, 2, 3), ((14, 5), (13, 5))),
        ((1, 1, 1), ((11, 5), (12, 5))),
        ((1, 1, 2), ((15, 5), (14, 5))),
        ((3, 4, 5), ((12, 4), (18, 6))),
    ],
)
def test_complete_projective_cover(masses, expected):
    assert cover(masses) == expected


def test_unresolved_chart_returns_no_certificate():
    assert cover(max_depth=1) is None


def test_centre_identity_on_degree_thirteen_mass_grid():
    from b_gram_center import centered

    for i in range(14):
        for j in range(14 - i):
            assert centered((i + 1, j + 1, 14 - i - j))


def test_one_changed_position_dot_product_fails_the_centre_identity(monkeypatch):
    import b_gram_center

    original = b_gram_center._coefficient

    def perturbed(masses, heights):
        first, *rest = original(masses, heights)
        return ((first[0] + 1, first[1]), *rest)

    monkeypatch.setattr(b_gram_center, "_coefficient", perturbed)
    assert not b_gram_center.centered((1, 2, 3))
