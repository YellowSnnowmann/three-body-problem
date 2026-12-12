"""Exact inputs and scalar checks for note 20. The asymptotic joins are by reading."""

import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_periapse  # noqa: E402
import what_could_be_kept_map as kept  # noqa: E402


@pytest.mark.parametrize("n", [1, 100, 10**12])
def test_families_share_the_unperturbed_threshold(n):
    for direction, expected in [
        ((1, 0), Fraction(-985, 4704)),
        ((0, 1), Fraction(115, 2352)),
    ]:
        result = b_periapse.family(n, direction)
        assert result["scaled_energy"] == 0
        assert result["scaled_spin"] == 6
        assert result["fourth_order"] == expected
        one, two, third = result["rows"]
        assert kept.energy(result["rows"]).hi < 0
        assert two[2][1] - one[2][1] == Fraction(5, 2)
        assert sum(x * v for x, v in zip(third[1], third[2], strict=True)) == 0
        assert sum(x**2 for x in third[1]) == 9 * n**4
        assert sum(x**2 for x in third[2]) == Fraction(4, n**2)


def test_exact_direction_required():
    with pytest.raises(TypeError):
        b_periapse.family(10, (0.6, 0.8))
    with pytest.raises(ValueError):
        b_periapse.family(10, (1, 1))
    with pytest.raises(ValueError):
        b_periapse.family(0, (0, 1))


def test_periapse_scalar_checks():
    names = ("b_delaunay", "b_apsidal_mean", "b_polar_clock", "b_periapse", "b_circuit")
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


def test_explicit_turn_count_and_escape():
    n = 10**8
    result = b_periapse.passage_bound(n, (1, 0))
    assert result["kind"] == "returns"
    assert result["count"] == Fraction(985, 4704) * n**2 // (6 * 10**7)
    assert result["count"] >= 10**6
    assert 2 * n**6 == result["radius_lower_at_apoapsis"] < result["radius_upper"]
    assert result["radius_upper"] < 70 * n**6
    assert result["safe_time"] > 10**79
    assert result["margin_at_apoapsis"] * result["radius_upper"] == Fraction(8, 3)
    assert b_periapse.passage_bound(n, (0, 1)) == {"kind": "escape"}


def test_certificates_are_strict_and_scale_with_the_direction():
    assert b_periapse.passage_bound(10**6 - 1, (1, 0)) is None
    assert b_periapse.passage_bound(10**6, (Fraction(3, 5), Fraction(4, 5)))["kind"] == "returns"
    assert b_periapse.passage_bound(10**6, (Fraction(5, 13), Fraction(12, 13)))["kind"] == "escape"


def test_small_coefficient_can_be_inconclusive():
    # This direction lies close to the zero of the averaged quadrupole.
    direction = (Fraction(1577, 3625), Fraction(3264, 3625))
    assert b_periapse.passage_bound(10**6, direction) is None
    assert b_periapse.passage_bound(240000 * 3625, direction) == {"kind": "escape"}
