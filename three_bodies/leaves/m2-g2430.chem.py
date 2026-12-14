"""Micro-obligation g2430: the pair-energy bound is at most half the clearance.

Consumer B4A2-13 under child `b4-m1-margin-a2-margin-iff-bounded-diameter`.
Ledger entry: undefined.

The exact claim, with `S^{3/2}` written as the positive quantity `S32`:

    H: eps_0 <= K_eps / S^{3/2};
       2 K_eps / delta <= S^{3/2};
       K_eps > 0;  delta > 0;  S^{3/2} > 0.
    C: eps_0 <= delta / 2.
    Single step: eps_0 <= K_eps/S^{3/2} <= K_eps/(2 K_eps/delta) = delta/2.

`S^{3/2}` enters only through its positivity and the two bounds, so the program carries
it as one positive unknown `S32`.  chemlean has no symbolic fractional power, and the
single step uses no relation between `S32` and a base `S`; the name is the exact
antecedent of the micro-implication, not an extra assumption.

JOINS MADE BY READING: `S32` stands for `S^{3/2}`; this is a naming, not a step.  No other
join.  No `sorry`, no hand join, no cited source, no A06/A15/composition dependency, no
float, no weakening, and no case is dropped.  The desired conclusion is not among the
givens.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication.  `S32` is the positive quantity
# S^{3/2}; positivity is one of the hypotheses, not an added assumption.
eps_0 = unknown("eps_0")
K_eps = unknown("K_eps")
delta = unknown("delta")
S32 = unknown("S^ 3 over 2 braced")


@theorem
def g2430_the_pair_energy_is_at_most_half_the_clearance():
    """Under the five exact antecedents, eps_0 <= delta / 2.

    From the first bound, eps_0 <= K_eps/S32.  The second bound and the positivity of
    `2 K_eps/delta` invert to 1/S32 <= delta/(2 K_eps), and multiplying by K_eps > 0
    gives K_eps/S32 <= delta/2.  Chaining, eps_0 <= K_eps/S32 <= delta/2.  Every
    quantity is a real unknown, so the statement holds for every value meeting the
    hypotheses; no case is taken by hand and none is dropped.
    """
    with (
        given(S32 > 0, delta > 0, K_eps > 0),
        given(
            eps_0 <= K_eps / S32,
            2 * K_eps / delta <= S32,
        ),
    ):
        return show(eps_0 <= delta / 2)
