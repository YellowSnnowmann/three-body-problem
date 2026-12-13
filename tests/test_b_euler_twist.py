"""Exact enclosure checks for the Euler twist calculation in note 145."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_euler_twist import BITS, UNIT, Disk, verify


def test_disk_arithmetic_with_integers_and_dyadic_complex_centres():
    disk = Disk(2 * UNIT, -3 * UNIT, UNIT // 4)
    assert disk + 3 == Disk(5 * UNIT, -3 * UNIT, UNIT // 4)
    assert 3 + disk == Disk(5 * UNIT, -3 * UNIT, UNIT // 4)
    assert disk - 3 == Disk(-UNIT, -3 * UNIT, UNIT // 4)
    assert 3 - disk == Disk(UNIT, 3 * UNIT, UNIT // 4)
    assert disk * -2 == Disk(-4 * UNIT, 6 * UNIT, UNIT // 2)
    assert -2 * disk == Disk(-4 * UNIT, 6 * UNIT, UNIT // 2)

    left = Disk(UNIT // 2, UNIT // 4)
    right = Disk(UNIT // 4, -UNIT // 2)
    assert left + right == Disk(3 * UNIT // 4, -UNIT // 4)
    assert left * right == Disk(UNIT // 4, -3 * UNIT // 16, 3)
    assert left.excludes_zero()
    assert not Disk(1, 0, 1).excludes_zero()
    assert UNIT.bit_length() - 1 == BITS


def test_all_twist_resultant_enclosures_exclude_zero():
    assert verify() == [True] * 24
