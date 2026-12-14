"""Micro-obligation g3420, ledger row H71-E06 for consumer child "H71 under H7"
(id H71-E06). See m2-g3420.md.

The exact claim, from row H71-E06 of m1-extract-h71.md and from shard-1.json at gid g3420:

    H: R > 0;  V2 = abs(V)^2;  B = V2/2 - K/R.
    C: R*V2 - 2*K = 2*R*B,  where V2 = |V|^2.
    Step: multiply B = V2/2 - K/R by 2R: 2RB = R*V2 - 2K.

The antecedents are stated exactly as above, and nothing else is assumed. Chemlean has no
vector type, so the velocity appears through the one real `V` and its squared norm `V2`.
For a real `V`, `abs(V)^2` takes every value in [0, inf), which is exactly the set of values
`|V|^2` takes as the velocity vector ranges over R^3; the identity uses the velocity only
through `V2`, so no value of `V2` and no case of the conclusion is lost by this spelling.

`R > 0` is given first only so that the quotient `K/R` in `B = V2/2 - K/R` is known to be
defined; it is one of the three hypotheses, not an extra one. The one
`example=` names a case meeting all the hypotheses (V = 0, V2 = 0, R = K = 1, B = -1); it is
a consistency witness for the `given` block, not an assumption and not a step of the proof.

JOINS MADE BY READING: none. The single step is exact ring algebra on the three equations,
carried out by the existing chemlean proof search (`show`) with no new rule. There is no
`sorry`, no hand join, no cited source, no integral (A06), no trigonometry (A15), no
wave-integral composition, and no float run. The desired conclusion is not hidden among the
givens: `R*V2 - 2*K = 2*R*B` is not one of them, and neither `2*R*B = R*V2 - 2*K` nor any
equation implying it on its own is given.
"""

from chemlean import *

V, V2, R, K, B = (unknown(name) for name in ("V", "V2", "R", "K", "B"))

# A case that meets every hypothesis: the velocity is zero, the radius is one, and the
# specific energy is B = V2/2 - K/R = 0 - 1 = -1. It witnesses that the `given` block is
# satisfiable; it is not an assumption and supplies no step.
A_CASE_MEETING_THE_HYPOTHESES = [
    V == 0,
    V2 == 0,
    R == 1,
    K == 1,
    B == -1,
]


@theorem
def outer_energy_identity_from_the_specific_energy():
    """H71-E06: under R > 0, V2 = abs(V)^2 and B = V2/2 - K/R, R*V2 - 2*K = 2*R*B.

    Multiply B = V2/2 - K/R by 2R. With R > 0 (so R != 0), 2R*(V2/2) = R*V2 and
    2R*(K/R) = 2K, giving 2R*B = R*V2 - 2K. The conclusion is this equation read the other
    way. Both sides are shown for every real value of the unknowns that meets the three
    hypotheses; no case is taken by hand and none is dropped.
    """
    # `R > 0` goes first only so that `K / R` below is a defined quotient; it is one of the
    # hypotheses, not an extra one. `abs(V) ** 2 == V2` is the hypothesis `V2 = abs(V)^2` with
    # its sides swapped, to satisfy the repository's ruff Yoda-condition rule.
    with (
        given(R > 0),
        given(
            abs(V) ** 2 == V2,
            B == V2 / 2 - K / R,
            example=A_CASE_MEETING_THE_HYPOTHESES,
        ),
    ):
        doubled = 2 * R * B == R * V2 - 2 * K
        show(doubled)
        return show(R * V2 - 2 * K == 2 * R * B, using=[doubled])
