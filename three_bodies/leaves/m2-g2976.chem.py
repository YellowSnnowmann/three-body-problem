"""Micro-obligation g2976 (consumer S2X-11 of child s2-transversal-exit-section).

Exact hypotheses: reals a, b, x with a != 0 and a x + b = 0.
Exact conclusion: x = -b / a.
Single step: add -b to both sides, then divide by the nonzero a.
"""

from chemlean import *

a, b, x = (unknown(s) for s in ("a", "b", "x"))


@theorem
def g2976_solution_of_the_linear_equation():
    with given(a != 0, a * x + b == 0):
        return show(a * x == -b) and show(x == -b / a)
