"""Leaf m2-g2357: the target scale S^n dominates S^2 at the fixed index n = 3.

Micro-obligation g2357, for consumer H71-E12 (child H71, "Reach any fixed power of
the launch radius in one circuit", under parent H7).  Ledger entry: OMITTED-LEDGER;
the exact text is in shard-1.json at gid g2357, and the row is H71-E12 of
m1-extract-h71.md.

Exact hypotheses, exactly those of the micro-implication:

  S > 1,   n = 3   (the row also calls the instance n = 2 trivial).

Exact conclusion:

  S^2 <= S^n.

Single step, the one in row H71-E12:

  S^n = S^2 * S^(n-2) and S^(n-2) >= 1.

The index n is fixed at 3, as the ledger asks ("concrete fixed n only"): it is bound
to the whole number 3 in the program, so S^n, S^2 * S^(n-2) and S^(n-2) are the
concrete powers S^3, S^2 * S and S^1.  The general "each fixed n > 1" schema is
dropped (D-H71-13).  At n = 3 the single step is S^3 = S^2 * S and S^1 = S >= 1: the
exponent arithmetic is 3 = 2 + (3 - 2).  Since S^2 >= 0, multiplying S >= 1 by S^2
gives S^3 >= S^2.  The program checks the identity S^n == S^2 * S^(n-2), the power
S^(n-2) == S, the lower bound S >= 1, the sign S^2 >= 0, and then the conclusion
S^2 <= S^n, all under exactly the one given S > 1.

The antecedent "n = 3" is the concrete value of the index, not a hypothesis about a
live real variable: chemlean's powers take whole-number exponents only, and the
whole number is bound here to 3.  No case is split off and none is dropped; the
instance n = 2 is the reflexive S^2 <= S^2, which the row calls trivial.

Joins made by reading (no program here checks them): none.  S is read as a real.
The meaning of S elsewhere (the launch radius scale) is not used, and nothing rests
on it.  No source is used, no float is used, no A06 integral or A15 trigonometry is
used, and this file does not lean on another leaf or on a composition.  No `sorry`.
"""

from chemlean import *

n = 3
S = unknown("S")


@theorem
def g2357():
    """S > 1 gives S^2 <= S^n at the fixed index n = 3.

    The single step of row H71-E12 at n = 3: S^n = S^2 * S^(n-2), S^(n-2) = S >= 1,
    so with S^2 >= 0 the product S^2 * S^(n-2) is at least S^2 * 1 = S^2.  Both the
    exponent identity and the order step are checked under the one given S > 1.
    """
    with given(S > 1):
        show(S**n == S**2 * S ** (n - 2))
        show(S ** (n - 2) == S)
        show(S >= 1)
        show(S**2 >= 0)
        return show(S**2 <= S**n)  # noqa: SIM300 (kept in the micro-obligation's order)
