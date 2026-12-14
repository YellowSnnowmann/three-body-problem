"""Leaf m1-f-f2-04: a step that is passed never came within 1003/1000 d.

Serves child F2 (hit or positive-speed escape) under F, extraction
`m1-extract-f.md` row F2-04, and supplies exactly the step
`a_step_that_is_passed_never_came_within_1003_thousandths` (the ORDER route) to
`fact_the_pair_returns.chem.py`.

The obligation. For d > 0, root > 0, (255/256) root >= d, root <= held,
r >= held - u and u <= d/2000, show r > (1003/1000) d. The single proof step is:
  held >= root >= (256/255) d, so r >= (256/255 - 1/2000) d > (1003/1000) d.

Sources read: none needed. This is one elementary order implication; no paper,
leaf or code join is used, and nothing rests on an outside source. The names
`root`, `held`, `r`, `u` stand for the solver's `root`, `|p|`, the true length
`r`, and the solver error `u`, as in `fact_the_pair_returns.chem.py`, but this
program uses them only as the exact scalar antecedents below.

JOINS BY READING: none. Every antecedent is written out in the `given` block and
is exactly a hypothesis of the micro-implication; the conclusion is not among
them.
"""

from chemlean import *

_d = unknown("d", "m", above=0)
_root = unknown("root", "m", above=0)
_held = unknown("held", "m", above=0)
_r = unknown("r", "m")
_u = unknown("u", "m")


@theorem
def a_step_that_is_passed_never_came_within_1003_thousandths():
    """If a passed step has solver error at most d / 2000, then r > 1.003 d.

    Hypotheses (exact antecedents): d > 0, root > 0, (255/256) root >= d,
    root <= held, r >= held - u, u <= d / 2000.
    Conclusion: r > (1003/1000) d.
    """
    with given(
        _d > 0,
        _root > 0,
        exact("255/256") * _root >= _d,
        _root <= _held,
        _r >= _held - _u,
        _u <= _d / exact("2000"),
    ):
        return show(_r > exact("1003/1000") * _d)
