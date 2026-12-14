"""Micro-obligation g0910 for consumer H43NF-19 (`h43-herman-normal-form`).

Canonical micro-obligation g0910, serving the child h43-herman-normal-form (a leaf under H4 in
LEAF_B.md), ledger row H43NF-19.  Exact hypotheses: q > 0; u = |gamma - a/q|.  Exact
conclusion: q |q gamma - a| = q^2 u.  Single step: q gamma - a = q (gamma - a/q), and |q| = q
because q > 0, so q |q gamma - a| = q^2 |gamma - a/q| = q^2 u.

Read the conclusion as the row it serves.  Row H43NF-19 of
m1-extract-h43-herman-normal-form.md is part 4 of the child, the golden-ratio bound.  With
gamma = gamma0 a root of x^2 + x - 1 and a, q >= 1 integers, one has
q |q gamma - a| = q^2 |gamma - a/q| = q^2 u, and the child then bounds q^2 u below by 1/4.
This file checks only that scalar identity.  It does not prove the lower bound, the
Diophantine descent, the expansion of the product w = |a^2 + a q - q^2|, or any dynamical fact
of the child.

What this program checks, exactly, under the stated assumptions:
  * `the_difference_factors_through_q`: under q > 0, q gamma - a == q (gamma - a/q).  This is
    the substitution of the step: pull the factor q out of the difference q gamma - a.
  * `the_absolute_value_scales_by_q`: under q > 0, abs(q gamma - a) == q abs(gamma - a/q).
    This is the step's use of |q| = q: the factor q leaves the absolute value unchanged in
    size once it is known positive.
  * `g0910_before_substitution`: under q > 0, q abs(q gamma - a) == q^2 abs(gamma - a/q).
    This is the step before the hypothesis u = |gamma - a/q| is used, with the squared factor
    written out.
  * `g0910`: under q > 0 and u == abs(gamma - a/q), the conclusion q abs(q gamma - a) == q^2 u.
    The hypothesis identifies u with the absolute value already on the right side.

The arithmetic is chemlean's exact rational and real rule, not a float.  Every quantity except
q is a real unknown; q is a real unknown known to be above zero.  What this program does NOT
claim:
  * It does not prove q^2 u >= 1/4, the golden-ratio lower bound.  That is the sibling row
    H43NF-21 and the closing line of part 4 in the child; it is read nowhere here.
  * It does not prove the product identity u v q^2 = |a^2 + a q - q^2| (row H43NF-18) or the
    integer nonvanishing (row H43NF-20).  Only the single substitution of H43NF-19 is checked.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly q > 0 and u = |gamma - a/q|; nothing else is assumed.  That a = a and gamma = gamma in
the child are integers or the golden ratio is not used: the identity holds for real unknowns,
and the child's integer and golden-ratio readings are joins of its own, not of this claim.
"""

from chemlean import *


@theorem
def the_difference_factors_through_q():
    """Under q > 0:  q gamma - a == q (gamma - a/q).

    Multiply out the right side; q (a/q) is a because q is not zero, which q > 0 gives.  This
    is the substitution q gamma - a = q (gamma - a/q) of the step, before any absolute value is
    taken.
    """
    q = unknown("q", above=0)
    gamma, a = unknown("gamma"), unknown("a")
    with given(q > 0):
        return show(q * gamma - a == q * (gamma - a / q))


@theorem
def the_absolute_value_scales_by_q():
    """Under q > 0:  abs(q gamma - a) == q abs(gamma - a/q).

    By the first theorem, q gamma - a = q (gamma - a/q).  A positive factor q leaves an
    absolute value as q times the absolute value of what remains, so |q gamma - a| =
    |q| |gamma - a/q| = q |gamma - a/q| because |q| = q.  This is the step's use of |q| = q.
    """
    q = unknown("q", above=0)
    gamma, a = unknown("gamma"), unknown("a")
    with given(q > 0):
        return show(abs(q * gamma - a) == q * abs(gamma - a / q))


@theorem
def g0910_before_substitution():
    """Under q > 0:  q abs(q gamma - a) == q^2 abs(gamma - a/q).

    Multiply the previous theorem by q on both sides.  The left is q |q gamma - a| and the
    right is q^2 |gamma - a/q|.  This is the step's conclusion before the hypothesis
    u = |gamma - a/q| replaces the absolute value; it isolates the pure scaling.
    """
    q = unknown("q", above=0)
    gamma, a = unknown("gamma"), unknown("a")
    with given(q > 0):
        return show(q * abs(q * gamma - a) == q**2 * abs(gamma - a / q))


@theorem
def g0910():
    """Under q > 0 and u == abs(gamma - a/q):  q abs(q gamma - a) == q^2 u.

    The previous theorem gives q |q gamma - a| = q^2 |gamma - a/q|.  The hypothesis
    u = |gamma - a/q| is exactly the absolute value on the right, so the right side is q^2 u.
    This is the exact conclusion of g0910, the scalar identity of part 4 (ledger row H43NF-19,
    supplying C20 together with H43NF-18).
    """
    q = unknown("q", above=0)
    gamma, a, u = unknown("gamma"), unknown("a"), unknown("u")
    with given(q > 0, u == abs(gamma - a / q)):
        return show(q * abs(q * gamma - a) == q**2 * u)
