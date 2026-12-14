"""Micro-obligation g3916, ledger row R-E13 for consumer child R ("Exclude a last outward leg
with no return") under parent B ("Safe and bounded"). See m2-g3916.md.

The exact claim, from m1-extract-r.md row R-E13 and from shard-1.json at gid g3916:

    H: g = |x_i - x_j|;  r = g;  e > 0;  P > 0;  g e <= P;
       8 P / e <= S;  S <= R;  d_ik >= R - r;  d_jk >= R - r.
    C: R >= 8 r;  d_ik > r;  d_jk > r;  d_ik >= 7 R / 8.
    Step: 8 r = 8 g <= 8 P / e <= S <= R; hence R - r >= 7 R / 8 > r, so
    d_ik, d_jk >= R - r >= 7 R / 8 > r.  Checked by show, as
    the_distance_bounds_beyond_a_strict_nearest_pair; order.

The antecedents are stated exactly as above. `g = |x_i - x_j|` is carried with `abs`; chemlean
expands this to a nonnegative square root, and the equality is used only through `r = g`. The
one `example=` names a case that meets all the hypotheses (x_i = x_j = 0, g = r = 0, e = P = 1,
S = R = 8, d_ik = d_jk = 8); it is a consistency witness for the `given` block, not an
assumption and not a step of the proof. `e > 0` is given in an enclosing block only so that the
quotient `8 P / e` in the next `given` is known to be defined; the two blocks together give
exactly the nine antecedents and nothing more.

JOINS MADE BY READING: none. The single step is the order chain above, and the program carries
it out with the existing chemlean proof search (`show`) and no new rule. There is no `sorry`, no
hand join, no cited source, no integral (A06), no trigonometry (A15), no wave-integral
composition, and no float run. The desired conclusion is not hidden among the givens: none of
`R >= 8 r`, `d_ik > r`, `d_jk > r`, `d_ik >= 7 R / 8` appears in a `given` block.
"""

from chemlean import *

x_i, x_j = unknown("x_i"), unknown("x_j")
g, r, e, P, S, R, d_ik, d_jk = (
    unknown(name) for name in ["g", "r", "e", "P", "S", "R", "d_ik", "d_jk"]
)

# A case meeting every hypothesis: the moving bodies coincide (g = r = 0), and the far radius
# sits exactly at the threshold. It witnesses that the `given` block is satisfiable.
A_CASE_MEETING_THE_HYPOTHESES = [
    x_i == 0,
    x_j == 0,
    g == 0,
    r == 0,
    e == 1,
    P == 1,
    S == 8,
    R == 8,
    d_ik == 8,
    d_jk == 8,
]


@theorem
def the_distance_bounds_beyond_a_strict_nearest_pair():
    """R-E13: under the nine exact antecedents, R >= 8 r; d_ik > r; d_jk > r; d_ik >= 7 R / 8.

    The chain is 8 r = 8 g <= 8 P / e <= S <= R, so R >= 8 r (the program writes this as the
    equivalent `8 * r <= R`). With P > 0 and e > 0 also 8 P / e > 0, so R > 0. Then
    7 R / 8 - r = 3 R / 4 + (R / 8 - r) >= 3 R / 4 > 0, because R >= 8 r gives R / 8 >= r. So
    R - r >= 7 R / 8 > r. The two far distances are at least R - r, so both exceed r and d_ik
    is at least 7 R / 8. All four conjuncts are shown for every real value of the unknowns that
    meets the hypotheses; no case is taken by hand and none is dropped.
    """
    # `e > 0` goes first only so that `8 * P / e` below is a defined quotient; it is one of the
    # hypotheses, not an extra one.
    with (
        given(e > 0),
        given(
            g == abs(x_i - x_j),
            r == g,
            P > 0,
            g * e <= P,
            8 * P / e <= S,
            S <= R,
            d_ik >= R - r,
            d_jk >= R - r,
            example=A_CASE_MEETING_THE_HYPOTHESES,
        ),
    ):
        return show(8 * r <= R) and show(d_ik > r) and show(d_jk > r) and show(d_ik >= 7 * R / 8)
