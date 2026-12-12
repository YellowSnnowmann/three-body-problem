"""Run the scalar identities used by note 70."""

import subprocess
import sys
from pathlib import Path


def test_euler_coefficient_certificates():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--evidence",
            "b_euler_coeff.chem.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "4 theorems" in result.stdout
