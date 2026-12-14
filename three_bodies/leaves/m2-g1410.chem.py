"""Micro-obligation g1410, serving consumer H16-14 (child h16-action-coordinate-identity).

Canonical micro-obligation g1410, serving consumer H16-14 of the H16 split in
`three_bodies/leaves/m1-extract-h16-action-coordinate-identity.md` (row "H16-14").  The
ledger entry was supplied as `OMITTED-LEDGER` (its exact text lives in `shard-1.json` at
`gid g1410`, which is not present in this worktree), so the statement below is transcribed
from the shard task exactly, with no row drawn from memory.

Exact hypothesis:
    d > 0.
Exact conclusion:
    13d/2 <= 12d.
Single step:
    13/2 = 6.5 <= 12; multiply by d > 0.

Read as the row it serves.  H16-14 is the order step behind "`[d/2, 13d/2]` sits in
`[d/2, 12d]`" in part (B) of the child.  This file proves only the scalar inequality it
names: the top of the wider band `13d/2` is at most `12d`, so the band `[d/2, 13d/2]` is
inside `[d/2, 12d]`.  It makes no claim that a traverse exists, that `t` reaches `13d/2`,
or that any dynamical fact of H16 holds.

What this program checks, exactly, under the stated hypothesis:
  * `g1410_thirteen_halves_d_is_at_most_twelve_d`: the micro-implication, with `d > 0` the
    only `given` and `13 * d / 2 <= 12 * d` the conclusion, for every real `d`.
  * `an_exact_instance_satisfies_the_hypothesis_and_conclusion`: one exact rational value of
    `d` meeting the hypothesis and the conclusion, so the implication is not vacuous.

What this program does NOT claim:
  * It does not prove part (B) of H16, does not prove a traverse, and does not close
    consumer H16-14 or child h16-action-coordinate-identity.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The only
    antecedent is `d > 0`, exactly that of the micro-implication; no case is weakened or
    dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The name `d` is the
symbol of the H16-14 row; the order step holds for every real `d > 0`.
"""

from chemlean import *


@theorem
def g1410_thirteen_halves_d_is_at_most_twelve_d():
    """With d > 0: 13 * d / 2 <= 12 * d.

    The constant comparison 13/2 = 6.5 <= 12 is multiplied by the positive number d.  The
    prover performs the one order step directly from the single antecedent d > 0.  This is
    exactly the micro-implication: no other hypothesis is used or assumed.
    """
    d = unknown("d")
    with given(d > 0):
        return show(13 * d / 2 <= 12 * d)


@theorem
def an_exact_instance_satisfies_the_hypothesis_and_conclusion():
    """d = 2: 2 > 0 and 13 * 2 / 2 = 13 <= 24 = 12 * 2.

    So the antecedent admits at least one value and the conclusion holds there; the
    implication is not true only because no `d > 0` exists.
    """
    d = 2
    return d > 0 and 13 * d / 2 <= 12 * d


@main
def show_it():
    print("g1410 checked")
