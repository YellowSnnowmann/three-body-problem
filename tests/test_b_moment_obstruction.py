"""Finite checks for note 60. The valuation descent and dynamics are hand joins."""

import subprocess
import sys
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path


def test_two_moment_identities():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_moment_obstruction.chem.py"],
        cwd=here,
        check=True,
    )


def test_obstruction_modulo_eight():
    # A homogenized square has residue 0, 1 or 4.
    for p, q in product(range(8), repeat=2):
        if p % 2 or q % 2:
            value = 5 * (230 * p**4 + 45 * p**2 * q**2 + 3 * q**4)
            assert value % 8 not in {0, 1, 4}


def test_zero_mean_primitive_in_pericentre_axes():
    # Integrate a polynomial as a Laurent series in exp(i eta).
    # For the coefficient of x*z in P only even sine powers contribute.
    def mean(i, j):
        if i % 2 or j % 2:
            return F(0)
        return F(
            sum(
                (-1) ** (j // 2 + k) * comb(j, k) * comb(i, (i + j) // 2 - k)
                for k in range(j + 1)
                if 0 <= (i + j) // 2 - k <= i
            ),
            2 ** (i + j),
        )

    assert mean(2, 2) == F(1, 8)
    assert mean(4, 0) == F(3, 8)
    # With u=cos eta, v=sin eta, differentiate P in e at zero.
    # -XZ/2 is independent of e, and the e³ term has no x*z.
    # The only contribution to the mean is from the density times
    # the linear term. Odd sine powers kill both diagonal coefficients.
    first = 2 * mean(2, 0)
    third = (-2 * mean(2, 2) + 2 * (mean(4, 0) - mean(2, 2)) + 4 * mean(2, 2)) / 3
    assert -(first + third) == F(-5, 4)
