"""Checks of the exact starts of note 58. The long-time and measure proofs are by hand."""

import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

from b_velocity_curve import rows  # noqa: E402
from what_could_be_kept_map import energy  # noqa: E402


def test_scalar_steps():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_velocity_curve.chem.py"],
        cwd=HERE,
        check=True,
    )


@pytest.mark.parametrize("scale", [1, 31, 10**6])
def test_the_whole_velocity_change_keeps_both_integrals(scale):
    # A consistency check independent of any threshold on the scale.
    states = set()
    for t in (0, F(1, 10), F(-1, 10), F(2, 201), F(-13, 130003)):
        data = rows(scale, t)
        assert all(type(x) is F for m, q, u in data for x in (m, *q, *u))
        for j in range(2):
            assert sum(m * q[j] for m, q, _ in data) == 0
            assert sum(m * u[j] for m, _, u in data) == 0
        assert [(m, q) for m, q, _ in data] == [(m, q) for m, q, _ in rows(scale, 0)]
        spin = sum(m * (x * v - y * u) for m, (x, y), (u, v) in data)
        kinetic = sum(m * (u**2 + v**2) / 2 for m, _, (u, v) in data)
        assert spin == F(1, 10) + F(scale, 45)
        assert kinetic == F(17, 400) + F(1, 900 * scale**2)
        assert energy(data).hi < 0
        states.add(data)
    assert len(states) == 5


def test_domain():
    with pytest.raises(ValueError, match="scale"):
        rows(0, 0)
    with pytest.raises(ValueError, match="interval"):
        rows(1, F(1, 9))
    with pytest.raises(TypeError, match="exact"):
        rows(10, 0.01)
