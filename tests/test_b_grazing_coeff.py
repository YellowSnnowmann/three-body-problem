"""Run the scalar identities supporting the hand joins in note 87."""

import subprocess
import sys
from pathlib import Path


def test_grazing_scalar_certificates():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--evidence",
            "b_grazing.chem.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "6 theorems" in result.stdout
    assert "theorem 'binary_spin_difference_factors'" in result.stdout
    assert "theorem 'kepler_mean_moment_difference'" in result.stdout
    assert "theorem 'rotating_planar_product_derivative'" in result.stdout
    assert "theorem 'outer_specific_spin_square'" in result.stdout
    assert "theorem 'return_moment_i0_at_double_speed'" in result.stdout
    assert "theorem 'return_moment_i1_at_double_speed'" in result.stdout
