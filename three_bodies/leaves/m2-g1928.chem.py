"""Micro-obligation g1928: the in-plane cross product x T2 - y T1 is 6 x y.

Canonical micro-obligation g1928, serving consumers H2-33 (`H2`, children H21-H24),
H23-E06 (`h23-outer-eccentricity-drift`) and H23-E10
(`h23-torque-integration-by-parts`).  Ledger entry: OMITTED-LEDGER, exact text in
shard-1.json at gid g1928.

Exact hypotheses (both of them, and nothing else):

    T1 = x (15 x^2 - 9),
    T2 = y (15 x^2 - 3).

Exact conclusion:

    x T2 - y T1 = 6 x y.

Single step: factor x y and subtract: (15 x^2 - 3) - (15 x^2 - 9) = 6.  Substituting the two
definitions gives

    x T2 - y T1 = x y (15 x^2 - 3) - x y (15 x^2 - 9) = x y [(15 x^2 - 3) - (15 x^2 - 9)]
                = 6 x y,

where the 15 x^2 terms cancel.

Joins made by reading (no program here checks them): none.  Every step is exact rational
algebra in the two real unknowns x and y, checked by chemlean's own prover.  No source is
cited, no float run is used, there is no definite integral (A06), no trigonometry (A15) and no
wave-integral or other composition with another leaf.  No `sorry` is left.  The two
antecedents are exactly those of the micro-implication, and neither is the desired
conclusion.
"""

from chemlean import *

x, y = unknown("x"), unknown("y")
T1, T2 = unknown("T1"), unknown("T2")


@theorem
def the_cross_product_x_T2_minus_y_T1_is_6xy():
    """For all reals x, y, T1, T2: with T1 = x (15 x^2 - 9) and T2 = y (15 x^2 - 3),

        x T2 - y T1 = 6 x y.

    Substituting the two hypotheses, both terms carry the common factor x y, and the bracket
    in x cancels its 15 x^2 part, leaving x y * 6.  This holds for every x, y, T1, T2 under
    the two hypotheses; there is no case split and no case is dropped.
    """
    with given(x * (15 * x * x - 9) == T1, y * (15 * x * x - 3) == T2):
        return show(x * T2 - y * T1 == 6 * x * y)
