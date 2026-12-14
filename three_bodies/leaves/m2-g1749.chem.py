"""Leaf m2-g1749: from Ep - E == U - T and U > T, conclude Ep - E > 0.

Canonical micro-obligation g1749, consumer
{"child": "s2-switch-certificate-carry (under parent S2)", "id": "S2C-11"}.
Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g1749.

Exact hypotheses: Ep - E == U - T; U > T.
Exact conclusion: Ep - E > 0.
Single step: substitute Ep - E = U - T; U - T > 0.

Joins made by reading (no program checks them): none.  The whole claim is one substitution
of an equality followed by a strict order comparison over the four real unknowns `Ep`, `E`,
`U` and `T`.  The equality `Ep - E == U - T` is the only equality hypothesis beyond
`U > T`, and substituting it into the conclusion leaves exactly the given `U - T > 0`.
There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no
wave composition.  No float is used.  The antecedents are exactly those of the
micro-implication: `Ep - E == U - T` and `U > T`, with no `given` added and no case
dropped.  The desired conclusion `Ep - E > 0` is not among the givens; the givens are the
equality and the strict order on `U - T`, not the conclusion itself.
"""

from chemlean import *

Ep = unknown("Ep")
E = unknown("E")
U = unknown("U")
T = unknown("T")


@theorem
def g1749():
    """Ep - E == U - T and U > T give Ep - E > 0, for real Ep, E, U, T.

    Substitute the given equality Ep - E = U - T for the left side of the conclusion.
    What is left is U - T > 0, which is the second given.
    """
    with given(Ep - E == U - T), given(U > T):
        return show(Ep - E > 0)
