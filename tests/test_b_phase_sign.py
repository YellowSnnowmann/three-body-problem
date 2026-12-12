"""Exact tests of the two choices of phase in note 19.

The hand proof supplies the orbital bounds and the joins to the test.
"""

import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

from b_shot_orbit import planar_phase  # noqa: E402


def test_same_energy_and_spin_opposite_first_trips():
    n = 10**20
    S = 12 * n**2
    speed = (1 + Fraction(3, 128 * S**2)) / n
    assert S * speed**2 / 12 - 1 - Fraction(3, 64 * S**2) == Fraction(9, 16384 * S**4)
    assert -Fraction(3, 2) + 2 * speed**2 / 3 < -Fraction(13, 10)
    samples = []
    for sign, expected in [(1, "return"), (-1, "escape")]:
        x, y = Fraction(3, 5), sign * Fraction(4, 5)
        distances2 = tuple(
            (S * x - q) ** 2 + (S * y) ** 2 for q in (-Fraction(3, 4), Fraction(1, 4))
        )
        spin = Fraction(3, 2) + Fraction(4, 3) * (S * x * speed * y - S * y * speed * x)
        samples.append((distances2, spin))
        assert planar_phase(S, speed, (x, y)) == expected
    assert samples[0] == samples[1]


def test_zero_phase_correction_within_remainder_is_unresolved():
    n = 10**20
    S = 12 * n**2
    speed = (1 + Fraction(3, 128 * S**2)) / n
    assert planar_phase(S, speed, (1, 0)) is None
    with pytest.raises(TypeError):
        planar_phase(S, float(speed), (1, 0))
    with pytest.raises(ValueError):
        planar_phase(S, speed, (1, 1))
    with pytest.raises(ValueError):
        planar_phase(12, 1, (1, 0))


def test_phase_sign_proof():
    result = subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "--sorries", "b_phase_sign.chem.py"],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "b_phase_sign.chem.py: ok" in result.stdout, result.stdout
