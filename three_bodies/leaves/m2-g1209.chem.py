"""Leaf m2-g1209: a nonempty set with minimum c is not inside its strict upper set.

Micro-obligation g1209, consumer A7E-08 under child `a7-section-propagation`.
Ledger entry: undefined.

Exact hypotheses: B is nonempty with min(B) = c.
Exact conclusion: B is not inside {x : x > c}.
Single step: the element attaining the minimum c lies in B and is not > c.

How the claim is carried.  chemlean has no set type, so a set is carried by its indicator
function, as in the companion set leaves (m2-g1207, m2-g1337).  The hypothesis "min(B) = c" is
about an attained minimum: there is an element m of B whose value is c.  We write that element as
a real unknown m, its value by the given m == c, and its membership by the indicator iB(m) == 1.
The Boolean law iB * (1 - iB) == 0 is what it means for iB to be a set indicator; it is the
encoding of "set", not an extra hypothesis about B.  "B nonempty" is exactly the existence of
this element, so the two givens m == c and iB(m) == 1 are the antecedent "B nonempty with
min(B) = c", unpacked.

The strict upper set is S = {x : x > c}; its indicator at a point x is 1 where x > c and 0
otherwise.  At the minimum-attaining point m = c it is 0, because c is not > c.  So at the one
point m the indicator of B is 1 and the indicator of S is 0.  A point on which two sets differ
refutes containment, so B is not inside S.

No `sorry`, no float, no cited source, no A06/A15 input, no composition with another leaf.  The
only arithmetic fact is c <= c, and the only set facts are the indicator encoding of membership
and the definition of "inside" (containment is pointwise indicator comparison).
"""

from chemlean import *


@theorem
def the_minimum_attaining_element_witnesses_nonemptiness():
    """With the indicator law and iB(m) = 1, the set B is nonempty.

    A set is nonempty exactly when some point has indicator 1.  The minimum-attaining element m
    is such a point, so this records the "B nonempty" half of the antecedent.
    """
    iBm = unknown("iBm")
    with given(iBm == 1, iBm * (1 - iBm) == 0):
        return show(iBm > 0)


@theorem
def the_minimum_attaining_element_is_not_above_the_minimum():
    """m == c  ==>  m <= c: the element attaining the minimum c is not > c.

    This is the arithmetic half of the single step.  It holds for every real c and m; the
    hypothesis says the element's value is exactly the minimum value c.
    """
    c = unknown("c")
    m = unknown("m")
    with given(m == c):
        return show(m <= c)


@theorem
def the_strict_upper_set_excludes_its_threshold():
    """For every real c, the indicator of S = {x : x > c} at the point m = c is 0.

    The indicator of S at a point m is 1 where m > c and 0 otherwise.  Since m = c, it is 0:
    the threshold c of the strict upper set does not belong to that set.
    """
    c = unknown("c")
    m = unknown("m")
    with given(m == c):
        in_upper = 1 if m > c else 0
        return show(in_upper == 0)


@theorem
def a_point_in_B_outside_S_refutes_containment():
    """Indicators iB, iS: iB = 1 and iS = 0 at one point means B is not inside S.

    "B is inside S" is the pointwise comparison iB <= iS at every point.  At a point where
    iB = 1 and iS = 0 that comparison fails, i.e. iB > iS, so containment does not hold.
    """
    iB = unknown("iB")
    iS = unknown("iS")
    with given(iB == 1, iS == 0, iB * (1 - iB) == 0, iS * (1 - iS) == 0):
        return show(iB > iS)


@theorem
def the_minimum_witness_lies_in_B_and_outside_the_upper_set():
    """The single step: the element attaining the minimum lies in B and is not > c.

    The element m has value c (given m == c) and indicator iB(m) = 1 (it lies in B, which is
    the nonemptiness and attainment content of min(B) = c).  The indicator of the strict upper
    set at m is 0, because m = c is not > c.  So the two halves of the step hold at once.
    """
    c = unknown("c")
    m = unknown("m")
    iBm = unknown("iBm")
    with given(m == c, iBm == 1, iBm * (1 - iBm) == 0):
        iSm = 1 if m > c else 0
        return show(iBm == 1) and show(iSm == 0)


@theorem
def g1209():
    """g1209: B nonempty with min(B) = c  ==>  B is not inside {x : x > c}.

    The minimum is attained at the element m of value c, so iB(m) = 1.  The strict upper set
    S = {x : x > c} has indicator 0 at m = c, since c is not > c.  At m, B has indicator 1 and S
    has indicator 0, so containment B subset S fails.  These are exactly the antecedents of the
    micro-implication: m == c and iB(m) == 1 say that the nonempty set B has minimum c, attained
    at m; the indicator law is the encoding of membership, not an added assumption.
    """
    c = unknown("c")
    m = unknown("m")
    iBm = unknown("iBm")
    with given(m == c, iBm == 1, iBm * (1 - iBm) == 0):
        iSm = 1 if m > c else 0
        return show(iBm > iSm)


@theorem
def a_finite_example_of_the_step():
    """A check, not the proof: on the exact finite set {1, 2, 3} with minimum 1, the element 1
    lies in the set and is not > 1, so the set is not inside {x : x > 1}.

    Exact integer arithmetic; it confirms the step on one instance and cannot replace the
    universal theorem g1209 above.
    """
    B = {1, 2, 3}
    c = min(B)
    return (c in B) and (c <= c) and not all(x > c for x in B)
