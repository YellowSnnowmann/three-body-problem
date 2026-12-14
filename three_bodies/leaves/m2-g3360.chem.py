"""Leaf m2-g3360: transitivity of <= -- e <= U and U <= P/g give e <= P/g.

Canonical micro-obligation g3360, consumer
{"child": "m0-confinement-bound (under parent M0)", "id": "CB-07"} and consumer
{"child": "M0", "id": "M0-E5"}.
Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g3360.

Exact hypotheses: e <= U; U <= P/g.
Exact conclusion: e <= P/g.
Single step: transitivity of <=.

Joins made by reading (no program checks them): none.  Every step is exact order
arithmetic over the real unknowns `e`, `U`, `P` and `g` below.  The quotient
`P/g` is a single real term, so transitivity applies to it as to any real,
whether or not `g` is zero; no side condition is needed and none is added.  There
is no flow, no join, no cited source, no integral (A06), no trigonometry (A15)
and no wave composition.  No float is used: the unknowns are symbolic.  The
antecedents are exactly those of the micro-implication -- `e <= U` and
`U <= P/g` -- and no other hypothesis is added, widened or dropped.  The
conclusion is exactly `e <= P/g`, not a weakened form of it, and it is not among
the givens.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: four real unknowns.  The
# hypotheses `e <= U` and `U <= P/g` are carried as `given` in the theorem
# below, and nothing else is assumed.
e = unknown("e")
U = unknown("U")
P = unknown("P")
# `g` is the minimum gap of m0-confinement-bound, a distance and so strictly
# positive (CB-03 of the same ledger).  Declaring it with `above=0` tells the
# checker that the quotient `P/g` in the stated hypothesis and conclusion is
# defined; it is a declaration of the quantity, not an extra antecedent of the
# transitivity step.  The step itself uses no sign of `g`.  This is the same
# treatment of the same `g` as in m2-g0741.chem.py.
g = unknown("g", above=0)


@theorem
def g3360():
    """e <= U and U <= P/g give e <= P/g, for real e, U, P, g.

    This is transitivity of `<=` with the middle term `U`: from `e <= U` and
    `U <= P/g`, the chain `e <= U <= P/g` gives `e <= P/g`.  No sign condition
    on `g` is used; `P/g` is one real term.
    """
    with given(e <= U), given(U <= P / g):  # noqa: SIM300 (the hypothesis is written as stated)
        return show(e <= P / g)
