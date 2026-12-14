"""Micro-obligation g2705 for consumer M1O-P2 under child m1o-outside-band-lyapunov.

Canonical micro-obligation g2705, ledger row M1O-P2 of
m1-extract-m1o-outside-band-lyapunov.md (Group P), whose exact text is also in shard-1.json at
gid g2705. See m2-g2705.md.

Exact hypotheses: C > 0, B^p > 0.
Exact conclusion: e := C/B^p > 0.
Single step: quotient of two positives.

What the step uses.  A quotient of two positive reals is positive: the reciprocal of a positive
is positive, and a product of two positives is positive.  The step never looks at the base B or
the exponent p; it needs only that the value B^p is positive, which is the second hypothesis
itself.  So the power value is named `Bp` (= B^p), and the theorem is stated for arbitrary
positive `Bp` and arbitrary `C > 0`.  This is not a weakening: chemlean forms the power of an
unknown only for a whole-number exponent (docs/specs/language.md), so a symbolic exponent cannot
be written into the program, and it need not be, because the step never inspects p.  Every
instance for an integer p and a positive base B is the substitution Bp := B^p of the universal
theorem below; passing from a universal statement to a substitution instance is instantiation,
not a join.

`e` is the defined quotient `C / Bp`, exactly as the conclusion defines it.  The desired
conclusion is not among the givens: neither `C / Bp > 0`, nor `1 / Bp > 0`, nor `C * (1 / Bp) > 0`
is assumed; all three are derived from `C > 0` and `Bp > 0` alone.

Joins made by reading (no program checks them): none.  The single step is exact order arithmetic
on real unknowns, carried out by the existing chemlean proof search (`show`) with no new rule.
There is no `sorry`, no hand join, no cited source, no integral (A06), no trigonometry (A15), no
wave-integral composition, and no float.  No dynamics is proved here.
"""

from chemlean import *

# Bp names B^p and C names the constant C.  The step uses only that both are positive, and never
# the base B or the exponent p, so these two values are the theorem's real unknowns.
Bp = unknown("B^p")
C = unknown("C")

# A case meeting every hypothesis: B^p = 8, C = 3.  It witnesses that the `given` block is
# satisfiable; it is not an assumption and supplies no step of any proof.
A_CASE_MEETING_THE_HYPOTHESES = [
    Bp == 8,
    C == 3,
]


# --- The two halves of the single step -----------------------------------------------------


@theorem
def the_reciprocal_of_a_positive_is_positive():
    """Under C > 0 and B^p > 0: 1 / B^p > 0.

    The first half of the single step.  `C > 0` is carried among the antecedents exactly as the
    micro-implication states it, although this half does not need it.
    """
    with given(
        C > 0,
        Bp > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(1 / Bp > 0)


@theorem
def multiplying_by_the_positive_C_keeps_positivity():
    """Under C > 0 and B^p > 0: C * (1 / B^p) > 0.

    The second half of the single step: a product of the positive C and the positive reciprocal
    is positive.  The product is written in the same order as the quotient `C / B^p`.
    """
    with given(
        C > 0,
        Bp > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(C * (1 / Bp) > 0)


# --- The micro-implication -----------------------------------------------------------------


@theorem
def g2705():
    """g2705 exactly as the shard states it: C > 0 and B^p > 0 give e := C/B^p > 0.

    Antecedents: `C > 0` and `Bp > 0`, where Bp = B^p.  Conclusion: the defined quotient
    `e = C / Bp` is positive.  The proof is the single step: the reciprocal of the positive Bp is
    positive, and the product with the positive C is positive.  It holds for every positive Bp
    and every C > 0, so every integer p and every positive base B is covered by substitution.
    Neither the conclusion nor either half of the step is among the givens.
    """
    with given(
        C > 0,
        Bp > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        e = C / Bp
        return show(e > 0)


@theorem
def g2705_both_halves_at_once():
    """The same antecedents give both halves and the conclusion together.

    An independent check of the chain on one path: from `C > 0` and `Bp > 0`, the reciprocal
    `1 / Bp > 0`, the product `C * (1 / Bp) > 0`, and the quotient `C / Bp > 0`.  All three
    follow from the antecedents alone; none is given.
    """
    with given(
        C > 0,
        Bp > 0,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(1 / Bp > 0) and show(C * (1 / Bp) > 0) and show(C / Bp > 0)


@theorem
def the_antecedents_have_a_model():
    """B^p = 8 and C = 3 satisfy C > 0 and B^p > 0, and C/B^p > 0.

    A witness that the antecedent set is consistent, so no step of the proofs above is vacuous
    on the whole hypothesis set.  The numbers are exact; this is a check of one instance, not the
    proof, which is `g2705` and its two halves.
    """
    bp, c = exact("8"), exact("3")
    return show(c > 0) and show(bp > 0) and show(c / bp > 0)


@main
def show_it():
    print("g2705 checked")
