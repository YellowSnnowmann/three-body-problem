"""Pin three exact seeded starts used in note 71."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import any_start_map
from what_could_be_kept_map import energy

CASES = (
    (
        317,
        (F(1, 67), F(1, 67), F(65, 67)),
        ((320, 826), (-335, 609), (244, 317)),
        ((482466, -1005042), (-270456, 412560), (21774, -1080678)),
        (-32162, -32161),
    ),
    (
        350,
        (F(29, 30), F(17, 660), F(1, 132)),
        ((534, -236, -786), (-575, 335, -508), (-228, 698, 863)),
        ((160179, -356286, -404190), (391715, 419160, 351296), (-371755, -472553, -358282)),
        (-6667, -6666),
    ),
    (
        829,
        (F(16, 607), F(575, 607), F(16, 607)),
        ((31, -681, -241), (362, 32, -918), (823, -548, 542)),
        ((119944, 166944, 220336), (152656, -131224, 173336), (-244400, -245904, 218456)),
        (-36526, -36525),
    ),
    (
        1991,
        (F(188, 223), F(31, 223), F(4, 223)),
        ((130, -593, 698), (-66, -370, 547), (82, -328, -92)),
        ((-46979, -425397, -168521), (72408, -128869, 215931), (132748, 419794, 147402)),
        (-352325, -352324),
    ),
)


def test_original_rows_and_exact_energy_intervals():
    """The float-based seeded generator selects these pinned rational fractions."""
    for index, masses, places, speeds, energy_bounds in CASES:
        rows = any_start_map.draw("litmas", index)
        assert tuple(mass for mass, _, _ in rows) == masses
        assert tuple(tuple(1000 * value for value in place) for _, place, _ in rows) == places
        assert tuple(tuple(10**6 * value for value in speed) for _, _, speed in rows) == speeds

        scaled_energy = energy(rows) * 10**6
        lower, upper = energy_bounds
        assert scaled_energy.lo > lower
        assert scaled_energy.hi < upper
