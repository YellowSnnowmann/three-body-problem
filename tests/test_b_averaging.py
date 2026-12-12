"""Finite checks of note 52's budgets. The input norm estimates are hand joins."""

import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

from b_averaging import budget  # noqa: E402


def test_averaging_identities():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_averaging.chem.py"],
        cwd=HERE,
        check=True,
    )


def test_budget_by_iteration():
    # Artificial analytic norm bounds, in the two scalings of the lemma.
    eps, m, k = F(1, 16), 2, 3
    for b, d in [(eps**3, eps**6), (0, eps**3)]:
        result = budget(slow=b, perturbation=d, averaging=m, flow=k)
        steps = result.extra_steps
        assert steps >= 2
        delta = F(1, 2 * steps)
        assert result.contraction_cost / delta <= F(1, 2)
        assert result.contraction_cost * (2 * steps + 2) > F(1, 2)
        r, z = d, 0
        for j in range(steps + 1):
            width = delta if j else F(1, 2)
            after = k * m * r / width * (b + z + r + (1 + m) * r)
            z += m * r
            assert after <= r / 2
            assert after <= 2 * result.contraction_cost * d / 2**j
            # Use the coarser geometric recurrence to keep rational sizes small.
            r = min(d / 2 ** (j + 1), 2 * result.contraction_cost * d / 2**j)
        assert z <= result.displacement
        assert z - m * d <= result.mean_error
        assert r == result.defect(steps + 1)


def test_extremely_long_iteration_does_not_expand_the_denominator():
    val = budget(slow=0, perturbation=F(1, 10**50), averaging=1, flow=1)
    assert val.extra_steps == 10**50 // 20
    assert val.defect(128) * 2**128 == val.defect(0)
    with pytest.raises(ValueError):
        val.defect(-1)


def test_budget_rejects_unusable_bounds():
    with pytest.raises(ValueError, match="width"):
        budget(slow=1, perturbation=1, averaging=1, flow=1)
    with pytest.raises(TypeError):
        budget(slow=0.0, perturbation=F(1, 10**12), averaging=2, flow=4)
