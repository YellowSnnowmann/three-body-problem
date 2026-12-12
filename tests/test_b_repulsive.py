"""Finite checks for notes 46 to 48. The error proof and joins to scattering are by hand."""

import subprocess
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402
import b_past  # noqa: E402
import b_repulsive as rep  # noqa: E402


@pytest.mark.parametrize(
    "program", ["b_repulsive_bounds.chem.py", "b_scattering.chem.py", "b_survivor_volume.chem.py"]
)
def test_scalar_bounds(program):
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), program],
        cwd=HERE,
        check=True,
    )


def test_products_keep_every_high_term():
    n = 4
    a = list(range(1, n + 4))
    for b in (a, [4, 7, 3, 1, 9]):
        assert rep._tail(a, b, n) == sum(
            x * y for i, x in enumerate(a) for j, y in enumerate(b) if i + j > n
        )


def test_known_repulsive_radial_limit():
    # Three equal masses of 1/3 start at -1,0,1 at rest. Each outer
    # radius satisfies r'' = 5/(12r²) and tends to speed sqrt(5/6).
    u = rep.UNIT
    state = rep._State(((-u, 0), (2 * u, 0), (-u, 0)), ((0, 0),) * 3, 0, 0)
    assert rep._infinity(state) is None
    for _ in range(40):
        state = rep._step(state, (F(1, 3),) * 3, 22, rep._size(state), (1, 1, 1))
    err = rep._infinity(state)
    assert err is not None and 10 * err < u
    for (x, y), factor in zip(state.v, (-1, 2, -1), strict=True):
        assert y == 0 and x * factor > 0 and abs(x) > err
        assert (abs(x) - err) ** 2 < F(5, 6) * (factor * u) ** 2 < (abs(x) + err) ** 2
    assert not rep._good(state.v, err, None)


def test_angular_momentum_and_shape_checks():
    v = ((3, 0, 0), (0, 4, 0), (-3, -4, 0))
    scaled = tuple(tuple(10 * x for x in a) for a in v)
    assert rep._good(scaled, 1, (1, 1, 0))
    assert not rep._good(scaled, 1, (0, 0, 1))
    assert not rep._good(scaled, 5, None)
    assert not rep._good(((1, 0), (0, 1), (-1, -1)), 0, None)
    assert not rep._good(((1, 0), (2, 0), (-3, 0)), 0, None)


def test_input_restrictions_and_budget():
    rows = any_start_map.draw("litmas", 1694)
    assert rep.certify(rows, steps=1) is None
    m, p, v = rows[0]
    with pytest.raises(TypeError):
        rep.certify([(m, list(map(float, p)), v), *rows[1:]])
    with pytest.raises(ValueError, match="collision"):
        rep.certify([(m, rows[1][1], v), *rows[1:]])
    with pytest.raises(ValueError, match="dependent"):
        rep.certify([(F(1, 3), x, (0, 0)) for x in ((0, 0), (1, 1), (0, 2))])


def test_all_195_signed_motions_scatter():
    result = rep.audit()
    assert Counter(b.signs for b in result.values()) == {(1, 1, 1): 194, (1, 1, -1): 1}
    assert result[1694].signs == (1, 1, -1)
    assert Counter(len(b.centres[0]) for b in result.values()) == {2: 30, 3: 165}
    assert max((b.steps, n) for n, b in result.items()) == (104, 1798)


def test_past_escape_before_the_return_on_1181():
    elapsed, bounds = b_past.incoming()
    assert 6378 < 1000 * elapsed < 6379
    assert bounds.leaver == 1
    assert 1000 * bounds.speed > 534
    assert 1000 * bounds.pair_min > 241
    assert 1000 * bounds.far_min > 2825


def test_step_must_resolve_the_time_and_clear_the_floor():
    u = rep.UNIT
    state = rep._State(((-u, 0), (2 * u, 0), (-u, 0)), ((0, 0),) * 3, 0, 0)
    masses, signs = (F(1, 3),) * 3, (-1, -1, -1)
    with pytest.raises(ArithmeticError, match="resolution"):
        rep._step(state, masses, 22, F(0), signs)
    with pytest.raises(ArithmeticError, match="distance floor"):
        rep._step(state, masses, 22, rep._size(state), signs, floor=1)
