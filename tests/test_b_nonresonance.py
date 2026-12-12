"""Checks of note 57. Analytic bounds and their input hypotheses are by hand."""

import subprocess
import sys
from pathlib import Path


def test_nonresonance_identities():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_nonresonance.chem.py"],
        cwd=here,
        check=True,
    )
