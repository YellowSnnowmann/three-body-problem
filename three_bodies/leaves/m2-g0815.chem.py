"""Leaf m2-g0815: micro-obligation g0815 (row O2-M09 of m1-extract-o2), lambda > 1.

The obligation is the single finite implication

    lam = 3*mu/4,  mu > 4/3   =>   lam > 1,

the threshold of r18 of O2: a contraction ratio mu above 4/3 gives the geometric growth factor
lam = 3*mu/4 above 1.  It is row O2-M09 of the eligible-obligation table in
`m1-extract-o2.md` (case r18-arithmetic), and it is the same step already checked by
`mu_above_four_thirds_gives_lambda_above_one` in
`b4-o-oscillatory-a5-peak-divergence.chem.py`.  This leaf isolates that one obligation with
exactly its own two antecedents and nothing else.

Proof, one step.  `lam - 1 = (3/4)*(mu - 4/3)` by `lam = 3*mu/4`; and `mu - 4/3 > 0`, while
`3/4 > 0`, so their product is positive.  Hence `lam > 1`.  The equality is the substitution of
`lam`; the sign is the product of two positives.  No case split is needed: the implication holds
for every exact number `mu`, and the conclusion is strict whenever `mu > 4/3`.

No join is made by reading, no source is cited, no float is used, and there is no `sorry`.  The
program proves every case of the implication with chemlean's own search: an unknown is a number
nobody has chosen, so what is shown of it holds for all.
"""

from chemlean import *

lam, mu = unknown("lam"), unknown("mu")


@theorem
def mu_above_four_thirds_gives_lambda_above_one():
    """lam = 3 mu / 4 and mu > 4 / 3 give lam > 1.

    The antecedents are exactly the micro-implication's: the defining relation of lam and the
    strict lower bound on mu.  The conclusion is exactly lam > 1.  In the prover's certificate
    terms, lam - 1 = (3/4)(mu - 4/3), a product of 3/4 > 0 and mu - 4/3 > 0.
    """
    with given(lam == 3 * mu / 4, mu > 4 / 3):
        return show(lam > 1)
