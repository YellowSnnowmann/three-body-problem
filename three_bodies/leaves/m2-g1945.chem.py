"""Leaf m2-g1945: the Herman strip bound is below 0.0081, and 0.0081 is below d.

Micro-obligation g1945, for consumer H43H-08
(`h43-herman-hypotheses-and-separation`; the scalar step recorded inside
`the_graph_lies_inside_the_strip` in that consumer's chem proof file).

Hypotheses, exactly those of the micro-implication:
  G > 0;
  G <= 1/2;
  d = 1.

Conclusion:
  0.0162 * G <= 0.0081 and 0.0081 < d.

Single step: G <= 1/2 gives 0.0162 * G <= 0.0081 (multiplication by the positive exact
constant 0.0162 preserves the inequality, and 0.0162 * (1/2) = 0.0081 exactly);
0.0081 < 1 = d.

Joins made by reading (no program here checks them): none. The program proves the whole
implication with chemlean's exact rational arithmetic. There is no hand join, no cited
source, no float, no A06/A15/composition dependency, and no hidden desired conclusion: the
only antecedents are the three above. The decimals are written as `exact(...)`, so they are
exact rationals (0.0162 = 81/5000, 0.0081 = 81/10000, 0.0162 * 1/2 = 0.0081) and not floats.
"""

from chemlean import *

G, d = unknown("G"), unknown("d")


@theorem
def the_strip_bound_is_at_most_0081_and_0081_is_below_d():
    """g1945 in full.

    From G <= 1/2, multiplying by the positive exact 0.0162 gives 0.0162 * G <= 0.0081,
    because 0.0162 * (1/2) = 0.0081 exactly. From d = 1, 0.0081 < 1 = d. Both conclusions
    hold for every G, d satisfying the three hypotheses.
    """
    with given(G > 0, exact("1/2") >= G, d == 1):
        return show(exact("0.0162") * G <= exact("0.0081")) and show(exact("0.0081") < d)
