"""Leaf m2-g1571: x^2 = 1/S gives x^2 S = 1 and S = x^-2.

Canonical micro-obligation g1571 for the consumer `H71-E01` of child `H71` under `H7`.
Ledger entry: OMITTED-LEDGER (the shard `shard-1.json` carries the exact text at gid g1571;
it is not reproduced here).  The obligation is the real implication

    S > 0,  x > 0,  x^2 = 1 / S   =>   x^2 * S = 1   and   S = x^(-2).

Single step: multiply `x^2 = 1/S` by `S > 0` to get `x^2 * S = 1`; then
`x^(-2) = 1/x^2 = 1/(1/S) = S`, so `S = x^(-2)`.

No case is taken: the hypotheses fix `x > 0` and `S > 0`, so `x` and `S` are both nonzero
and no sign split is needed.  Every step is exact rational algebra on the three antecedents.

Joins made by reading (no program checks them): none.  No source is cited, no float is used,
there is no definite integral (A06), no trigonometry (A15), no wave-integral composition, and
no dependency on another leaf.  `x^(-2)` is read as the reciprocal `1/x^2`, which needs only
`x != 0`; that follows from `x > 0`.  The desired conclusions `x^2 * S = 1` and `S = x^(-2)`
are not antecedents: the only givens are the three stated ones.  No `sorry`.
"""

from chemlean import *


@theorem
def the_product_of_the_square_and_S_is_one():
    """Under S > 0, x > 0, x^2 = 1/S:  x^2 * S = 1.

    S > 0 makes S nonzero, so multiplying x^2 = 1/S by S gives
    x^2 * S = S * (1/S) = 1.  This is the first conclusion.
    """
    S = unknown("S")
    x = unknown("x")
    with given(S > 0, x > 0):  # noqa: SIM117 (the next one divides by S)
        with given(x**2 == 1 / S):
            return show(x**2 * S == 1)


@theorem
def S_is_the_negative_second_power_of_x():
    """Under S > 0, x > 0, x^2 = 1/S:  S = x^(-2).

    x > 0 makes x nonzero, so the negative power is the reciprocal:
    x^(-2) = 1/x^2.  Since x^2 = 1/S, also 1/x^2 = 1/(1/S) = S, and S > 0 makes
    S nonzero.  Hence S = x^(-2).  This is the second conclusion.
    """
    S = unknown("S")
    x = unknown("x")
    with given(S > 0, x > 0):  # noqa: SIM117 (the next one divides by S)
        with given(x**2 == 1 / S):
            return show(S == x**-2) and show(x**-2 == 1 / x**2)  # noqa: SIM300


@theorem
def g1571():
    """The full micro-implication: the three antecedents give both conclusions.

    Multiplying x^2 = 1/S by S > 0 gives x^2 * S = 1.  The negative power x^(-2) is
    1/x^2 because x > 0, and 1/x^2 = 1/(1/S) = S because S > 0.  Both conclusions
    hold for every choice of the three real antecedents.
    """
    S = unknown("S")
    x = unknown("x")
    with given(S > 0, x > 0):  # noqa: SIM117 (the next one divides by S)
        with given(x**2 == 1 / S):
            return show(x**2 * S == 1) and show(S == x**-2)  # noqa: SIM300


@main
def run():
    print("m2-g1571: x^2 = 1/S gives x^2 S = 1 and S = x^-2; checked.")
