"""Run the scalar identities that support the hand argument in note 84."""

import subprocess
import sys
from pathlib import Path


def test_tilt_scalar_certificates():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--evidence",
            "b_tilt.chem.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "3 theorems" in result.stdout
    assert "theorem 'laplace_sine_squared_identity'" in result.stdout
    assert "theorem 'weighted_three_point_variance'" in result.stdout
    assert "theorem 'kepler_eccentricity_comparison'" in result.stdout
