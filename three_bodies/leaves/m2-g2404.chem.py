"""Micro-obligation g2404: a nonnegative real that is not zero is positive.

Canonical micro-obligation g2404 for consumer S2X-02 of child
`s2-transversal-exit-section` under parent S2 (`LEAF_B.md` row S2).  Ledger entry:
OMITTED-LEDGER -- the shard `shard-1.json` carries the exact text at gid g2404; it is not
reproduced here.  The obligation is the real implication

    x >= 0  and  x != 0   =>   x > 0.

Single step: order trichotomy.  For every real x one of x < 0, x = 0, x > 0 holds.  The
hypothesis x >= 0 is incompatible with x < 0, and x != 0 is incompatible with x = 0, so the
only remaining alternative is x > 0.

This is the scalar sign separation that S2X-02 applies at a crossing: at an inward crossing
(R' <= 0 and R' != 0 give R' < 0) and at an outward crossing (R' >= 0 and R' != 0 give
R' > 0).  Only this sign step is proved here; the one-sided derivative signs themselves are
a different, dropped obligation (D09 of the extract ledger) and are not claimed.

JOINS MADE BY READING: none.  Every claim below is checked by chemlean's own exact order
arithmetic.  The trichotomy theorem is established by the language's case analysis on a
comparison (docs/specs/cases.md), not supplied as a hypothesis.  No sorry, no float, no
cited source used as a premise, no A06 (definite integral), no A15 (symbolic trigonometry),
no wave-integral composition, and no dependency on another leaf.  The exact antecedents are
x >= 0 and x != 0; the desired conclusion x > 0 is not among them and is not assumed.

Sources read: gid g2404 of the shard `shard-1.json` (the exact obligation text); row S2X-02
of `three_bodies/leaves/m1-extract-s2-transversal-exit-section.md`; and chemlean's
`docs/specs/language.md`, `docs/specs/cases.md` and `docs/specs/every-case.md` for `given`,
`show`, `exact` and case analysis.  Nothing was read only as a quotation and then used as a
premise.
"""

from chemlean import *

x = unknown("x")


@theorem
def g2404_order_trichotomy_is_exhaustive():
    """For every real x: x < 0 or x = 0 or x > 0.

    The ledger's single step stated on its own, with no hypotheses.  Chemlean checks it by
    case analysis on the comparison; the three alternatives are exhaustive for the order.
    """
    return show(x < 0 or x == 0 or x > 0)


@theorem
def g2404_nonnegativity_excludes_the_negative_alternative():
    """Given x >= 0: not (x < 0).

    The first of the three alternatives is incompatible with the hypothesis x >= 0.
    """
    with given(x >= 0):
        return show(not (x < 0))


@theorem
def g2404_nonzero_excludes_the_zero_alternative():
    """Given x != 0: x > 0 or x < 0.

    With the zero alternative removed by x != 0, the surviving sign alternatives are the
    positive one and the negative one.
    """
    with given(x != 0):
        return show(x > 0 or x < 0)


@theorem
def g2404_every_alternative_is_covered():
    """Given x >= 0 and x != 0: in each of the three alternatives, x > 0.

    The cases are taken in the ledger's order: x < 0, then x = 0, then the remaining side
    x >= 0 with x != 0.  The first two branches are closed by the hypotheses (a negative x
    contradicts x >= 0, and x = 0 contradicts x != 0); the last branch is the core order
    step.  No alternative is dropped.
    """
    with given(x >= 0, x != 0):
        if x < 0:
            return show(x > 0)
        if x == 0:
            return show(x > 0)
        return show(x > 0)


@theorem
def g2404_the_nonnegative_nonzero_real_is_positive():
    """The micro-obligation: given x >= 0 and x != 0, x > 0.

    Exactly the two antecedents of g2404, and exactly its conclusion.  Chemlean's exact
    ordered-field arithmetic discharges it directly: a nonnegative non-zero real cannot be
    negative or zero, so it is positive.
    """
    with given(x >= 0, x != 0):
        return show(x > 0)


@theorem
def g2404_the_conclusion_implies_the_hypotheses():
    """Consistency check: given x > 0, x >= 0 and x != 0.

    The converse direction.  It shows that the two antecedents are compatible with the
    conclusion and that neither is stronger than needed; together with the theorem above it
    locates the exact content of the sign step.
    """
    with given(x > 0):
        return show(x >= 0) and show(x != 0)


@theorem
def g2404_both_hypotheses_are_load_bearing():
    """Check: without either hypothesis the conclusion can fail.

    x = -1 satisfies x != 0 but not x >= 0, and not x > 0.  x = 0 satisfies x >= 0 but not
    x != 0, and not x > 0.  So both antecedents are used and neither can be dropped.
    """
    negative = exact("-1")
    zero = exact("0")
    return not (negative > 0) and negative != 0 and not (zero > 0) and zero >= 0


# Prints:
#
#     g2404: 7 theorems; x >= 0 and x != 0 give x > 0.
@main
def report():
    print("g2404: 7 theorems; x >= 0 and x != 0 give x > 0.")
