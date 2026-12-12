"""Finite checks for note 50. The interval-to-motion implications are hand joins."""

import json
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_inner_phase as inner  # noqa: E402
import b_transit_sample as sample  # noqa: E402
from b_transit import PI, Iv  # noqa: E402


def test_phase_identities():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_inner_phase.chem.py"],
        cwd=HERE,
        check=True,
    )


@pytest.mark.parametrize(
    ("x", "z", "eighths"), [(1, 1, 1), (0, 1, 2), (-1, 1, 3), (-1, 0, 4), (-1, -1, -3), (1, -1, -1)]
)
def test_principal_argument(x, z, eighths):
    arg = inner._principal(Iv(x), Iv(z))
    exact = PI * F(eighths, 4)
    assert arg.lo <= exact.hi and exact.lo <= arg.hi
    assert arg.hi - arg.lo < F(1, 10**12)


def test_principal_handles_zero_and_rejects_branch_cut():
    narrow = Iv(-F(1, 10**6), F(1, 10**6))
    arg = inner._principal(Iv(1), narrow)
    assert -F(1, 10**5) < arg.lo < 0 < arg.hi < F(1, 10**5)
    with pytest.raises(ArithmeticError, match="branch"):
        inner._principal(Iv(-1), narrow)
    with pytest.raises(ArithmeticError, match="eccentricity"):
        inner._principal(narrow, narrow)


def test_phase_costs_for_all_boxes():
    # Floor of initial turns x 1000, lower bound for eccentricity x 1000,
    # upper bound for phase error radius x 10^6.
    expected = {
        (380, 20480): (205, 723, 84),
        (554, 20032): (-216, 630, 720),
        (554, 28672): (-434, 649, 79),
        (1181, 20480): (-94, 741, 97),
        (1625, 20480): (388, 762, 92),
        (1867, 20480): (69, 887, 335),
        (1922, 20480): (31, 867, 121),
        (1965, 20480): (79, 550, 676),
    }
    for record in json.loads(sample.DATA.read_text()):
        result = inner.phase(record)
        anomaly, ecc, error = expected.pop((record["number"], record["steps"]))
        assert anomaly <= 1000 * result.initial.lo <= 1000 * result.initial.hi < anomaly + 1
        assert result.ecc_min >= F(ecc, 1000)
        assert 0 < result.radius <= F(error, 10**6)
        assert result.turns.lo <= result.initial.lo + result.drift.lo - result.radius
        assert result.turns.hi >= result.initial.hi + result.drift.hi + result.radius
        width = result.turns.hi - result.turns.lo
        assert width - (result.drift.hi - result.drift.lo) < F(15, 10**4)
    assert not expected


def test_time_and_binding_must_be_compatible_with_the_trip():
    record = json.loads(sample.DATA.read_text())[0]
    trip = sample.verify(record)
    with pytest.raises(ValueError):
        inner.phase(record, elapsed=Iv(1))
    with pytest.raises(ValueError):
        inner.phase(record, peak_binding=Iv(-1))
    coarse = inner.phase(record, trip.elapsed, Iv(0, 1))
    default = inner.phase(record)
    assert (coarse.turns.lo, coarse.turns.hi) == (default.turns.lo, default.turns.hi)
