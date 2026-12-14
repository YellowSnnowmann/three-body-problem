"""Micro-obligation g2239 for consumer P2-19 of child P2 ("Certify equality at the escape
threshold"), leaf b4-p-parabolic-b2-computable-separation-equivalence. See m2-g2239.md.

The exact claim, from the micro-obligation ledger at gid g2239:

    H: L > 0;  e > 0;  |v1 - v2| <= L |d1 - d2|;  |d1 - d2| <= e / L.
    C: |v1 - v2| <= e.
    Step: |v1 - v2| <= L |d1 - d2| <= L (e / L) = e.

The antecedents are stated exactly as above and nothing more. `L > 0` and `e > 0` are the
first two; the two inequalities are the rest. `L > 0` sits in an enclosing `with given(...)`
only so that the quotient `e / L` in the inner `given` block is known to be defined; the two
blocks together are exactly the four antecedents. The `example=` names a case that meets all
of them (L = e = 1, v1 = v2 = d1 = d2 = 0); it is a consistency witness for the `given`
block, not an assumption and not a step of the proof.

JOINS MADE BY READING: none. The single step is the order chain above. The program carries it
out with the existing chemlean proof search (`show`) and no new rule: multiply
`|d1 - d2| <= e / L` by the positive `L`, then substitute `L (e / L) = e` and chain through
`|v1 - v2| <= L |d1 - d2|`. There is no `sorry`, no hand join, no cited source, no integral
(A06), no trigonometry (A15), no composition dependency, and no float run. The desired
conclusion is not hidden among the givens: `|v1 - v2| <= e` does not appear in a `given`
block.
"""

from chemlean import *

v1, v2, d1, d2 = (unknown(name) for name in ("v1", "v2", "d1", "d2"))
L, e = unknown("L"), unknown("e")

# A case meeting every hypothesis: the two pairs coincide, so both differences are zero, and
# the distance error 0 is inside the allowed e / L = 1. It witnesses that the `given` block is
# satisfiable.
A_CASE_MEETING_THE_HYPOTHESES = [
    L == 1,
    e == 1,
    v1 == 0,
    v2 == 0,
    d1 == 0,
    d2 == 0,
]


@theorem
def a_lipschitz_bound_and_a_close_pair_give_a_close_value():
    """P2-19: L > 0, e > 0, |v1 - v2| <= L |d1 - d2| and |d1 - d2| <= e / L give |v1 - v2| <= e.

    The chain is |v1 - v2| <= L |d1 - d2| <= L (e / L) = e. Multiplication by the positive
    L keeps the order, and L (e / L) = e because L > 0. Both `abs` terms are carried with
    chemlean's `abs`; the proof uses only the two bounds, never the sign of any difference.
    No case is taken by hand and none is dropped: the statement holds for every real value of
    the six unknowns that meets the four antecedents.
    """
    # `L > 0` goes in the enclosing block so that `e / L` below is a defined quotient; it is an
    # antecedent, not an extra one. The two blocks together are exactly the four antecedents.
    with (
        given(L > 0, e > 0),
        given(
            abs(v1 - v2) <= L * abs(d1 - d2),
            abs(d1 - d2) <= e / L,
            example=A_CASE_MEETING_THE_HYPOTHESES,
        ),
    ):
        return show(abs(v1 - v2) <= e)


@main
def report():
    print("1 theorem proved by exact arithmetic.")
    print("No sorry. No float. No case dropped.")
