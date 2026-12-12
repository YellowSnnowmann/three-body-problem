"""The general theorem rests on one step that is not shown, the open one, and on nothing else."""

import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "three_bodies"


def test_the_general_theorem_rests_only_on_the_open_step():
    run = subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "--sorries", "general_theorem.chem.py"],
        cwd=FOLDER,
        capture_output=True,
        text=True,
        check=False,
    )
    steps = [line for line in run.stdout.splitlines() if "theorem '" in line]
    assert "resting 1 on sorry" in run.stdout, run.stdout + run.stderr
    assert len(steps) == 1 and "what_is_left_is_open" in steps[0], run.stdout
