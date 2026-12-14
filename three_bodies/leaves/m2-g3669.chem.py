"""Micro-obligation g3669 for consumer H43NF-01 of child h43-herman-normal-form.

Exact hypotheses: `lam`, `r`, `n`, `g` reals, with `n` an integer.

Exact conclusion:

    (lam + (r + n + g)) - n = lam + g + r

One step: regroup the sum and cancel `-n + n`.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the unknowns below.  No source is used, no float is used.

`n` is an integer by hypothesis.  chemlean has no integer domain: an `unknown`
ranges over the reals.  The identity below is a polynomial identity, so it holds
for every real `n` and hence for every integer `n`; the real statement is
stronger and covers every case of the stated integer hypothesis.  Integrality is
not used by the proof and imposes nothing extra here.
"""

from chemlean import *

lam = unknown("lam")
r = unknown("r")
n = unknown("n")
g = unknown("g")


@theorem
def the_sum_regroups_and_the_n_cancels():
    """The inner bracket with n added, less n, is the same without n: (r + n + g) - n = r + g.

    This is the cancellation `-n + n` of the single step, over every real r, n, g.
    """
    return show((r + n + g) - n == r + g)


@theorem
def the_twist_coefficient_is_one_by_construction():
    """(lam + (r + n + g)) - n = lam + g + r, by regrouping and cancelling -n + n.

    Quantified over every real lam, r, n, g, and so over every integer n.  The
    bracket is regrouped and the added and subtracted n cancel exactly, leaving
    lam + r + g, which is lam + g + r.
    """
    return show((lam + (r + n + g)) - n == lam + g + r)


@theorem
def the_twist_coefficient_regrouped_before_cancelling():
    """The same identity with the cancellation displayed first.

    `lam + (r + n + g)` is regrouped to `(lam + r + g) + n`; subtracting n gives
    `lam + r + g`, which is `lam + g + r`.  A cross-check on the regrouping.
    """
    return show((lam + (r + n + g)) - n == (lam + r + g) + (n - n))
