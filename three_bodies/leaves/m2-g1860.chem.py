"""Micro-obligation g1860 for consumer A7E-05 (child a7-section-propagation).

Exact hypotheses: Phi(x0) is in B; B is inside the interior of Omega.
Exact conclusion: Phi(x0) is in Omega.
Single step: the interior of Omega is inside Omega; membership transfers along a subset.

How the claim is carried.  chemlean has no set type, so a set S at a point y is carried by its
indicator iS(y): 1 if y is in S, 0 otherwise.  At the single point y = Phi(x0) write

    iB = [Phi(x0) in B],
    iI = [Phi(x0) in int(Omega)],     the interior of Omega,
    iO = [Phi(x0) in Omega],

each a Boolean 0/1 quantity.  Then the two antecedent sets read

    Phi(x0) in B                       is  iB == 1,
    B inside the interior of Omega     is  iB <= iI      (iB <= indicator of int(Omega)),

and the conclusion reads

    Phi(x0) in Omega                   is  iO == 1.

The single step has two parts, both carried by indicators:

    int(Omega) inside Omega            is  iI <= iO      (true for every set, a definition);
    membership transfers along a subset is  iB == 1 and iB <= iS give iS == 1.

The interior inclusion iI <= iO is not a hypothesis about B or Omega: for any set S, int(S) is
inside S, so the indicator of int(S) is at most the indicator of S, for every set and every
point.  The indicator law iS * (1 - iS) == 0 is likewise what it means for iS to be the
indicator of a set.  Neither is an added antecedent.  The inclusion `B inside int(Omega)` is a
statement about every point; the theorems take its instance at the single point Phi(x0)
(universal elimination, the meaning of a set inclusion), which is the step the obligation names.
No desired conclusion sits in the givens: iO == 1 is not assumed.  It follows only after the
first inclusion iB <= iI carries membership from B to int(Omega), and the definitional inclusion
iI <= iO carries it on to Omega.

JOINS MADE BY READING (no program checks them): none beyond the definitions of subset, interior
and indicator, which are the meaning of the hypotheses and the conclusion, and the derivation of
the pointwise instance of the set inclusions at y = Phi(x0).  No float, no `sorry`, no cited
source, no A06 integral, no A15 trigonometry, no wave-integral composition, and no other leaf.
"""

from chemlean import *


@theorem
def membership_transfers_into_the_interior():
    """The first subset transfer: from iB == 1 (Phi(x0) in B) and iB <= iI (B inside the
    interior of Omega, at Phi(x0)), conclude iI >= 1, i.e. Phi(x0) is in the interior.

    The pointwise inclusion iB <= iI together with iB == 1 reads 1 <= iI.  This is membership
    crossing from B into the interior of Omega; no indicator law is needed for it.
    """
    iB, iI = unknown("iB"), unknown("iI")
    with given(iB == 1, iB <= iI):
        return show(iI >= 1)


@theorem
def membership_transfers_along_the_subset():
    """The single step, in its direct form: from iB == 1, iB <= iI and iI <= iO, iO >= 1.

    The hypothesis iB <= iI is `B inside the interior of Omega` at Phi(x0).  The definitional
    inclusion iI <= iO is `the interior of Omega is inside Omega`.  The two transfers compose:
    1 = iB <= iI <= iO, so 1 <= iO.  This is membership crossing from B, through int(Omega),
    into Omega.
    """
    iB, iI, iO = unknown("iB"), unknown("iI"), unknown("iO")
    with given(iB == 1, iB <= iI, iI <= iO):
        return show(iO >= 1)


@theorem
def the_point_is_in_Omega():
    """The obligation: from the two antecedents and the definitional inclusion, conclude
    iO == 1, i.e. Phi(x0) is in Omega.

    Antecedents, exactly the micro-implication's: `Phi(x0) in B` is iB == 1, and `B inside the
    interior of Omega` is iB <= iI at Phi(x0).  The definitional inclusion `int(Omega) inside
    Omega` is iI <= iO.  Conclusion `Phi(x0) in Omega` is iO == 1.  The transfer gives iO >= 1;
    the indicator law iO*(1 - iO) == 0 says iO is 0 or 1; together they leave only iO == 1.
    Nothing else is assumed, and iO == 1 is not among the givens.
    """
    iB, iI, iO = unknown("iB"), unknown("iI"), unknown("iO")
    with given(
        iO * (1 - iO) == 0,
        iB == 1,
        iB <= iI,
        iI <= iO,
        example=[iB == 1, iI == 1, iO == 1],
    ):
        return show(iO == 1)


