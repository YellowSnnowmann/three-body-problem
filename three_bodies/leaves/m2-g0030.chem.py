"""Leaf m2-g0030: from S <= e - einf and einf > 0, conclude e - S > 0.

Canonical micro-obligation g0030, consumer
{"child": "s2-switch-certificate-carry (under parent S2)", "id": "S2C-18"}.
Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g0030.

Exact hypotheses: S <= e - einf; einf > 0.
Exact conclusion: e - S > 0.
Single step: e - S >= einf > 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic over the real unknowns `S`, `e` and `einf`.  The order step `S <= e - einf`
is the only hypothesis beyond `einf > 0`, and it rearranges to `einf <= e - S`.  There is
no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition.  The summability of the loss (D-SUM), the multiplicative product (D-MULT)
and note 93 (D-N93) are dropped pieces of the parent ledger, not steps of this row.  No
float is used.  The antecedents are exactly those of the micro-implication: `S <= e -
einf` and `einf > 0`, with no `given` added and no case dropped.  The desired conclusion
`e - S > 0` is not among the givens.
"""

from chemlean import *

S = unknown("S")
e = unknown("e")
einf = unknown("einf")


@theorem
def g0030():
    """S <= e - einf and einf > 0 give e - S > 0, for real S, e, einf.

    Rearrange S <= e - einf by adding S and einf to both sides: einf <= e - S.
    With einf > 0, transitivity gives e - S >= einf > 0, hence e - S > 0.
    """
    with given(e - einf >= S), given(einf > 0):
        return show(e - S > 0)
