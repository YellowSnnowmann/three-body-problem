"""Run the scalar polynomial identities used by note 72."""

import subprocess
import sys
from pathlib import Path


def test_euler_jet_scalar_certificates():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--evidence",
            "b_euler_jet.chem.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "4 theorems" in result.stdout
