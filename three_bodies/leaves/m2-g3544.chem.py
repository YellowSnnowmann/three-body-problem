"""Leaf m2-g3544: the centred action increment D is negative when t < 0.

Canonical micro-obligation g3544, consumer H74-B02 of `h74-all-time-alternatives` (a child
of the H74 row set).  The same claim and step are row H74-B02 of
[`m1-extract-h74.md`](m1-extract-h74.md), line 153, which was read.  The ledger entry for
this obligation is undefined in this worktree; the claim below is transcribed from the shard
task and matches the extracted row exactly.

Exact hypotheses:

    D = t (I + I_inf) / (2 I^2 I_inf^2), I > 0, I_inf > 0, t < 0.

Exact conclusion:

    D < 0.

Single step: the factor (I + I_inf) / (2 I^2 I_inf^2) is a quotient of positives, hence
positive; a negative times a positive is negative.

Joins made by reading (no program checks them): none.  Every step is exact order arithmetic
over the four real unknowns `D`, `t`, `I` and `I_inf`.  There is no flow, no normal form, no
remainder estimate, no cited source, no integral (A06), no trigonometry (A15) and no
wave-integral composition.  No float is used: the symbols are exact reals and the exponents
are whole numbers.  The antecedents of the implication are exactly the four `given` facts of
the main theorem; the division is well defined because `I > 0` and `I_inf > 0` are in force
before the defining equality is entered.
"""

from chemlean import *

# One unknown for each symbol of the obligation.  `unknown(name)` with no unit is a real
# number, so the unknowns below carry exactly the antecedent "real"; their positivity is a
# separate given.  The Python names `action`, `base` and `ell` avoid ruff's ambiguous-name
# warning; the printed unknowns are `I`, `I_inf` and `t`.
action = unknown("I")
base = unknown("I_inf")
ell = unknown("t")
D = unknown("D")


@theorem
def the_sum_is_positive():
    """I + I_inf > 0 when I > 0 and I_inf > 0.

    A sum of two positive reals is positive.  This is the numerator of the factor.
    """
    with given(action > 0, base > 0):
        return show(action + base > 0)


@theorem
def the_denominator_is_positive():
    """2 I^2 I_inf^2 > 0 when I > 0 and I_inf > 0.

    The square of a nonzero real is positive, and a product of positive reals is positive.
    This is the denominator of the factor.
    """
    with given(action > 0, base > 0):
        return show(2 * action**2 * base**2 > 0)


@theorem
def the_factor_is_positive():
    """(I + I_inf) / (2 I^2 I_inf^2) > 0 when I > 0 and I_inf > 0.

    A quotient of a positive numerator by a positive denominator is positive.  This is the
    positive factor of the single step.
    """
    with given(action > 0, base > 0):
        return show((action + base) / (2 * action**2 * base**2) > 0)


@theorem
def g3544_D_is_negative():
    """D < 0 from D = t (I + I_inf)/(2 I^2 I_inf^2), I > 0, I_inf > 0 and t < 0.

    The factor is positive by `the_factor_is_positive`, and `t` is negative, so their
    product is negative.  Substituting the defining equality for that product gives D < 0.
    """
    # Positivity of I and I_inf must be in force before the defining quotient is written.
    with (
        given(action > 0, base > 0, ell < 0),
        given(D == ell * (action + base) / (2 * action**2 * base**2)),  # noqa: SIM300
    ):
        return show(D < 0, using=[the_factor_is_positive])
