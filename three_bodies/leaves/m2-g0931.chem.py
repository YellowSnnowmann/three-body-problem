"""Leaf m2-g0931: one gap above D puts the diameter above D.

Micro-obligation g0931, for consumer WLO-09
(`what_is_left_is_open`, under parent D; `three_bodies/general_theorem.chem.py:322-332`,
`sorry` at line 328).

Hypotheses, exactly those of the micro-implication:
  D is an exact number;
  r12, r13, r23 are the three pairwise distances;
  diam = max(r12, max(r13, r23));
  some gap r_ij > D.

Conclusion: diam > D.

Single step: a maximum is at least each of its members, so diam >= r_ij > D.

Joins made by reading (no program here checks them):
  J1. That r12, r13, r23 are pairwise distances makes them nonnegative reals. The program
      below does not use nonnegativity: it shows the claim for all exact numbers, which is
      stronger, so no case is dropped. Nothing rests on J1.
  J2. "some gap r_ij > D" is the three-way disjunction
      r12 > D or r13 > D or r23 > D. The three cases are taken in the program; that the
      disjunction is exactly these three cases is read, not checked.
Sources: none. No source is quoted or relied on.

There is no `sorry`, no float, no cited source, no A06/A15/composition dependency, and no
hidden desired conclusion: the only antecedents are the four above. The diameter is the
definition `diam = max(r12, max(r13, r23))`, written once inside each theorem, so it is not
an extra assumption.
"""

from chemlean import *

D = unknown("D")
r12, r13, r23 = (unknown(n) for n in ("r12", "r13", "r23"))


@theorem
def a_gap_above_D_makes_the_diameter_above_D_first_pair():
    """Case r12 > D: diam = max(r12, max(r13, r23)) >= r12 > D."""
    with given(r12 > D):
        diam = max(r12, max(r13, r23))
        return show(diam > D)


@theorem
def a_gap_above_D_makes_the_diameter_above_D_second_pair():
    """Case r13 > D: diam = max(r12, max(r13, r23)) >= r13 > D."""
    with given(r13 > D):
        diam = max(r12, max(r13, r23))
        return show(diam > D)


@theorem
def a_gap_above_D_makes_the_diameter_above_D_third_pair():
    """Case r23 > D: diam = max(r12, max(r13, r23)) >= r23 > D."""
    with given(r23 > D):
        diam = max(r12, max(r13, r23))
        return show(diam > D)


@theorem
def some_gap_above_D_makes_the_diameter_above_D():
    """The micro-implication g0931 in full. The antecedent "some gap r_ij > D" is the
    three-way disjunction (J2). Each of its three cases is the matching step above
    (a maximum is at least each member), so diam > D holds whichever gap it is. No case
    is left implicit."""
    with given(r12 > D or r13 > D or r23 > D):
        diam = max(r12, max(r13, r23))
        if r12 > D:
            return show(diam > D)
        if r13 > D:
            return show(diam > D)
        return show(diam > D)
