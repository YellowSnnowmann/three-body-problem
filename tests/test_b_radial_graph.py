"""Checks for the unequal-mass exterior shots and the scalar proof files."""

import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_shot_orbit as orbit  # noqa: E402


def test_scalar_proofs():
    programs = [
        f"b_{name}.chem.py"
        for name in ("parabolic_clock", "cone", "low_spin", "radial_graph", "shot_bounds")
    ]
    check = subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "--sorries", *programs],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=True,
    )
    for name in programs:
        assert f"{name}: ok" in check.stdout, check.stdout


def test_an_actual_bracket_tightens_on_both_sides():
    for S in (100, 10**16):
        low, high = orbit.analytic_bracket(S, bits=256)
        left, right = orbit.narrow(S, 1, bits=256)
        assert low < left < right < high
        assert orbit.shot(S, left, 0) == "return"
        assert orbit.shot(S, right, 0) == "escape"


def test_unresolved_physical_shot_takes_an_enclosed_step(monkeypatch):
    solver = orbit._solver()
    advance = solver._settled._advance
    steps = []

    def watch(*args):
        run, hit = advance(*args)
        steps.append(run.passed * run.time.value)
        return run, hit

    monkeypatch.setattr(solver._settled, "_advance", watch)
    assert orbit.shot(100, Fraction(34641, 100000), 2) is None
    assert len(steps) == 2
    assert 0 < steps[0] <= 1 and 0 < steps[1] - steps[0] <= 1


def test_radial_test_is_strict_and_uses_the_centre_of_the_pair():
    def body(x, v):
        def exact(y):
            return SimpleNamespace(least=Fraction(y), most=Fraction(y))

        return SimpleNamespace(place=[exact(x)], velocity=[exact(v)])

    # Barycentre at 1 and comoving speed 1. R=150, so the two
    # thresholds on outward speed are exactly 1/5 and 2/5.
    def decision(w):
        return orbit._radial_test([body(-2, -2), body(2, 2), body(151, 1 + w)])

    assert decision(Fraction(1, 6)) == "return"
    assert decision(Fraction(1, 5)) == "advance"
    assert decision(Fraction(2, 5)) == "advance"
    assert decision(Fraction(1, 2)) == "escape"
    assert decision(-1) is None


def test_out_of_domain_shots_are_refused():
    with pytest.raises(TypeError):
        orbit.shot(100, 0.35, 1)
    with pytest.raises(ValueError):
        orbit.shot(100, 1, 1)


def test_signed_integer_decides_the_first_trip_on_the_grid():
    # The pair of adjacent rational speeds straddles sqrt(12/S).
    S = 10**8
    q = S // 27
    for p in (1283, 1284):
        speed = Fraction(p, q)
        expected = "return" if S * p**2 < 12 * q**2 else "escape"
        assert orbit.shot(S, speed, 0) == expected