@theorem
def the_two_inclusions_compose():
    """The single step at the level of sets: from iB <= iI (B inside int(Omega)) and iI <= iO
    (int(Omega) inside Omega), conclude iB <= iO (B inside Omega).

    This is transitivity of subset, stated pointwise.  It is the composed inclusion the
    membership transfer crosses; the theorem above is its use at the one point Phi(x0) with
    iB == 1.
    """
    iB, iI, iO = unknown("iB"), unknown("iI"), unknown("iO")
    with given(iB <= iI, iI <= iO):
        return show(iB <= iO)


@theorem
def dropping_membership_in_B_admits_a_point_outside_Omega():
    """Control: the hypothesis `Phi(x0) in B` (iB == 1) is load bearing.

    Take iB = 0, iI = 0, iO = 0.  Both inclusions hold (0 <= 0 <= 0), the interior inclusion
    holds, and every indicator is Boolean, yet iO = 0 != 1: the point is not in Omega.  Without
    iB == 1 the inference fails.
    """
    iB = exact("0")
    iI = exact("0")
    iO = exact("0")
    return (
        iB * (1 - iB) == 0
        and iI * (1 - iI) == 0
        and iO * (1 - iO) == 0
        and iB <= iI
        and iI <= iO
        and iB != 1
        and iO != 1
    )


@theorem
def dropping_the_inclusion_admits_a_point_outside_Omega():
    """Control: the hypothesis `B inside the interior of Omega` (iB <= iI) is load bearing.

    Take iB = 1, iI = 0, iO = 0.  Then iB == 1 holds and the interior inclusion iI <= iO holds
    (0 <= 0), but iB <= iI is false (1 <= 0 fails), and iO = 0 != 1.  Without the inclusion the
    point need not be in Omega.
    """
    iB = exact("1")
    iI = exact("0")
    iO = exact("0")
    return (
        iB * (1 - iB) == 0
        and iI * (1 - iI) == 0
        and iO * (1 - iO) == 0
        and iB == 1
        and iI <= iO
        and not (iB <= iI)
        and iO != 1
    )


# --- Finite check: the eight membership patterns of the single point.  This is evidence, not
# the proof: the indicator theorems above range over every real iB, iI, iO in {0, 1}, hence
# every membership case, while this loop only walks the eight concrete Boolean patterns.

PATTERNS = tuple(
    (in_b, in_interior, in_omega)
    for in_b in (False, True)
    for in_interior in (False, True)
    for in_omega in (False, True)
)


def meets_hypotheses(pattern):
    """At Phi(x0): in B; B inside int(Omega) (so in B implies in int(Omega)); and the
    definitional inclusion int(Omega) inside Omega (so in int(Omega) implies in Omega)."""
    in_b, in_interior, in_omega = pattern
    return in_b and (not in_b or in_interior) and (not in_interior or in_omega)


@theorem
def every_pattern_meeting_both_hypotheses_has_the_point_in_Omega():
    """Check over all 2^3 = 8 membership patterns: the only pattern meeting both hypotheses is
    (in B, in the interior of Omega, in Omega), and it leaves the point in Omega.  No pattern is
    dropped."""
    survivors = [p for p in PATTERNS if meets_hypotheses(p)]
    return survivors == [(True, True, True)] and all(in_omega for _, _, in_omega in survivors)


@theorem
def the_eight_patterns_are_exactly_the_membership_cases():
    """The eight Boolean triples are distinct, so they are every membership case of one point."""
    return len(set(PATTERNS)) == 8 and len(PATTERNS) == 2**3


# Prints:
#
#     g1860 checked
#
@main
def show_it():
    print("g1860 checked")
