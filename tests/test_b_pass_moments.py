"""Run the scalar checks for the retrograde shooting proof."""

import subprocess
import sys
from pathlib import Path


def test_passage_estimates():
    subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "b_pass_moments.chem.py",
            "b_pass_bounds.chem.py",
        ],
        cwd=Path(__file__).resolve().parents[1] / "three_bodies",
        check=True,
    )
