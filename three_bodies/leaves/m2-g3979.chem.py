"""g3979: the Lemma A smallness entry  eps * p^(-3 k) <= 1  at  k = 8, N = 4.

Canonical micro-obligation g3979, as extracted by m1-extract-h41-averaged-closeness-c8.md
(row H41C-07).  It serves the child h41-averaged-closeness-c8 (leaf for H41, recorded
under parent H4).  Exact hypotheses: p > 0, p <= 1; n = 37, kappa = 6, N = 4.
Exact conclusion: p^(4 + 27) * p^-24 = p^7 and p^7 <= 1.

Read the conclusion as the row it serves.  The exact return map of the normalized
system enters with  eps = p^(n - kappa), and Lemma A (section 5) needs
eps * p^(-3 k) <= 1.  At k = 8 the loss is 3 k = 24, and at N = 4 the exact exponent
is n - kappa = 37 - 6 = 31 = 4 + 27.  So the left side is p^31 * p^-24 = p^7, and
0 < p <= 1 makes it at most 1.  The single step is the exponent subtraction
31 - 24 = 7 and the monotonicity of p^7 on 0 < p <= 1.

What this program checks, exactly, under the stated assumptions:
  * `g3979`: under p > 0 and p <= 1,  p^(4 + 27) * p^-24 = p^7  and  p^7 <= 1.
    Positivity is what makes the negative power legal (p != 0); p <= 1 is what makes
    the seventh power no larger than 1.
  * `the_exponents_of_this_row_add_up`: the whole-number bookkeeping of the same row,
    with no assumption:  37 - 6 = 4 + 27  and  31 - 24 = 7.  This records that the
    numbers n = 37, kappa = 6, N = 4 are the ones in the statement, and that no other
    case is being proved.

What this program does NOT claim:
  * It does not produce the return map, the flow, the normal form, the remainder
    bound, or the C^8 estimate.  Those are the read-only joins R1 to R5 and the hand
    analysis of the child; they are dropped in the ledger and none of them is used
    here.  This file checks only the scalar smallness entry, exactly as extracted.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15),
    no wave-integral composition, and no float.  Every number is an integer exponent
    or a whole number.
  * No join is made by reading: the only antecedents are p > 0 and p <= 1.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *


@theorem
def g3979():
    """p > 0, p <= 1  ==>  p^(4 + 27) * p^-24 = p^7  and  p^7 <= 1.

    4 + 27 = 31, and 31 - 24 = 7, so the product of powers is p^7 (p > 0 lets the
    exponents be subtracted).  Then 0 < p <= 1 gives p^7 <= 1.  This is the exact
    conclusion of g3979: the Lemma A entry eps p^(-3 k) <= 1 at k = 8, N = 4.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p ** (4 + 27) * p**-24 == p**7) and show(p**7 <= 1)


@theorem
def the_exponents_of_this_row_add_up():
    """n = 37, kappa = 6, N = 4 give n - kappa = N + 27 = 31, and 31 - 24 = 7.

    Whole-number arithmetic only, no assumption.  It pins the particular instance:
    the loss at k = 8 is 3 * 8 = 24, and the exponent the order choice supplies is
    N + 27 = 31, so the smallness entry of g3979 is p^7 <= 1.
    """
    return (
        show(37 - 6 == 4 + 27) and show(4 + 27 == 31) and show(31 - 24 == 7) and show(3 * 8 == 24)
    )
