"""Micro-obligation g1725: the maxima of two consecutive nodes differ by at most 7/5.

Canonical micro-obligation **g1725**, consumers child `H5` row **H5-27** and child
`h5-hyperbolic-max-step` row **HMS-03**.  Ledger entry: undefined; the exact statement is the one
supplied with this leaf, and it is row HMS-03 of
[`m1-extract-h5-hyperbolic-max-step.md`](m1-extract-h5-hyperbolic-max-step.md).

Exact hypotheses (all of them, and nothing else):

    a > 0;
    G >= a;
    G <= 1/8;
    th > 0;
    th <= 1/8;
    Mn > 0;
    eps >= 0;
    eps <= th * a * Mn;
    Mn >= (1 - 2*G) * Mp - eps.

Exact conclusion:

    Mp <= 7*Mn/5.

Single step (as in the ledger):

    Mp <= (Mn + eps)/(1 - 2G) <= (Mn + Mn/64) * (4/3) < 7*Mn/5.

WHAT THIS FILE PROVES
  * `g1725`: the micro-obligation itself, under exactly the nine antecedents above, giving
    `Mp <= 7*Mn/5`.  It is proved directly by chemlean's own proof search over the reals; no
    other theorem and no other leaf is used.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational instance that
    meets every antecedent and the conclusion, so the antecedent set is not empty.

HOW THE SINGLE STEP GOES
  From `G <= 1/8`, `1 - 2G >= 3/4 > 0`.  From `a <= G <= 1/8` and `th <= 1/8`,
  `th*a <= 1/64`, so `eps <= th*a*Mn <= Mn/64`.  Rearranging the last antecedent gives
  `(1 - 2G)*Mp <= Mn + eps <= Mn + Mn/64`.  Dividing by the positive `1 - 2G` and bounding
  `1/(1 - 2G)` by `4/3` gives `Mp <= (65/64)*(4/3)*Mn = (65/48)*Mn`, and `65/48 < 7/5` because
  `65*5 = 325 < 336 = 7*48`.  There is no case split, so no case is dropped.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close child `H5` or `h5-hyperbolic-max-step`.  It is the scalar comparison of
    two consecutive maxima; the dynamical joins J1 and J2 of the child stay open.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, and no float.  No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

Joins made by reading: none.  The whole claim is exact real algebra and order arithmetic checked
by chemlean.
"""

from chemlean import *

# The six quantities the claim names.  They are free real unknowns; the only facts about them
# are the nine antecedents written in `given` in `g1725` below.
a = unknown("a")
G = unknown("G")
th = unknown("th")
Mn = unknown("Mn")
Mp = unknown("Mp")
eps = unknown("eps")


@theorem
def g1725():
    """a > 0, G >= a, G <= 1/8, th > 0, th <= 1/8, Mn > 0, eps >= 0,
    eps <= th*a*Mn and Mn >= (1 - 2G)*Mp - eps  ==>  Mp <= 7*Mn/5.

    The exact conclusion of g1725, the comparison of two consecutive maxima.  The antecedent
    `G >= a` is written `a <= G` below; it is the same proposition.  Rearranging the last
    antecedent gives `(1 - 2G)*Mp <= Mn + eps`; the noise bound gives `eps <= Mn/64`; the
    denominator bound gives `1 - 2G >= 3/4 > 0`.  Dividing,
    `Mp <= (Mn + Mn/64)*(4/3) = (65/48)*Mn < (7/5)*Mn`.  Shown for every real solution; no case
    is taken by hand and none is dropped.
    """
    with given(
        a > 0,
        a <= G,
        G <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        Mn > 0,
        eps >= 0,
        eps <= th * a * Mn,
        Mn >= (1 - 2 * G) * Mp - eps,
    ):
        return show(Mp <= 7 * Mn / 5)


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# a = G = th = 1/8, Mn = 1, Mp = 1, eps = 0.  Then a > 0, a <= G (equal), G <= 1/8, th > 0,
# th <= 1/8, Mn > 0, eps >= 0, eps = 0 <= th*a*Mn = 1/64, and
# Mn = 1 >= (1 - 2G)*Mp - eps = (3/4)*1 - 0 = 3/4.  The conclusion
# Mp = 1 <= 7*Mn/5 = 7/5 holds.  Every antecedent is met, so the implication is not vacuous.

A0, G0, TH0, MN0, MP0, EPS0 = 1 / 8, 1 / 8, 1 / 8, 1, 1, 0


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact rational instance a = G = th = 1/8, Mn = 1, Mp = 1, eps = 0."""
    return (
        A0 > 0
        and A0 <= G0
        and G0 <= 1 / 8
        and TH0 > 0
        and TH0 <= 1 / 8
        and MN0 > 0
        and EPS0 >= 0
        and EPS0 <= TH0 * A0 * MN0
        and MN0 >= (1 - 2 * G0) * MP0 - EPS0
        and MP0 <= 7 * MN0 / 5
    )


@main
def run():
    print("m2-g1725: H5-27 / HMS-03, two consecutive maxima differ by at most 7/5")
    print("given a>0, G>=a, G<=1/8, th>0, th<=1/8, Mn>0, eps>=0, eps<=th*a*Mn,")
    print("      Mn >= (1-2G)*Mp - eps; checked Mp <= 7*Mn/5 for every real solution.")
