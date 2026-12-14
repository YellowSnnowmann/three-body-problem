"""Leaf m2-g1452: a bounded maximum behind a geometric factor, H5-32 and HMS-08.

Canonical micro-obligation g1452, consumers H5-32 (child `H5`) and HMS-08 (child
`h5-hyperbolic-max-step`).  Ledger entry: undefined.

Exact hypotheses:

    c > 1,   r0 > 0,   Mj >= 0,   Mn >= c**(n - j) * Mj,   Mn <= r0.

Exact conclusion:

    Mj <= r0 * c**(-(n - j)).

Single step:

    Mj <= Mn * c**(-(n - j)) <= r0 * c**(-(n - j)),

which multiplies the lower bound for `Mn` and the upper bound `Mn <= r0` by the
positive factor `c**(-(n - j))`.

THE GAP THIS FILE LEAVES
  The exponent `n - j` is symbolic.  chemlean's claim language allows a power only
  with a whole-number literal exponent; writing `c ** (n - j)` is rejected with
  "the power of an unknown has to be a whole number" (prover.py).  So neither
  `c**(n - j)` nor `c**(-(n - j))` can be written, and the exact obligation cannot
  be stated, let alone checked, by this prover.

  The program instead names the factor `q` and proves the single step's algebra

      Mj <= Mn / q <= r0 / q,

  under `c > 1`, `r0 > 0`, `Mj >= 0`, `Mn >= q * Mj`, `Mn <= r0`, `q > 0`.
  The last line, `q > 0`, is the positivity of `c**(n - j)`; it is a sixth
  antecedent the exact obligation does not spell out, and the identification
  `q = c**(n - j)` is not checked by any program.  So this file is candidate
  evidence for the algebra only; it does not close g1452 and does not meet the
  exact-antecedent bar on its own.

Joins made by reading (no program checks them):
  J1  the factor `q` is `c**(n - j)`;
  J2  `q > 0`, since `c > 1` and the exponent is real (in particular whole).
These two joins are the whole of the gap; the order arithmetic under them is
checked below.

No `sorry`, no cited source, no A06, no A15, no composition with another leaf, and
no float.  Every number is exact.
"""

from fractions import Fraction as Q

from chemlean import *

# The four real quantities of the micro-obligation.
c = unknown("c")
r0 = unknown("r0")
Mj = unknown("Mj")
Mn = unknown("Mn")

# The geometric factor c**(n - j), written as a real unknown because the claim
# language cannot take a symbolic whole-number power.  Its positivity is a
# separate given below, J2 in the header.
q = unknown("q")


@theorem
def the_base_above_one_is_positive():
    """c > 1  ==>  c > 0.

    The base of the power is positive.  This is the part of `c**(n - j) > 0` that
    the claim language can state about the base itself.
    """
    with given(c > 1):
        return show(c > 0)


@theorem
def the_lower_bound_times_the_positive_factor():
    """q > 0; Mn >= q * Mj  ==>  Mj <= Mn / q.

    Divide `Mn >= q * Mj` by the positive `q`: the first half of the single step.
    """
    with given(q > 0, Mn >= q * Mj):
        return show(Mj <= Mn / q)


@theorem
def the_upper_bound_times_the_positive_factor():
    """q > 0; Mn <= r0  ==>  Mn / q <= r0 / q.

    Divide `Mn <= r0` by the positive `q`: the second half of the single step.
    """
    with given(q > 0, Mn <= r0):
        return show(Mn / q <= r0 / q)


@theorem
def g1452_mj_is_at_most_r0_over_the_factor():
    """c > 1; r0 > 0; Mj >= 0; Mn >= q * Mj; Mn <= r0; q > 0  ==>  Mj <= r0 / q.

    The single step of g1452, with `q` standing for `c**(n - j)`:
    `Mj <= Mn / q <= r0 / q`.  The conclusion is `r0 * c**(-(n - j))` with the
    power factor written as `q`.  The extra given `q > 0` is J2 of the header: it
    is the positivity the exact statement gets from the exponent, which cannot be
    formed here.
    """
    with given(c > 1, r0 > 0, Mj >= 0, Mn >= q * Mj, Mn <= r0, q > 0):
        return show(Mj <= r0 / q)


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion ---------------------
#
# Take n - j = 1, so q = c = 2.  r0 = 1, Mj = 1/2, Mn = 1: Mn = q * Mj = 1 and
# Mn <= r0 = 1.  The conclusion Mj = 1/2 <= r0 / q = 1/2 holds with equality.

C, R0, MJ, MN, QV = Q(2), Q(1), Q(1, 2), Q(1), Q(2)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """c = 2, q = 2, r0 = 1, Mj = 1/2, Mn = 1 meets every antecedent and the conclusion."""
    return (
        C > 1
        and R0 > 0
        and MJ >= 0
        and MN >= QV * MJ
        and MN <= R0
        and QV > 0
        and QV == C
        and MJ <= R0 / QV
    )
