"""Run the rotating chart identities for note 67."""

import subprocess
import sys
from pathlib import Path


def test_euler_graph_certificates():
    here = Path(__file__).resolve().parents[1] / "three_bodies"
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "--evidence",
            "b_euler_graph.chem.py",
        ],
        cwd=here,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "2 theorems" in result.stdout
