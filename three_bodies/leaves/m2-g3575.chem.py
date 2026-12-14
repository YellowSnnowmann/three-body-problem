"""Micro-obligation g3575 for consumers O1-03 (child O) and O1-11 (child O1).

The exact claim, transcribed from the shard task:

    H: S1 >= 1;  lam > 1;  a >= 0;  S1*(lam-1)*j >= B + a.
    C: S1*(1 + (lam-1)*j) - a > B.
    Step: subtract B; left side minus B is S1 + (S1*(lam-1)*j - (B + a)) >= 1 > 0.

The ledger entry for this obligation is undefined in this worktree; the claim above is the
implication stated in the task, and nothing is added to it.  The task's one-line regrouping of
the difference is corrected below: see the note at the end of the docstring.

This is elementary exact order arithmetic.  Expanding the conclusion and subtracting B gives

    S1*(1 + (lam-1)*j) - a - B  =  S1 + [S1*(lam-1)*j - (B + a)],

because the `-a` of the left side cancels `-a` of `-(B + a)`.  The bracket is nonnegative by
the last hypothesis and `S1 >= 1`, so the difference is at least 1 and the conclusion holds.

Joins made by reading (no program checks them): none.  Every step is exact polynomial and
order arithmetic over the five real unknowns `S1`, `lam`, `j`, `B` and `a`.  There is no flow,
no normal form, no remainder estimate, no cited source, no integral (A06), no trigonometry
(A15) and no wave-integral or other composition.  No float is used: the unknowns are exact
reals and every coefficient is a whole number.  The antecedents of the implication are exactly
the four `given` facts of the main theorem; the desired conclusion is not among them.

The task's single step writes the difference as
`(S1*(lam-1)*j-(B+a)) + a + (S1-1)`.  Expanding that expression gives
`S1*(lam-1)*j - B + S1 - 1`, which differs from the true difference
`S1*(lam-1)*j - B + S1 - a` by `a - 1`.  The claim itself is true and is proved here from the
exact four hypotheses with the correct regrouping above; only the task's illustrative
regrouping is off.  Nothing is weakened and no hypothesis is changed.
"""

from chemlean import *

# One unknown for each symbol of the obligation.  `unknown(name)` is an exact real.  None is
# declared with a sign side condition: the only sign facts are the three `given` inequalities,
# so no positivity of `j` or `B` is assumed.  The Python name `aa` carries the symbol `a`.
S1 = unknown("S1")
lam = unknown("lam")
jj = unknown("j")
B = unknown("B")
aa = unknown("a")


@theorem
def the_peak_bound_passes_any_target():
    """S1 >= 1, lam > 1, a >= 0, S1 (lam - 1) j >= B + a give S1 (1 + (lam-1) j) - a > B.

    Subtracting B and regrouping gives `S1 + (S1 (lam-1) j - (B + a))`.  The bracket is
    nonnegative by the fourth hypothesis, and `S1 >= 1`, so the sum is at least 1.  This is
    the single step of the obligation, under exactly its four hypotheses.
    """
    with given(
        S1 >= 1,
        lam > 1,
        aa >= 0,
        S1 * (lam - 1) * jj >= B + aa,
        example=[S1 == 2, lam == 2, jj == 3, B == 2, aa == 1],
    ):
        return show(S1 * (1 + (lam - 1) * jj) - aa > B)


@theorem
def g3575():
    """The micro-obligation under its exact antecedents: S1 (1 + (lam-1) j) - a > B.

    The hypotheses are exactly the four of the micro-implication: `S1 >= 1`, `lam > 1`,
    `a >= 0`, and `S1 (lam-1) j >= B + a`.  The conclusion is obtained by
    `the_peak_bound_passes_any_target` under the same four facts, with no added side
    condition on `j` or `B`.
    """
    with (
        given(S1 >= 1),
        given(lam > 1),
        given(aa >= 0),
        given(S1 * (lam - 1) * jj >= B + aa),
    ):
        return show(
            S1 * (1 + (lam - 1) * jj) - aa > B,
            using=[the_peak_bound_passes_any_target],
        )
