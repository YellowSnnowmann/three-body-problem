"""Leaf F2-02: `loner` names the leaver of a bound pair (micro-implication).

This file proves exactly one elementary obligation, F2-02 of the child F extraction
ledger `m1-extract-f.md`. It is not a closure of F and changes no other file.

The obligation. Let r be the distance of the pair, R the distance of the leaver from the
centre of the pair, and d the distance from the leaver to one of the pair. With the pair
inside A, the leaver keeping speed w from time t, and the triangle inequality, the squared
distance to the leaver is more than four times the squared distance of the pair, once the
pair has been going for wt > 3 (A + eps). That is what `loner` asks: four times the least
square is below each of the other two.

Hypotheses, exactly the micro-implication antecedents. r, R, d are lengths so r, R, d >= 0;
A, eps are given as >= 0; w, t > 0; r <= A; R >= w t; d >= R - r; w t > 3 (A + eps).
The ledger row lists r <= A, R >= w t, d >= R - r and w t > 3 (A + eps) with A, eps >= 0 and
w, t > 0. It leaves out that r, R, d are lengths, that is, r, R, d >= 0. That omission
matters: without r >= 0 the claim is false. Take A = eps = 0, w = 1, t = 4, r = -10, R = 4,
d = 14. All four listed hypotheses hold, but (14 - 0)^2 = 196 is not above 4 (-10)^2 = 400.
So r >= 0 is a needed antecedent, not an extra assumption. It is the definitional fact that
a distance is not negative, and it is the reading of `r` in the ledger. The proof below uses
only r >= 0 of the three; R >= 0 follows from R >= w t > 0, and d >= 0 is not needed.

Step. d - eps >= w t - r - eps > 3 (A + eps) - (A + eps) = 2 (A + eps) >= 2 (r + eps) >= 0.
Squaring a nonnegative quantity larger than another nonnegative one keeps the order, so
(d - eps)^2 > 4 (r + eps)^2.

Route. `show` only, with one product hint for the squaring. No sorry, no open reduction, no
cited source, no read-only hand join, no A06/A15/composition dependency, no float.

Sources read. `three_bodies/the_loner_is_found.chem.py` (the statement and its `loner`
reading), `three_bodies/leaves/m1-extract-f.md` (row F2-02), and chemlean's
`docs/specs/language.md` and `docs/specs/every-case.md` (for `unknown`, `given`, `show`).
No paper was read and nothing here rests on one.
"""

from chemlean import *


@theorem
def loner_names_the_leaver_of_a_bound_pair():
    """With r <= A, R >= w t, d >= R - r and w t > 3 (A + eps), all lengths >= 0, the
    squared distance d - eps to the leaver is above 4 (r + eps)^2, the squared distance of
    the pair. Then `loner`, which wants four times the least square below the other two,
    names this leaver.

    The chain is d - eps >= w t - r - eps > 3 (A + eps) - (A + eps) = 2 (A + eps)
    >= 2 (r + eps) >= 0; squaring keeps the strict order.
    """
    pair, far, off = (unknown(x, "m") for x in ("r", "R", "d"))
    size, error = unknown("A", "m"), unknown("eps", "m")
    speed, time = unknown("w", "m/s"), unknown("t", "s")
    with given(
        pair >= 0,
        size >= 0,
        error >= 0,
        speed > 0,
        time > 0,
        pair <= size,
        far >= speed * time,
        off >= far - pair,
        speed * time > 3 * (size + error),
    ):
        clear = show(off - error > 2 * (pair + error))
        return (
            show(
                (off - error) ** 2 > 4 * (pair + error) ** 2,
                using=[(off - error - 2 * (pair + error)) * (off - error + 2 * (pair + error)) > 0],
            )
            and clear
        )
