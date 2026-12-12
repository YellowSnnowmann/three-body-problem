"""Checks for note 53. The long-time bounds and analytic hypotheses are hand joins."""

import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

from b_anypair_map import scales  # noqa: E402
from b_departure import _relative  # noqa: E402
from j_monotone_map import angular_momentum_squared  # noqa: E402
from what_could_be_kept_map import energy  # noqa: E402


def test_nested_identities():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_nested_time.chem.py"],
        cwd=HERE,
        check=True,
    )


@pytest.mark.parametrize("sign", [-1, 1])
@pytest.mark.parametrize("speed", [F(4, 5), F(2, 5), F(1, 10)])
def test_rational_family_in_jacobi_coordinates(sign, speed):
    # A check of the initial data only. No cutoff N for the time bound is claimed.
    for n in (3, 107, 10**7):
        rows = [
            (F(1, 6), (-F(3, 4), 0), (0, -F(3, 5))),
            (F(1, 2), (F(1, 4), 0), (0, F(1, 5))),
            (F(1, 3), (0, n**2), (sign * speed / n, 0)),
        ]
        _, pos, vel = zip(*rows, strict=True)
        q, y = _relative(pos, 0, 1, 2, F(1, 4), F(3, 4))
        u, v = _relative(vel, 0, 1, 2, F(1, 4), F(3, 4))
        assert q == [1, 0] and u == [0, F(4, 5)]
        assert y == [0, n**2] and v == [sign * speed / n, 0]
        assert angular_momentum_squared(rows) == (F(1, 10) - sign * F(2, 9) * speed * n) ** 2
        # The two outer distances are strictly larger than the Jacobi radius.
        total = energy(rows)
        unperturbed = -F(13, 300) + (speed**2 - 2) / (9 * n**2)
        assert unperturbed < total.lo <= total.hi < 0
    # Cross-check the normalization of S1 for the far body in the largest example.
    assert abs(scales(rows)[2] / n**2 - 4 * speed**2) < F(1, 10**5)
