"""Micro-obligation g3721 for m0-confinement-bound (CB-08) and M0 (M0-E6).

Both consumers state the same single step, one in the child's ledger and one in M0's:

    e <= P/g;  g > 0   gives   g e <= P.

Exact hypotheses, and only these: e <= P/g and g > 0. Exact conclusion: g e <= P.
Single step as written in the ledger: multiply by g > 0: g e <= g(P/g) = P.

The hypotheses are written with `g > 0` first because chemlean reads `P / g` while it parses
the block and needs the divisor's positivity in hand first: `with given(g > 0), given(e <= P / g)`
enters the two contexts in that order. The order of hypotheses carries no meaning. The
antecedents are exactly those of the micro-implication, and the conclusion `g e <= P` is not
among them.

Joins made by reading: none. The claim is one order step over the reals, with one exact
quotient identity g * (P/g) = P used at g > 0. There is no flow, no join, no cited source, no
integral (A06), no trigonometry (A15) and no wave-integral composition. No float run is used;
every quantity is a symbolic real.
"""

from chemlean import *

e = unknown("e")
P = unknown("P")
g = unknown("g")


@theorem
def the_quotient_times_its_divisor_is_the_dividend():
    """With g > 0: g * (P / g) = P.

    This is the identity the ledger's step `g e <= g(P/g) = P` uses. It rests only on `g > 0`,
    which is what makes the quotient defined.
    """
    with given(g > 0):
        return show(g * (P / g) == P)


@theorem
def g3721():
    """The micro-implication exactly: e <= P/g and g > 0 give g e <= P.

    Multiply `e <= P/g` by `g > 0`: `g e <= g(P/g) = P`. The upper bound `e <= P/g` is the only
    operative antecedent; `g > 0` is carried because it is the second hypothesis, and it is also
    what makes `P/g` defined. Nothing is weakened and no case is dropped.
    """
    with given(g > 0), given(e <= P / g):
        return show(g * e <= P)
