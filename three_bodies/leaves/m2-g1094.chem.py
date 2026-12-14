"""Micro-obligation g1094, consumer S2X-12 under child s2-transversal-exit-section
(parent S2).

Exact hypothesis: real S1 > 0.
Exact conclusion: 0 < S1 < 2 S1.
Single step: multiply S1 > 0 by 1 < 2; the band is nonempty.

The conclusion is a chain in two strict inequalities, so the program shows the
two parts separately and then their conjunction:

    0 < S1          (the hypothesis itself, read left to right)
    S1 < 2 S1       (the hypothesis multiplied by the true strict inequality 1 < 2)

Joins made by reading, which no program here checks:

- None of proof.  S1 is a single real number, and the one step is exact order
  arithmetic over the reals.  The reading of `0 < S1 < 2 S1` as the conjunction
  `0 < S1` and `S1 < 2 S1` is the meaning of a chain of comparisons in the
  micro-obligation, not a theorem about the section.
- No `sorry`, no cited source, no A06 integral, no A15 trigonometry, no
  wave-integral composition, no float.
"""

from chemlean import *

# The one real number of the micro-obligation.  Its only antecedent is S1 > 0.
S1 = unknown("S1")


@theorem
def zero_is_below_S1():
    """Under S1 > 0:  0 < S1.  The left end of the band.

    This is the hypothesis read the other way round.
    """
    with given(S1 > 0):
        return show(0 < S1)  # noqa: SIM300  (the claim is stated as asked)


@theorem
def S1_is_strictly_below_twice_S1():
    """Under S1 > 0:  S1 < 2 S1.  The right end of the band.

    The true strict inequality 1 < 2, multiplied by the positive number S1,
    gives S1 < 2 S1.  This is the single step of the micro-obligation.
    """
    with given(S1 > 0):
        return show(S1 < 2 * S1)


@theorem
def g1094():
    """Under S1 > 0:  0 < S1 < 2 S1, so the band is nonempty.

    The chain is the conjunction of its two strict inequalities.
    """
    with given(S1 > 0):
        return show(0 < S1) and show(S1 < 2 * S1)  # noqa: SIM300  (the claim is stated as asked)
