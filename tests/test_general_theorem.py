"""The general theorem waits only on the open step, and that step's gaps all sit in tree leaves."""

import ast
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "three_bodies"
TREE = FOLDER / "tree"


def test_the_general_theorem_rests_only_on_the_open_step():
    run = subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "--sorries", "general_theorem.chem.py"],
        cwd=FOLDER,
        capture_output=True,
        text=True,
        check=False,
    )
    out = run.stdout + run.stderr
    assert "resting 1 on sorry" in run.stdout, out
    places = re.findall(r"^  (\S+):\d+: theorem '(\w+)'$", run.stdout, flags=re.MULTILINE)
    waiting = re.findall(r"^    waiting for it: (.*)$", run.stdout, flags=re.MULTILINE)
    assert places, out
    assert set(waiting) == {"theorem 'what_is_left_is_open'"}, out
    for file, claim in places:
        where = Path(file).resolve()
        assert where.is_relative_to(TREE) or where.is_relative_to(FOLDER / "leaves"), (file, claim)
        assert not claim.startswith("node_"), (file, claim)


def test_no_node_of_the_tree_holds_a_sorry():
    nodes = 0
    for path in TREE.glob("node_*.chem.py"):
        for function in ast.parse(path.read_text(encoding="utf-8")).body:
            if not isinstance(function, ast.FunctionDef):
                continue
            calls = [c.func for c in ast.walk(function) if isinstance(c, ast.Call)]
            named = {c.id for c in calls if isinstance(c, ast.Name)}
            if function.name.startswith("node_"):
                nodes += 1
                assert "sorry" not in named, (path.name, function.name)
            else:
                assert function.name.startswith("leaf_"), (path.name, function.name)
    assert nodes > 40
