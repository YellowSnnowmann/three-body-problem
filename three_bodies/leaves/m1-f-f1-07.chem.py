"""Leaf m1-f-f1-07: the order step `C G c p <= p^2` of child F1 of LEAF_B.md.

This is one elementary obligation of the extraction ledger `m1-extract-f.md`, row F1-07.
It is the scalar step `the_error_is_small_for_c_times_p` in `settled_by_proof.chem.py`
section 5, restated here on its own and proved with chemlean's existing rules. The
hypotheses are exactly the antecedents of that micro-implication:

    p >= c^2,   C G <= c,   c >= 1

and the conclusion is

    C G c p <= p^2.

The single proof step is an order chain. From `C G <= c` and `c >= 0` (which follows from
`c >= 1`) comes `C G c <= c^2`; from `p >= c^2` comes `c^2 <= p`; so `C G c <= p`. Since
`c >= 1` and `p >= c^2` give `p > 0`, multiplying `C G c <= p` by the positive `p` gives
`C G c p <= p^2`. Every case is covered: no case is dropped, and no sign of `C` or `G` is
assumed beyond what the three givens say.

Joins by reading (no program checks them): none. The whole implication is checked by the
prover from the givens written below, with no hand join, no temporal construct, no A06 or
A15 fact, and no composition with another program.

Sources. The extraction ledger `three_bodies/leaves/m1-extract-f.md` (row F1-07) and
`LEAF_B.md` (the D-to-Q section on F1) were read. The scalar lemma in
`three_bodies/settled_by_proof.chem.py` section 5 was read and is restated, not imported;
this file does not `use` that program, so there is no composition dependency. No paper or
outside source was read, and nothing here rests on one. Every number is exact; there is no
float run.
"""

from chemlean import *

# The three antecedent quantities and the two given by `C G`. They are left as arbitrary
# unknowns, because the obligation's hypotheses mention only `C G` and not the signs of C
# or G separately.
_c = unknown("c")
_part = unknown("p")
_size = unknown("C")
_run = unknown("G")


@theorem
def the_error_is_small_for_c_times_p():
    """C G c p <= p^2, if p >= c^2, C G <= c, and c >= 1.

    The two `using` entries are shown first and supply the middle of the chain:
    `C G c <= c^2` (multiply `C G <= c` by `c >= 0`) and then `C G c <= p` (with
    `c^2 <= p`). The last step multiplies by the positive `p`.
    """
    with given(_part >= _c**2, _size * _run <= _c, _c >= 1):
        return show(
            _size * _run * _c * _part <= _part**2,
            using=[_size * _run * _c <= _c**2, _size * _run * _c <= _part],
        )
