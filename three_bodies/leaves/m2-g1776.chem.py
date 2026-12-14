"""Leaf m2-g1776: the divergent member's step lies in the error class.

Canonical micro-obligation g1776 for the consumer `MS-11` of the child
`m1o-no-summable-shortcut` (node M1 of LEAF_B.md, "no summability proof closes M1").
The ledger row is `three_bodies/leaves/m1-extract-m1o-no-summable-shortcut.md`,
section MS-11.

Exact hypotheses (exactly the antecedents of the micro-implication):

    C > 0;  c = C;  p = 3;  R_n > 0;  d_n = -C R_n^(-3).

Exact conclusion:

    c R_n^(-p) <= abs(d_n)  and  abs(d_n) <= C R_n^(-3).

Single step: `abs(d_n) = C R_n^(-3)`; with `c = C` and `p = 3` the lower bound equals it.

Two writing facts about this file, neither of them an extra hypothesis.

  1. `chemlean` raises `the power of an unknown has to be a whole number` for
     `R_n ** (-p)` when `p` is an unknown, so the exponent written below is the
     literal `-3`.  The antecedent `p = 3` is stated and appears in the evidence;
     the rewrite `R_n^(-p) = R_n^(-3)` is that antecedent applied, and is the
     single step's own instruction ("with `c = C` and `p = 3` the lower bound
     equals it").
  2. The five antecedents are written in two `given(...)` blocks.  This is one
     list, split only because `chemlean` reads the negative power as a division
     and needs `R_n > 0` already on record when it reads `d_n = -C R_n^(-3)`.
     `R_n > 0` is an antecedent; nothing is added.

Joins made by reading (no program checks them): the rewrite in (1), which applies
the antecedent `p = 3` to the term `R_n^(-p)`.  There is no other join, no cited
source, no float, no definite integral (A06), no trigonometry (A15), no
wave-integral composition, and no dependency on another leaf.  No `sorry`.
"""

from chemlean import *


@theorem
def the_absolute_value_of_the_step_is_C_over_R_cubed():
    """C > 0, R_n > 0, d_n = -C R_n^(-3)  give  abs(d_n) = C R_n^(-3).

    R_n > 0 makes R_n^(-3) > 0, and C > 0 makes C R_n^(-3) > 0, so the
    absolute value of -C R_n^(-3) is C R_n^(-3) itself.  This is the size
    step named in the obligation.
    """
    C = unknown("C")
    Rn = unknown("R_n")
    dn = unknown("d_n")
    with given(C > 0, Rn > 0), given(dn == -C * Rn ** (-3)):
        return show(abs(dn) == C * Rn ** (-3))


@theorem
def the_lower_bound_equals_the_upper_bound():
    """C > 0, c = C, R_n > 0, d_n = -C R_n^(-3)  give  c R_n^(-3) <= abs(d_n).

    With c = C the lower expression is C R_n^(-3), which is exactly the size
    step, and the size step is abs(d_n).  This is the lower-bound half.
    """
    C = unknown("C")
    c = unknown("c")
    Rn = unknown("R_n")
    dn = unknown("d_n")
    with given(C > 0, Rn > 0), given(c == C, dn == -C * Rn ** (-3)):
        return show(c * Rn ** (-3) <= abs(dn))


@theorem
def g1776():
    """The full micro-implication: the five antecedents give both bounds.

    `abs(d_n) = C R_n^(-3)` from the size step; `c = C` and `p = 3` make the
    lower expression equal to it.  Both inequalities are therefore equalities,
    and the prover closes them from the givens.  No case is split off or
    dropped: the claim is one algebraic identity for every choice of the
    antecedents.
    """
    C = unknown("C")
    c = unknown("c")
    p = unknown("p")
    Rn = unknown("R_n")
    dn = unknown("d_n")
    with given(C > 0, Rn > 0), given(c == C, p == 3, dn == -C * Rn ** (-3)):
        return show(c * Rn ** (-3) <= abs(dn)) and show(abs(dn) <= C * Rn ** (-3))


@main
def run():
    print("m2-g1776: the divergent member's step lies in the error class; checked.")
