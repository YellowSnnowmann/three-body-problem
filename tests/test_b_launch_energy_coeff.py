"""Run the scalar energy-coordinate identities for note 77."""

import subprocess
import sys
from pathlib import Path


def test_launch_energy_scalar_certificates():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "totum"),
            "--evidence",
            "b_launch_energy.totum.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "3 theorems" in result.stdout
