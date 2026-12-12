"""Check the B2 bounds and failure cases. The full Taylor replay is a separate command."""

import json
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import b2_barrier as barrier  # noqa: E402
import b2_cover as cover  # noqa: E402
import kam_b2_taylor as tm  # noqa: E402
from b2_stay import distance_bounds  # noqa: E402


@pytest.mark.parametrize("name", ["inside", "section", "iteration"])
def test_scalar_checks(name):
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), f"b2_{name}.chem.py"],
        cwd=HERE,
        check=True,
    )


def test_boundary_and_interpolation():
    angle, action, miss = barrier.check()
    assert 0 < angle < F(1, 10)
    assert 0 < action < F(1, 5)
    assert 0 < miss < F(1, 10**22)
    assert barrier.residual(F(2, 10**31)) > F(2, 10**22)


def test_all_boundary_discs_are_required():
    with pytest.raises(ValueError, match="zip"):
        cover.cover([])
    wrong = json.loads(barrier._DISCS.read_text().splitlines()[1])
    with pytest.raises(ValueError, match="wrong disc"):
        cover.cover([wrong])


def test_cell_bound_includes_complex_variation_and_rest():
    s = tm.shape(2)
    coeff = [0] * s.size
    coeff[s.place[1, 1, 0]] = tm.ONE
    uv = tm.Model(s, tuple(coeff), tm.ONE // 8)
    zero = tm.constant(s, (0, 0))
    # xi1=i/2, xi2=1/2, radii 1/4. At i*3/4, 3/4 the product has modulus 9/16.
    unit = cover._ONE
    bounds = cover._bound([uv, zero, uv], [(0, unit // 2), (unit // 2, 0)], unit // 4)
    assert all(F(11, 16) <= x < F(11, 16) + F(1, 10**8) for x in bounds)


def test_return_window_cannot_include_the_start():
    with pytest.raises(ValueError, match="window"):
        tm._next_check([], F(1), F(1))


def test_reset_refuses_to_forget_existing_eta_dependence():
    s = tm.shape(2, 1)
    c = [0] * s.size
    c[s.place[1, 0, 1]] = tm.ONE
    with pytest.raises(ValueError, match="eta"):
        tm.absorb([tm.Model(s, tuple(c), 0)] * 4)


def test_b2_distances_and_nearby_mirror_starts():
    expected = F(121, 280), F(242, 35)
    assert distance_bounds(1, 0, F(11, 10), F(1, 2)) == expected
    assert distance_bounds(1, F(1, 10**26), F(-11, 10), F(-1, 2)) == expected
    assert distance_bounds(1, 0, F(11, 10), F(1, 2) + F(1, 10**50)) == expected
    assert distance_bounds(1, 0, F(11, 10), F(1, 2) + F(1, 10**46)) is None
    assert distance_bounds(1, 0, 0, 0) is None
    with pytest.raises(TypeError):
        distance_bounds(1, 0, 1.1, F(1, 2))


def test_distinct_rational_points_on_the_energy_ellipse():
    for t in [-10, -11, -12, -13]:
        shift = -(F(51, 25) + F(22, 105) * t) / (1 + F(4, 21) * t * t)
        w, u = F(121, 50) + shift, F(11, 20) + t * shift
        assert w * w - F(14, 5) * w + F(4, 21) * u * u == barrier.fence.ENERGY
        assert distance_bounds(1 / (2 * w), 0, w, 2 * u) == (F(5, 56), F(10, 7))


def test_either_direction_to_the_section():
    # Keep H and W fixed by moving on dw² + (4/21) U² = (4/21) (11/20)².
    for t in [F(-1, 1000), F(1, 1000)]:
        dw = -F(22, 105) * t / (1 + F(4, 21) * t * t)
        u = F(11, 20) + t * dw
        rate = -F(10, 11) * dw
        assert distance_bounds(1, 0, F(11, 10), F(10, 11) * u, gap_rate=rate) == (
            F(121, 280),
            F(242, 35),
        )
        assert distance_bounds(1, 0, F(11, 10), F(1, 2), gap_rate=rate) is None
