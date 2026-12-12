"""Exact rational checks for the diameter threshold calculator."""

import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_diameter  # noqa: E402


def _kinetic_in_center_frame(masses, velocities):
    total = sum(masses)
    center_velocity = tuple(
        sum((masses[i] * velocities[i][axis] for i in range(3)), Fraction(0)) / total
        for axis in range(2)
    )
    return sum(
        (
            masses[i]
            * sum(
                ((velocities[i][axis] - center_velocity[axis]) ** 2 for axis in range(2)),
                Fraction(0),
            )
            / 2
            for i in range(3)
        ),
        Fraction(0),
    )


def _triangle_energy(masses, lam, velocities):
    """Energy for the 3-4-5 triangle, with all terms evaluated as fractions."""
    distances = (3 * lam, 4 * lam, 5 * lam)
    pairs = ((0, 1), (0, 2), (1, 2))
    potential = sum(
        (masses[i] * masses[j] / r for (i, j), r in zip(pairs, distances, strict=True)),
        Fraction(0),
    )
    kinetic = _kinetic_in_center_frame(masses, velocities)
    return kinetic - potential, kinetic, distances


def test_unequal_triangle_can_meet_old_threshold_at_equality() -> None:
    gravity, cutoff = Fraction(1), Fraction(1, 1000)
    masses = (Fraction(1), Fraction(2), Fraction(3))
    velocities = (
        (Fraction(1, 10), Fraction(0)),
        (Fraction(0), Fraction(1, 10)),
        (Fraction(-1, 10), Fraction(1, 20)),
    )
    lam = Fraction(12560, 14400097)
    energy, kinetic, distances = _triangle_energy(masses, lam, velocities)

    assert kinetic == Fraction(97, 4800)
    assert energy == -3000
    assert max(masses[i] * masses[j] for i, j in ((0, 1), (0, 2), (1, 2))) == 6
    assert min(distances) > cutoff
    assert 2 * abs(energy) * cutoff == 6

    got = b_diameter.diameter_bounds(masses, gravity, cutoff, Fraction(1, 100))
    assert got["threshold"] < 3000
    assert Fraction(1, 10**62) < 3000 - got["threshold"] < Fraction(1, 10**61)
    assert 10**63 < got["diameter"] < 10**64
    assert max(distances) < Fraction(1, 100)
    assert len(got["pairs"]) == 3
    assert all(isinstance(row["threshold"], Fraction) for row in got["pairs"])
    assert isinstance(got["diameter"], Fraction)


def test_exact_energy_below_old_threshold_passes_new_one() -> None:
    gravity, cutoff, initial_diameter = Fraction(1), Fraction(1, 1000), Fraction(1, 100)
    masses = (Fraction(1), Fraction(2), Fraction(3))
    got = b_diameter.diameter_bounds(masses, gravity, cutoff, initial_diameter)
    old_threshold = Fraction(6, 2) / cutoff
    energy_magnitude = (got["threshold"] + old_threshold) / 2
    velocities = (
        (Fraction(1, 10), Fraction(0)),
        (Fraction(0), Fraction(1, 10)),
        (Fraction(-1, 10), Fraction(1, 20)),
    )

    # Keep the modest exact velocities from the equality example; choose the
    # rational scale so that the total energy is exactly -energy_magnitude.
    kinetic = Fraction(97, 4800)
    lam = Fraction(157, 60) / (energy_magnitude + kinetic)
    energy, actual_kinetic, distances = _triangle_energy(masses, lam, velocities)

    assert actual_kinetic == kinetic
    assert energy == -energy_magnitude
    assert got["threshold"] < energy_magnitude < old_threshold
    assert 2 * abs(energy) * cutoff < 6
    assert min(distances) > cutoff
    assert max(distances) < initial_diameter
    assert got["diameter"] > initial_diameter


@pytest.mark.parametrize(
    ("masses", "gravity", "cutoff", "initial_diameter", "error"),
    [
        ((1, 2), 1, Fraction(1, 1000), Fraction(1, 100), ValueError),
        ((1, 0, 3), 1, Fraction(1, 1000), Fraction(1, 100), ValueError),
        ((1, 2, 3), 0, Fraction(1, 1000), Fraction(1, 100), ValueError),
        ((1, 2, 3), 1, 0, Fraction(1, 100), ValueError),
        ((1, 2, 3), 1, Fraction(1, 100), Fraction(1, 1000), ValueError),
        ((1, 2.0, 3), 1, Fraction(1, 1000), Fraction(1, 100), TypeError),
    ],
)
def test_rejects_pathological_inputs(masses, gravity, cutoff, initial_diameter, error) -> None:
    with pytest.raises(error):
        b_diameter.diameter_bounds(masses, gravity, cutoff, initial_diameter)


def test_diameter_proofs():
    names = ("b_tidal_work", "b_half_turn", "b_no_long_ascent")
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--sorries",
            *(f"{name}.chem.py" for name in names),
        ],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=True,
    )
    for name in names:
        assert f"{name}.chem.py: ok" in result.stdout, result.stdout
