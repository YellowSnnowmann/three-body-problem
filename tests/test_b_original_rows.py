"""Pin the seeded starts in note 71 and check the scope of note 79.

The energy enclosures and their relation to the binding ratio are joined by hand.
The seeded generator uses floats only to select the rational inputs.
"""

import csv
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
    (
        1769,
        (F(109, 117), F(1, 18), F(1, 78)),
        ((181, -639, 26), (-769, 332, -722), (249, 260, 921)),
        ((-211560, 434472, 860688), (192984, -479880, 841080), (52632, 936024, 962856)),
        (-14558, -14557),
    ),
    (
        1390,
        (F(31, 42), F(13, 84), F(3, 28)),
        ((-689, -881, 382), (-553, -831, 826), (-649, 178, -205)),
        ((-449901, -18417, -418329), (385880, -32449, 674413), (68406, 490243, 278886)),
        (-168746, -168745),
    ),
    (
        1639,
        (F(150, 157), F(6, 157), F(1, 157)),
        ((-146, -610, -525), (-853, 63, -333), (310, 111, 109)),
        ((-169668, -1223809, -122538), (697524, -1539580, -1167253), (-1275652, -868763, -89547)),
        (-2371, -2370),
    ),
    (
        1799,
        (F(1, 208), F(89, 104), F(29, 208)),
        ((-81, -328, -843), (667, -734, -982), (303, -896, 928)),
        ((449358, -544362, 173082), (153972, 406224, 177450), (-394758, -381108, 46410)),
        (-8016, -8015),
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


def test_long_sample_is_outside_the_high_binding_range():
    table = Path(any_start_map.HERE) / "data" / "any_start_longer.csv"
    with table.open(newline="") as stream:
        numbers = [int(row["number"]) for row in csv.DictReader(stream)]
    assert len(set(numbers)) == len(numbers) == 195
    for number in numbers:
        rows = any_start_map.draw("litmas", number)
        pair_sum = sum(rows[i][0] * rows[j][0] for i, j in ((0, 1), (0, 2), (1, 2)))
        lower_delta = 1 + 2 * energy(rows).lo / (1000 * pair_sum)
        assert lower_delta > F(976, 1000)
