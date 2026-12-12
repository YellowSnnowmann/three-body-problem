"""Compare the two exact signs in note 18. The orbit estimates are joined by reading."""

import subprocess
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_excursion_map as trips  # noqa: E402
import b_shot_orbit as orbit  # noqa: E402


def _rows(n, direction, relative_speed=2):
    # S v² = 12 exactly. The direction is a rational unit vector.
    assert sum(x**2 for x in direction) == 1
    section = 12 * n**2
    return [
        (1, (Fraction(-3, 4), 0, 0), (0, -3 * Fraction(relative_speed, 4), 0)),
        (3, (Fraction(1, 4), 0, 0), (0, Fraction(relative_speed, 4), 0)),
        (2, tuple(section * x for x in direction), tuple(Fraction(x, n) for x in direction)),
    ]


def test_kepler_escape_speed_depends_on_orientation():
    n = 10000
    for direction in [(1, 0, 0), (0, 1, 0), (Fraction(12, 13), 0, Fraction(5, 13))]:
        result = trips.outward_trip(_rows(n, direction), (0, 1))
        assert result["kind"] == "return"
        assert 12 * n**2 < result["radius_upper"]
    for direction in [(0, 0, 1), (Fraction(3, 5), 0, Fraction(4, 5))]:
        assert trips.outward_trip(_rows(n, direction), (1, 0)) == {"kind": "escape"}
    assert orbit.shot(12 * n**2, Fraction(1, n), 0) == "return"


def test_eccentric_binary_distinguishes_two_in_plane_directions():
    # The starting separation is a periapsis with eccentricity 9/16.
    n = 100000
    speed = Fraction(5, 2)
    assert trips.outward_trip(_rows(n, (1, 0, 0), speed), (0, 1))["kind"] == "return"
    assert trips.outward_trip(_rows(n, (0, 1, 0), speed), (0, 1)) == {"kind": "escape"}


def test_an_unresolved_shift_gets_no_verdict():
    n = 10000
    section = 12 * n**2
    speed = (1 + Fraction(3, 128 * section**2)) / n
    assert orbit.shot(section, speed, 0) is None
    rows = _rows(n, (1, 0, 0))
    rows[2] = (2, (section, 0, 0), (speed, 0, 0))
    assert trips.outward_trip(rows, (0, 1)) is None


def test_mean_proofs():
    names = ("b_kepler_mean", "b_mean_error")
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
