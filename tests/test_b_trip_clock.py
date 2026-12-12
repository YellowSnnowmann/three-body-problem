"""Rational checks for note 49. The analytic bounds and solver joins are by hand."""

import json
import subprocess
import sys
from dataclasses import replace
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_transit_sample as sample  # noqa: E402
import b_trip_clock as clock  # noqa: E402
from b_trip_clock import Iv  # noqa: E402


def test_clock_identities():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_trip_clock.chem.py"],
        cwd=HERE,
        check=True,
    )


def test_pericentre_frame_and_moments():
    # Ellipse with a=1, e=3/5 and transverse semiaxis 4/5.
    frame = clock._frame([Iv(F(2, 5)), Iv(0)], [Iv(0), Iv(2)], F(1))
    d, v = [Iv(1), Iv(0)], [Iv(0), Iv(1)]
    for skew in (0, F(1, 3), F(-1, 3)):
        bound = clock._mean(frame, d, Iv(5), skew)
        expected = F(53, 50 * 125) - skew * F(261, 200 * 625)
        assert bound.lo <= expected <= bound.hi
        assert bound.hi - bound.lo < F(1, 10**12)
    for vel, primitive in [(v, F(411, 250)), (d, 0)]:
        bound = clock._launch_boundary(frame, d, vel, Iv(5), F(1))
        assert bound.lo <= primitive / F(625) <= bound.hi
        assert bound.hi - bound.lo < F(1, 10**12)


def test_all_trip_clocks():
    expected = {
        (380, 20480): ((13980560, 13980589), (5615621, 5615633), (5615, 5616, -1)),
        (554, 20032): ((383437, 383598), (41515, 41535), (42, 42, -1)),
        (554, 28672): ((1045256069, 1045256340), (115733128, 115733159), (115734, 115733, 1)),
        (1181, 20480): ((69508512, 69508768), (15391698, 15391756), (15392, 15392, -1)),
        (1625, 20480): ((3901402, 3901406), (4314020, 4314026), (4314, 4314, 1)),
        (1867, 20480): ((2084669, 2084700), (1745072, 1745098), (1745, 1745, 1)),
        (1922, 20480): ((52974679, 52974934), (7466620, 7466657), (7466, 7467, -1)),
        (1965, 20480): ((2338719, 2338745), (1246317, 1246333), (1246, 1246, 1)),
    }
    for record in json.loads(sample.DATA.read_text()):
        val = clock.clock(record)
        time, turns, counts = expected.pop((record["number"], record["steps"]))
        assert clock._bounds(val.elapsed, 1000) == time
        assert clock._bounds(val.phase.turns, 1000) == turns
        assert val.phase.turns.hi - val.phase.turns.lo < F(1, 16)
        assert val.counts() == counts
    assert not expected


def test_reject_ambiguous_extrema():
    val = clock.clock(json.loads(sample.DATA.read_text())[0])
    for interval in (Iv(1), Iv(F(1, 3), F(2, 3)), Iv(F(-1, 4), 0)):
        with pytest.raises(ArithmeticError, match="extremum"):
            replace(val, phase=replace(val.phase, turns=interval)).counts()
