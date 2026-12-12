"""Check bracket arithmetic with synthetic monotone functions, independently of the ODE."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_threshold as threshold


@pytest.mark.parametrize("increasing", [True, False])
@pytest.mark.parametrize("root", [F(1, 2), F(5, 17), F(3, 1009)])
def test_both_orientation_and_uncertainty(increasing, root):
    section = F(57, 2)
    mu = F(1, 11)
    calls = []

    def observe(request):
        calls.append(request)
        radius = request.cutoff
        assert radius > section
        assert request.tolerance * radius**3 >= 10000
        assert radius - 1 <= section or request.tolerance * (radius - 1) ** 3 < 10000
        true_value = mu * (request.parameter - root) * (1 if increasing else -1)
        # Exercise both sources of error, including equality at the decision boundary.
        return true_value + (-1) ** len(calls) * (request.tolerance + F(10000, radius**3))

    result = threshold.isolate(
        0, 1, 256, section=section, lower_slope=mu, increasing=increasing, observe=observe
    )
    assert len(calls) == 16
    assert result.left < root < result.right
    assert result.right - result.left == F(1, 256**2)
    assert result.candidate == (root if root.denominator <= 256 else None)


def test_inexact_observation_rejected():
    with pytest.raises(TypeError, match="observed binding"):
        threshold.isolate(
            0, 1, 3, section=20, lower_slope=1, increasing=True, observe=lambda _: 0.0
        )
