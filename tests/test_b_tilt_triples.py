"""Exact centering and frame invariance of note 170 pair triples."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_tilt_triples import triples

MASSES = (1, 2, 3)
POSITIONS = ((0, 0, 0), (1, 0, 0), (0, 1, 0))
VELOCITIES = ((1, 2, 3), (4, 0, 1), (-2, 5, -1))
EXPECTED = (
    (F(-3, 22), F(-3, 22), F(5, 44)),
    (F(-48, 11), F(-48, 11), F(40, 11)),
    (F(-12, 11), F(32, 11), F(-12, 11)),
    1,
)


def test_pair_triples_ignore_common_translation_and_velocity_boost():
    assert triples(MASSES, POSITIONS, VELOCITIES, 6, 2) == EXPECTED

    shifted = tuple((x + 8, y - 3, z + 11) for x, y, z in POSITIONS)
    boosted = tuple((x - 2, y + 7, z + 4) for x, y, z in VELOCITIES)
    assert triples(MASSES, shifted, boosted, 6, 2) == EXPECTED


def test_spatial_reflection_preserves_pair_scalars_and_oriented_spin():
    reflected_positions = tuple((-x, y, z) for x, y, z in POSITIONS)
    reflected_velocities = tuple((-x, y, z) for x, y, z in VELOCITIES)
    assert triples(MASSES, reflected_positions, reflected_velocities, 6, 2) == EXPECTED
