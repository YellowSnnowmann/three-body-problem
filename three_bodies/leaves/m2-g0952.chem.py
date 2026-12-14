"""Micro-obligation g0952 for consumer A7E-06 (child a7-section-propagation).

Exact hypotheses: Phi(x0) is in B; B is inside the complement of Omega.
Exact conclusion: Phi(x0) is not in Omega.
Single step: membership transfers along a subset; B and Omega are disjoint.

How the claim is carried.  chemlean has no set type, so a set S at a point y is carried by its
indicator iS(y): 1 if y is in S, 0 otherwise.  At the single point y = Phi(x0) write

    iB = [Phi(x0) in B],      iO = [Phi(x0) in Omega],      both in {0, 1}.

Then the two antecedent sets read

    Phi(x0) in B                     is  iB == 1,
    B inside the complement of Omega is  iB <= 1 - iO     (iB <= indicator of Omega^c),
    B and Omega disjoint             is  iB * iO == 0,

and the conclusion reads

    Phi(x0) not in Omega             is  iO == 0.

The indicator law iS * (1 - iS) == 0 is what it means for iS to be the indicator of a set (a
Boolean 0/1 quantity).  It is not a hypothesis about B or Omega and it is the same for every
set.  The inclusion `B inside the complement of Omega` is a statement about every point; the
theorems below take its instance at the single point Phi(x0) (universal elimination, the
meaning of a set inclusion), which is the step the obligation names.  No desired conclusion
sits in the givens: iO == 0 is not assumed; the given inclusion iB <= 1 - iO only becomes an
upper bound iO <= 0 after iB == 1 is used.

JOINS MADE BY READING (no program checks them): none beyond the definitions of subset,
complement and disjointness, which are the meaning of the hypotheses and the conclusion, and
the derivation of the pointwise instance of the set inclusion at y = Phi(x0).  No float, no
`sorry`, no cited source, no A06 integral, no A15 trigonometry, no wave-integral composition,
and no other leaf.
"""

from chemlean import *


@theorem
def membership_transfers_along_the_subset():
    """The single step, in its direct form: from the pointwise inclusion and iB == 1, iO <= 0.

    Hypotheses: iB == 1 (Phi(x0) in B) and iB <= 1 - iO (B inside Omega's complement at
    Phi(x0)).  Then 1 = iB <= 1 - iO gives iO <= 0.  This is membership crossing from B into
    the complement of Omega; the indicator law is not needed for it.
    """
    iB, iO = unknown("iB"), unknown("iO")
    with given(iB == 1, iB <= 1 - iO):
        return show(iO <= 0)


@theorem
def the_point_is_not_in_Omega():
    """The obligation: from iB == 1, iB <= 1 - iO and the indicator law iO*(1 - iO) == 0 for
    Omega, conclude iO == 0, i.e. Phi(x0) is not in Omega.

    The two antecedents are exactly the micro-implication's: `Phi(x0) in B` is iB == 1, and
    `B inside the complement of Omega` is iB <= 1 - iO at Phi(x0).  The conclusion `Phi(x0)
    not in Omega` is iO == 0.  The indicator law says iO is 0 or 1; the direct transfer gives
    iO <= 0; together they leave only iO == 0.  Nothing else is assumed.
    """
    iB, iO = unknown("iB"), unknown("iO")
    with given(
        iB == 1,
        iB <= 1 - iO,
        iO * (1 - iO) == 0,
    ):
        return show(iO == 0)


@theorem
def disjoint_implies_inside_the_complement():
    """From indicators in {0, 1} and iB * iO == 0 (disjoint), conclude iB <= 1 - iO."""
    iB, iO = unknown("iB"), unknown("iO")
    with given(
        iB * (1 - iB) == 0,
        iO * (1 - iO) == 0,
        iB * iO == 0,
    ):
        return show(iB <= 1 - iO)


@theorem
def inside_the_complement_implies_disjoint():
    """From indicators in {0, 1} and iB <= 1 - iO, conclude iB * iO == 0 (disjoint)."""
    iB, iO = unknown("iB"), unknown("iO")
    with given(
        iB * (1 - iB) == 0,
        iO * (1 - iO) == 0,
        iB <= 1 - iO,
    ):
        return show(iB * iO == 0)


@theorem
def dropping_membership_in_B_admits_a_point_in_Omega():
    """Control: the hypothesis `Phi(x0) in B` (iB == 1) is load bearing.

    With iB = 0 and iO = 1 both indicators are Boolean, the inclusion iB <= 1 - iO holds
    (0 <= 0), yet iO = 1 != 0, so the point is in Omega.  Without iB == 1 the inference fails.
    """
    iB = exact("0")
    iO = exact("1")
    return iB * (1 - iB) == 0 and iO * (1 - iO) == 0 and iB <= 1 - iO and iB != 1 and iO != 0


@theorem
def dropping_the_inclusion_admits_a_point_in_Omega():
    """Control: the hypothesis `B inside Omega's complement` (iB <= 1 - iO) is load bearing.

    With iB = 1 and iO = 1 both indicators are Boolean and iB == 1 holds, but iB <= 1 - iO is
    false (1 <= 0 fails) and iO = 1 != 0.  Without the inclusion the inference fails.
    """
    iB = exact("1")
    iO = exact("1")
    return iB * (1 - iB) == 0 and iO * (1 - iO) == 0 and iB == 1 and not (iB <= 1 - iO) and iO != 0


# --- Finite check: the four membership patterns of the single point.  This is evidence, not
# the proof: the indicator theorems above range over every real iB, iO in {0, 1}, hence every
# membership case, while this loop only walks the four concrete Boolean patterns.

PATTERNS = ((False, False), (False, True), (True, False), (True, True))


def meets_hypotheses(pattern):
    """At Phi(x0): membership in B, and B inside Omega's complement (pointwise inclusion)."""
    in_b, in_omega = pattern
    inside_complement = (not in_b) or (not in_omega)
    return in_b and inside_complement


@theorem
def every_pattern_meeting_both_hypotheses_has_the_point_outside_Omega():
    """Check over all 2^2 = 4 membership patterns: the only pattern meeting both hypotheses is
    (in B, not in Omega), and it leaves the point outside Omega.  No pattern is dropped."""
    survivors = [p for p in PATTERNS if meets_hypotheses(p)]
    return survivors == [(True, False)] and all(not in_omega for _, in_omega in survivors)


@theorem
def the_four_patterns_are_exactly_the_membership_cases():
    """The four Boolean pairs are distinct, so they are every membership case of one point."""
    return len(set(PATTERNS)) == 4 and len(PATTERNS) == 2**2


# Prints:
#
#     g0952 checked
#
@main
def show_it():
    print("g0952 checked")
