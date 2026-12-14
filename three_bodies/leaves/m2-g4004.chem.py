"""Micro-obligation g4004, ledger row H71-E03 for consumer child H71 ("Exclude a last outward
leg with no return", the launch-side size in (3)) under H7.

The exact claim, from m1-extract-h71.md row H71-E03 and from shard-1.json at gid g4004:

    H: h > 0;  -h <= t_launch;  t_launch <= 5*h.
    C: -5*h <= t_launch <= 5*h.
    Step: from E02, t_launch >= -h > -5*h; combine with the given upper bound.

The antecedents are exactly the three order statements above over the two real unknowns
`t_launch` and `h`, carried as the three `given` claims on the theorem.  Nothing else is
assumed: no `chi`, no arc quantity, no launch-map data.

The single step is order arithmetic.  `h > 0` multiplied by `-5` reverses the order and gives
`-5*h < -h`; with `-h <= t_launch` this chains to `-5*h < t_launch`, hence `-5*h <= t_launch`.
The upper bound `t_launch <= 5*h` is the given third hypothesis, carried across unchanged.  The
desired conclusion is not hidden in the givens: the lower bound `-5*h <= t_launch` is not a
`given` claim.  (The upper half of the conclusion is the given upper bound, as the
micro-implication states it; it is not new work and is not weakened or strengthened.)

JOINS MADE BY READING: none.  The single step is the existing chemlean order arithmetic carried
out by `show`; no hand join, no `sorry`, no cited source, no integral (A06), no trigonometry
(A15), no wave-integral composition, and no float run.  The conclusion is proved for every real
`t_launch` and `h` meeting the three hypotheses; no case is taken by hand and none is dropped.
"""

from chemlean import *

t_launch = unknown("t_launch")
h = unknown("h")


@theorem
def g4004():
    """From h > 0, -h <= t_launch and t_launch <= 5*h, conclude -5*h <= t_launch <= 5*h.

    Multiply `h > 0` by `-5`: the order reverses, giving `-5*h < -h`.  Chain with the given
    lower bound `-h <= t_launch` to get `-5*h < t_launch`, hence `-5*h <= t_launch`.  The upper
    bound `t_launch <= 5*h` is the given third hypothesis.  Both conjuncts are shown for every
    real `t_launch` and `h` meeting the three hypotheses; no case is dropped.
    """
    with given(h > 0, -h <= t_launch, t_launch <= 5 * h):
        return show(-5 * h <= t_launch) and show(t_launch <= 5 * h)


@main
def run():
    print("m2-g4004: h>0, -h<=t_launch, t_launch<=5h")
    print("give -5h <= t_launch <= 5h; checked for every real t_launch and h.")
