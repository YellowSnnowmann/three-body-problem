"""Exact census for the regular starts joined by hand in note 93."""

import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402
import b_spins_map  # noqa: E402
import what_could_be_kept_map as kept  # noqa: E402
from chemlean.library import check_once  # noqa: E402


def _cross_square(a, b):
    """Squared norm of the cross product of exact three-vectors."""
    cross = (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )
    return sum(component * component for component in cross)


def _pad(vector):
    return [*map(Fraction, vector), *([Fraction(0)] * (3 - len(vector)))]


def test_all_195_three_spin_starts_have_regular_exact_levels():
    names = check_once(HERE / "j_hill.chem.py").names
    tree = names["_tree"]
    starts = b_spins_map.fates()
    assert len(starts) == 195

    for number in starts:
        drawn = any_start_map.draw("litmas", number)
        start = tree.start(drawn)
        spin_squared = names["spin_squared"](start)
        assert spin_squared > 0

        lagrange = names["lagrange_number"](start.masses, start.g)
        assert names["spin_number_sign"](start, lagrange) != 0
        energy = kept.energy(drawn)
        K = -2 * energy * spin_squared
        assert K.hi < lagrange or K.lo > lagrange

        signs = names["saddle_signs"](start)
        assert len(signs) == 3
        assert all(sign[2] in (-1, 1) for sign in signs)
        for low, high, sign in signs:
            if sign == -1:
                assert K.hi < low
            else:
                assert K.lo > high

        places = [_pad(place) for _, place, _ in drawn]
        first = [b - a for a, b in zip(places[0], places[1], strict=True)]
        second = [b - a for a, b in zip(places[0], places[2], strict=True)]
        assert _cross_square(first, second) > 0
