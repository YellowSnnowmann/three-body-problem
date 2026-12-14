"""Micro-obligation g2589: eta >= e by substituting the definition of e.

Consumer M1O-A3 of child `m1o-outside-band-lyapunov` (under parent M1 of
LEAF_B.md).  Ledger entry: the `gid = g2589` row of shard-1.json, extracted in
three_bodies/leaves/m1-extract-m1o-outside-band-lyapunov.md (Group A, row M1O-A3).

Exact hypotheses: eta = C/R^p; C/R^p >= C/B^p; e := C/B^p.
Exact conclusion: eta >= e.
Single step: substitute e in the inequality.

What the step uses.  The row defines eta as C/R^p and e as C/B^p, and gives the middle
inequality C/R^p >= C/B^p.  Substituting the definition of e on the right and the definition
of eta on the left turns the conclusion eta >= e into that very inequality.  The step looks
only at the two equality links and the middle inequality; it never inspects C, R, B or p, and
it needs no sign or positivity fact about them.

How the two quotient values are carried.  chemlean forms a literal quotient of unknowns only
when a nonzero side condition for the divisor is in hand, and this micro-implication states
none (the parent context has C > 0, B >= 1, R >= 1 and an integer p >= 3, which makes the
divisors positive, but those facts belong to the parent, not to this row).  The step never
needs them, so the two quotient values are named as real unknowns with the exact names the
obligation writes, `C/R^p` and `C/B^p`, and the proof is made for arbitrary reals.  This is
stronger than the quotient instance: every actual quotient C/R^p, C/B^p is one substitution
instance of the universal theorem, so no case is dropped and no bound is widened.

Joins made by reading (no program checks them): none.  The single step is exact equality
substitution, carried out by the existing chemlean proof search; no new rule is proposed.
There is no `sorry`, no hand join, no cited source, no A06 integral, no A15 trigonometry, no
wave-integral composition, and no float.  The desired conclusion is not among the givens:
neither `eta >= e` nor `eta >= C/B^p` nor `C/R^p >= e` is assumed.  The three antecedents are
exactly those of the micro-implication, and nothing else is assumed.
"""

from chemlean import *

# The two quotient values, named exactly as the obligation writes them.  See the module
# docstring: the step is definitional substitution and never inspects the divisors, so these
# two values are the theorem's real unknowns and no nonzero side condition is added.
quotient_R = unknown("C over R^p")
quotient_B = unknown("C over B^p")
eta = unknown("eta")
e = unknown("e")


# --- The single step in the abstract ------------------------------------------------------


@theorem
def substituting_equal_terms_keeps_the_order():
    """For all reals x, a, b, y: x == a, a >= b and y == b imply x >= y.

    The single step on its own, stated for four arbitrary reals so the conclusion below rests
    on a checked rule rather than on a reading of equality.  The first equality replaces x by
    a on the left, the second replaces y by b on the right, and the given `a >= b` is what is
    left.
    """
    x = unknown("x")
    a = unknown("a")
    b = unknown("b")
    y = unknown("y")

    with given(x == a, a >= b, y == b):
        return show(x >= y)


# --- The micro-implication ----------------------------------------------------------------


@theorem
def g2589():
    """g2589 exactly as the ledger states it: eta = C/R^p, C/R^p >= C/B^p, e = C/B^p.

    Antecedents: `eta == C/R^p`, `C/R^p >= C/B^p`, `e == C/B^p`, in that order and with no
    fourth hypothesis.  Conclusion: `eta >= e`.  The proof is the single step: substitute e in
    the inequality, so the left side becomes eta = C/R^p and the right side becomes
    e = C/B^p, leaving the given middle inequality.  The variables are arbitrary reals, so
    every case of the implication is covered and none is dropped.
    """
    with given(eta == quotient_R, quotient_R >= quotient_B, e == quotient_B):
        return show(eta >= e)


# --- A model of the antecedents -----------------------------------------------------------


@theorem
def the_antecedents_have_a_model():
    """eta = 3, C/R^p = 3, C/B^p = 2, e = 2 meets all three antecedents and the conclusion.

    A witness that the antecedent set is consistent, so no step of the proof above is vacuous
    on the whole hypothesis set.  The numbers are exact; this checks one instance, not the
    implication, which is `g2589` and its abstract step.
    """
    r = exact("3")
    b = exact("2")
    et = exact("3")
    ee = exact("2")
    return show(et == r) and show(r >= b) and show(ee == b) and show(et >= ee)
