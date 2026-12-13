"""Run the scalar high-binding identities for note 79."""

import subprocess
import sys
from pathlib import Path


def test_high_binding_scalar_certificates():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--evidence",
            "b_high_binding.chem.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "4 theorems" in result.stdout
    assert "theorem 'the_binding_deficit_factors'" in result.stdout
    assert "theorem 'the_binding_speed_increase'" in result.stdout
    assert "theorem 'the_derivative_surrogate'" in result.stdout
    assert "theorem 'the_spin_normalization_bound'" in result.stdout
