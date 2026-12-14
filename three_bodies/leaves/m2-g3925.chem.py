"""Micro-obligation g3925 for children O (row O1-02) and O1 (row O1-10).

Canonical micro-obligation g3925.  Exact hypotheses: M > 0, mu > 1, Mp >= mu*M.
Exact conclusion: Mp > M.  Single step: order transitivity, Mp >= mu*M > M.

The middle quantity is mu*M.  With M > 0 and mu > 1 the product mu*M is strictly above M
(because mu*M - M = M*(mu - 1) is a product of two positive numbers), and Mp >= mu*M then
places Mp strictly above M by chaining the two order facts through mu*M.

What this program checks, exactly, under the stated assumptions:
  * `a_unit_scale_raises_a_positive_quantity`: M > 0 and mu > 1 give mu*M > M.  This is the
    strict lower link of the chain.
  * `g3925_order_transitivity`: under M > 0, mu > 1 and Mp >= mu*M, Mp > M.  The upper link
    Mp >= mu*M and the lower link mu*M > M are chained through mu*M.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance,
    M = 2, mu = 3/2, Mp = 3, meets every antecedent and the conclusion.

What this program does NOT claim:
  * It does not prove anything about the three bodies beyond this scalar order step.  It is the
    one inequality the consumers O1-02 and O1-10 take from the micro-implication.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral composition,
    no float, and no hidden desired conclusion in the givens.  The antecedents are exactly
    M > 0, mu > 1 and Mp >= mu*M.  No case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from fractions import Fraction as Q

from chemlean import *

M = unknown("M")
mu = unknown("mu")
Mp = unknown("Mp")


# --- The strict lower link of the chain ---------------------------------------------------------


@theorem
def a_unit_scale_raises_a_positive_quantity():
    """M > 0 and mu > 1 give mu*M > M, the middle quantity of the order chain.

    mu*M - M = M*(mu - 1) is a product of the positive M and the positive mu - 1.
    """
    with given(M > 0, mu > 1):
        return show(mu * M > M)


# --- The micro-implication -----------------------------------------------------------------------


@theorem
def g3925_order_transitivity():
    """M > 0, mu > 1, Mp >= mu*M  ==>  Mp > M.

    Chain the two order facts through the middle quantity mu*M:
    Mp >= mu*M and mu*M > M, so Mp > M.
    """
    with given(M > 0, mu > 1, Mp >= mu * M):
        return show(Mp > M)


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion ---------------------

M0, MU0, MP0 = Q(2), Q(3, 2), Q(3)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """M = 2, mu = 3/2, Mp = 3: the hypotheses hold and Mp = 3 > 2 = M."""
    return M0 > 0 and MU0 > 1 and MP0 >= MU0 * M0 and MP0 > M0


@main
def show_it():
    print("g3925 checked")
