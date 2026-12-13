"""Exact screens for the level sections in note 111.

Joins by reading: the section construction after the level hypotheses in
note 111. The matching-motion argument is not checked here. No external
sources are used.
"""

import csv
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402
import b_level_shot as shot  # noqa: E402
import b_match_level  # noqa: E402
from what_could_be_kept_map import PAIRS  # noqa: E402


@pytest.fixture(scope="module")
def scanned():
    return shot.scan()


def test_scan_has_one_entry_for_each_of_the_195_draws(scanned):
    with (HERE / "data" / "kam_for_the_195.csv").open(newline="") as source:
        expected = {int(row["number"]) for row in csv.DictReader(source)}
    assert len(expected) == 195
    assert set(scanned) == expected
    assert len(scanned) == len(set(scanned))
    assert all(len(sections) == len(PAIRS) for sections in scanned.values())
    counts = Counter(sum(section is not None for section in values) for values in scanned.values())
    assert counts == Counter({3: 188, 2: 7})
    assert max(section for values in scanned.values() for section in values if section) == 1_048_576


def test_scanned_slots_match_exact_level_floor_eligibility(scanned):
    floor = F(1, 1000)
    for number, sections in scanned.items():
        rows = any_start_map.draw("litmas", number)
        levels = b_match_level.levels(rows)
        assert len(levels) == 3
        for section, level in zip(sections, levels, strict=True):
            if level.b.lo > floor:
                assert section is not None, number
                assert section >= 1 and section & (section - 1) == 0, number
                assert section.bit_length() % 2 == 1, number
            elif level.b.hi <= floor:
                assert section is None, number
            else:
                assert section is None, number


def test_sections_follow_pair_labels_under_a_permutation():
    rows = any_start_map.draw("litmas", 101)
    floor = F(1, 1000)
    original = shot.sections(rows, floor)
    permutation = (1, 0, 2)
    relabeled = [rows[i] for i in permutation]
    changed = shot.sections(relabeled, floor)

    for new_index, (i, j) in enumerate(PAIRS):
        original_pair = tuple(sorted((permutation[i], permutation[j])))
        old_index = PAIRS.index(original_pair)
        assert changed[new_index] == original[old_index]


def test_floor_boundary_and_validation():
    rows = any_start_map.draw("litmas", 101)
    levels = b_match_level.levels(rows)
    for index, level in enumerate(levels):
        at_upper_endpoint = shot.sections(rows, level.b.hi)
        assert at_upper_endpoint[index] is None

    with pytest.raises(ValueError):
        shot.sections(rows, 0)
    assert len(shot.sections(rows, 1)) == 3
    with pytest.raises(TypeError):
        shot.sections(rows, 0.001)
