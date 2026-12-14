"""Leaf m2-g0981: the smallest of three positive gaps is positive.

Micro-obligation g0981 for consumer child m0-confinement-bound (under parent M0), ledger row
CB-03 (three_bodies/leaves/m1-extract-m0-confinement-bound.md, "Eligible ledger", Group P,
line 74). The exact ledger text is in the proof-shard ledger at gid g0981, shard-1.json.

Exact hypotheses, exactly those of the micro-implication:
    r_12, r_13, r_23 > 0;
    g = min(r_12, r_13, r_23).
Exact conclusion: g > 0.
Single step: finite case split: g equals one of the three, each positive.

The claim is purely an order fact about three real numbers. `g` is the smallest of the three
gaps, so it is equal to one of `r_12`, `r_13`, `r_23`. Each of the three is positive by the
first hypothesis, so whichever one `g` is, `g > 0`.

How the case split is carried. `min` of symbolic unknowns is carried by chemlean's own
prover: each comparison inside the minimum is a claim, and where the prover cannot settle it
on the givens it takes the case in which the claim holds and the case in which it fails. The
two theorems below use this in two ways:

  * `the_finite_case_split` writes the split out by hand as nested `if` statements on the
    three orderings (`r_12 <= r_13` then `r_12 <= r_23`, and so on). On each of the four
    leaves the program shows which one `g` equals and that it is positive. Four leaves cover
    every ordering of three numbers.
  * `g0981` states the micro-implication with the ledger's names and the minimum written as
    `min(r_12, r_13, r_23)`, letting the prover take the same cases. It is the exact claim.

There is no `sorry`, no hand join, no cited source, no float, no A06 (FTC2), no A15
(symbolic trigonometry), no wave-integral composition, no dependency on another leaf, no
weakened bound and no dropped case. The desired conclusion is not among the givens: the
givens are the three strict positivity hypotheses and the definition of `g` as the minimum;
nothing states `g > 0`.
"""

from chemlean import *

# --- The single step, written out as a finite case split on the ordering. ---------------------


@theorem
def the_finite_case_split():
    """With r_12, r_13, r_23 > 0 and g = min(r_12, r_13, r_23), g > 0.

    The proof cases on the orderings of the three gaps. Where r_12 <= r_13 and r_12 <= r_23,
    the minimum is r_12, which is positive. Where r_12 <= r_13 but r_12 > r_23, the minimum is
    r_23, which is positive. Where r_12 > r_13 and r_13 <= r_23, the minimum is r_13, which is
    positive. Where r_12 > r_13 and r_13 > r_23, the minimum is r_23, which is positive. Every
    leaf names the gap that attains g and shows both that g equals it and that it is positive.
    Four leaves cover every ordering of three numbers, so no case is dropped.
    """
    r_12, r_13, r_23 = (unknown(n) for n in ("r_12", "r_13", "r_23"))
    with given(r_12 > 0, r_13 > 0, r_23 > 0):
        g = min(r_12, r_13, r_23)
        if r_12 <= r_13:
            if r_12 <= r_23:
                return show(g == r_12) and show(g > 0)
            else:
                return show(g == r_23) and show(g > 0)
        else:
            if r_13 <= r_23:
                return show(g == r_13) and show(g > 0)
            else:
                return show(g == r_23) and show(g > 0)


# --- The micro-implication in full, with the ledger's names. ----------------------------------


@theorem
def g0981():
    """The micro-implication g0981 exactly as the ledger states it.

    Antecedents: r_12, r_13, r_23 > 0 and g = min(r_12, r_13, r_23). Conclusion: g > 0. The
    minimum is taken by chemlean's own `min`, which splits on which of the three gaps is
    least; in each case that gap is one of the three strictly positive ones, so g > 0. The
    antecedents are exactly the micro-implication's and the conclusion is not among them.
    """
    r_12, r_13, r_23 = (unknown(n) for n in ("r_12", "r_13", "r_23"))
    with given(r_12 > 0, r_13 > 0, r_23 > 0):
        g = min(r_12, r_13, r_23)
        return show(g > 0)


@theorem
def the_smallest_gap_is_at_most_each_gap():
    """g = min(r_12, r_13, r_23) is at most each gap and strictly positive.

    This records what the single step uses about the minimum: it is no larger than any of the
    three gaps, and it is positive. The bound `g <= r_ab` is what makes `g` the smallest gap;
    strict positivity is g0981 itself. No consumer conclusion beyond `g > 0` is assumed or
    added.
    """
    r_12, r_13, r_23 = (unknown(n) for n in ("r_12", "r_13", "r_23"))
    with given(r_12 > 0, r_13 > 0, r_23 > 0):
        g = min(r_12, r_13, r_23)
        return show(g <= r_12) and show(g <= r_13) and show(g <= r_23) and show(g > 0)
