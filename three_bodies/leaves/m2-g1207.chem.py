"""Micro-obligation g1207, ledger row T3-01 for consumer child T3 under parent T.

The exact claim (m1-extract-t3.md, obligation T3-01):

    H: X subset U;  K subset X;  A_K = (U \\ X) union K.
    C: A_K intersection X = K.
    Step: set extensionality.  For x in X, x in A_K iff x in U \\ X or x in K; the
    first is false because x in X, so A_K intersection X = K.

How the claim is carried.  chemlean has no set type, so a set S on the ambient universe U is
carried by its indicator function: for each point x, iS(x) is 1 if x is in S and 0 otherwise.
The point x is arbitrary, so a theorem about the indicators of X, K and A_K is a theorem about
every point, and set extensionality then gives the set identity.  Every point of U is a point
of the ambient set, so iU = 1.  The Boolean law iS * (1 - iS) = 0 is what it means for iS to
be an indicator, not an extra hypothesis about the sets.  Under it:

    X subset U       is  iX <= iU                     (with iU = 1)
    K subset X       is  iK <= iX
    A_K = (U\\X) u K  is  iA = (iU - iX) + iK - (iU - iX) * iK
    A_K n X = K      is  iA * iX = iK

The three lines above are exactly the antecedents of T3-01; the conclusion is exactly its
conclusion.  The Boolean indicator law and iU = 1 are the encoding of "set", not weakenings:
they are the same for every set and are the only way membership at a point can be stated here.

JOINS MADE BY READING: none.  The single proof step is set extensionality, which the ledger
assigns to this micro-obligation, and it is carried out pointwise by the program.  No r.e.
equivalence (dropped as D3/D4 in the ledger), no recursion theory, no Herman/H0/Zariski input,
no A06/A15/composition, no cited source, and no float is used.  No `sorry`.

The finite-universe theorem at the end is a check, not the proof: it walks every subset of a
five-point universe, so it cannot see a case of an infinite U.  It is reported as a check.
"""

from chemlean import *


@theorem
def the_union_of_the_complement_and_the_kind_is_a_set():
    """The set written A_K = (U \\ X) u K has a Boolean indicator whenever X, K do.

    With iU = 1 and iX, iK Boolean, the union indicator
    aA = (iU - iX) + iK - (iU - iX) * iK satisfies aA * (1 - aA) = 0.  So A_K is a set of the
    universe and the pointwise equality of the next theorem is an equality of set indicators.
    """
    iU, iX, iK = unknown("iU"), unknown("iX"), unknown("iK")
    with given(
        iU == 1,
        iX * (1 - iX) == 0,
        iK * (1 - iK) == 0,
    ):
        aA = (iU - iX) + iK - (iU - iX) * iK
        return show(aA * (1 - aA) == 0)


@theorem
def g1207_the_union_restricted_to_x_is_the_kind():
    """T3-01, pointwise for every point of U: with X subset U, K subset X and
    A_K = (U \\ X) u K, the indicator of A_K n X equals the indicator of K.

    The hypotheses are exactly T3-01's:
      iU = 1                 (U is the ambient universe),
      iX <= iU               (X subset U),
      iK <= iX               (K subset X),
      iA == union indicator  (A_K = (U \\ X) u K),
    together with the indicator law iS * (1 - iS) = 0 for X and K.  The conclusion is
    iA * iX = iK, i.e. A_K n X = K by extensionality.

    No desired conclusion appears among the givens: iA * iX = iK is not assumed anywhere, and
    the proof only uses the Boolean law, X subset U and K subset X.
    """
    iU, iX, iK, iA = unknown("iU"), unknown("iX"), unknown("iK"), unknown("iA")
    with given(
        iU == 1,
        iX * (1 - iX) == 0,
        iK * (1 - iK) == 0,
        iX <= iU,
        iK <= iX,
        iA == (iU - iX) + iK - (iU - iX) * iK,
    ):
        return show(iA * iX == iK)


@theorem
def the_identity_holds_on_every_subset_of_a_five_point_universe():
    """A check, not the proof: every pair of subsets X, K of a five-point universe with
    K subset X satisfies ((U \\ X) u K) n X = K.

    There are 2^5 subsets and 3^5 = 243 pairs with K subset X; the loop visits every one.  This
    cannot replace the pointwise theorem, which ranges over every point of an arbitrary U; it
    only confirms that no finite trace of the identity is missing.
    """
    universe = frozenset(range(5))
    subsets = [frozenset(i for i in universe if mask >> i & 1) for mask in range(1 << 5)]
    seen = 0
    for x_set in subsets:
        for k_set in subsets:
            if not k_set <= x_set:
                continue
            a_set = (universe - x_set) | k_set
            if (a_set & x_set) != k_set:
                return False
            seen += 1
    return seen == 3**5
