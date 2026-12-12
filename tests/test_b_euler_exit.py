"""Exact checks for note 65. The analytic comparison and orbit joins are by hand."""

import subprocess
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_euler_exit as e  # noqa: E402


def test_mode_identities():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_euler_mode.chem.py"],
        cwd=HERE,
        check=True,
    )


def test_central_configuration():
    x, w = e._vectors()
    d, masses = e.MODE, e.MASSES
    assert x[1] - x[0] == w[2] - w[1] == 1 and x[2] - x[1] == F(1, 2)
    assert max(map(abs, x)) < F(13, 10) and max(map(abs, w)) < 1
    assert -F(1, 10) < w[1] - w[0] < 0
    for z, factor in ((x, 1), (w, d)):
        assert sum(m * r for m, r in zip(masses, z, strict=True)) == 0
        for i in range(3):
            assert (
                sum(masses[j] * (z[i] - z[j]) / abs(x[i] - x[j]) ** 3 for j in range(3) if j != i)
                == factor * z[i]
            )
    discriminant = 9 * d**2 - 8 * d
    assert isqrt(discriminant.numerator) ** 2 != discriminant.numerator
    assert F(3, 2) < e.growth().lo <= e.growth().hi < F(7, 4)
    assert 5 < discriminant < 36 and 2 < d < F(11, 5)


def rows(delta=F(0), scale=F(1)):
    return [
        (m, (scale * z / 484, 0), (delta * int(i == 2), scale * 22 * z))
        for i, (m, z) in enumerate(zip(e.MASSES, e._vectors()[0], strict=True))
    ]


@pytest.mark.parametrize("power", [50, 200, 1000])
def test_opposite_exits(power):
    delta = F(1, 10**power)
    assert e.classify(rows()) == "stay"
    assert e.classify(rows(scale=1 + delta)) == "stay"
    assert e.classify(rows(delta)) == "escape"
    assert e.classify(rows(-delta)) == "hit"
    assert e.classify(rows(delta**5, 1 + delta)) == "escape"
    assert e.classify(rows(-(delta**5), 1 + delta)) == "hit"


def test_arbitrarily_close_to_kernel():
    # Only used to choose directions. Verify the signs by the exact quartic.
    n = 2**320
    lo, hi = n, 2 * n
    d = e.MODE
    while hi - lo > 1:
        mid = (lo + hi) // 2
        t = F(mid, n)
        if t**4 + (2 - d) * t**2 + (1 + 2 * d) * (1 - d) > 0:
            hi = mid
        else:
            lo = mid
    # Numerator is rate - k/n.
    for k, answer in ((lo, 1), (hi, -1)):
        assert e._amplitude((0, F(k, n) / (2 * (d - 1)), 0, F(1, 2)))[0] == answer


def test_domain():
    assert e.classify(rows(F(1, 100))) is None
    with pytest.raises(TypeError):
        e.classify(rows(0.0))
    with pytest.raises(ValueError):
        e.classify(rows()[::-1])
