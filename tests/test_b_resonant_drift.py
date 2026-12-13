"""Checks for note 55. The geometric and analytic estimates are by hand."""

import subprocess
import sys
from pathlib import Path


def test_resonant_drift_identities():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_resonant_drift.chem.py"],
        cwd=here,
        check=True,
    )
