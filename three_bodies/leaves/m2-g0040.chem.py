"""Leaf m2-g0040: the height of `p/Q` is at most `R^H`.

Canonical micro-obligation g0040.  Consumer R3G-09, the child
`r3-grid-approximation` of node R.  The height bound used there
(`three_bodies/leaves/r3-grid-approximation.md`, section 4, theorem
`grid_height_bound`) says an entry `p_i/Q` has height at most `R^H`.  With the
note-123 height, `height(p/Q) <= max(|p|, Q)`, the last step is arithmetic: each
of `|p|` and `Q` is at most `R^H`, so their maximum is too, and anything below
the maximum is below `R^H`.

Exact hypotheses of the micro-implication, and nothing else:

    height(p/Q) <= max(|p|, Q)
    |p|          <= R^H
    Q            <= R^H

Exact conclusion:

    height(p/Q) <= R^H

No sign is assumed of `R^H`.  The real `R^H` is positive, but the implication
holds for every real bound: the two set bounds already give it, and a negative
bound would make both hypotheses unsatisfiable anyway.  So `R^H` is carried as a
single plain unknown, named for its value, without a hidden positivity
assumption.

Joins made by reading (no program checks them): none.  Every step is exact
rational arithmetic on the unknowns below; the maximum is split by chemlean's
own case rule.  No source is used, no float is used, and no other leaf is used.
"""

from chemlean import *

# The four quantities the claim names.  Nothing is assumed of them here; the
# three antecedents are written as `given` below, exactly as stated.
p = unknown("p")
Q = unknown("Q")
B = unknown("R^H")
h = unknown("height p over Q")


@theorem
def the_height_of_p_over_q_is_at_most_r_to_the_h():
    """Given `h <= max(|p|, Q)`, `|p| <= R^H` and `Q <= R^H`, show `h <= R^H`.

    The maximum of two numbers each at most `R^H` is at most `R^H`: on either
    side of the case split, the larger of `|p|` and `Q` is one of the two, and
    that one is at most `R^H`.  With `h <= max(|p|, Q)`, `h <= R^H`.
    """
    with given(h <= max(abs(p), Q), abs(p) <= B, Q <= B):
        return show(h <= B)
