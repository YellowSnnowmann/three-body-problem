"""Micro-obligation g3050 for consumer H71-E13 (child `H71` under parent `H7`).

Canonical micro-obligation g3050, serving consumer H71-E13 of the child `H71` under parent
`H7` (row H71-E13 of `three_bodies/leaves/m1-extract-h71.md`).  The ledger text was carried by
the task as `OMITTED-LEDGER`: the exact row is in `shard-1.json` at `gid g3050`.

Exact hypotheses:  x > 0,  S > 0,  x**2 = 1 / S,  n = 2.
Exact conclusion:  x**(-4) = S**2.
Single step:  x**(-4) = (x**2)**(-2) = (1/S)**(-2) = S**2.

`n = 2` is the concrete fixed `n` of the row.  It is not a variable here: the power `x**(-4)` is
`x**(-2*n)` and `S**2` is `S**n` at `n = 2`, so the program proves the `n = 2` instance only and
makes no claim for any other `n`.

Read as the row it serves.  Row H71-E13 of `m1-extract-h71.md` converts the `S**n` threshold of
H71 into `x` units, where `x = S**(-1/2)`, at the concrete `n = 2`: since `x**2 = 1/S`, the
fourth power of `x` in the denominator is `S**2`.  This file checks only that scalar power and
quotient identity.  It does not prove that the threshold `S**n` is reached, nor any other
geometric or dynamical fact of H71; those are read joins and hand analysis in the extract and are
not used here.

What this program checks, exactly, under the stated assumptions:
  * `g3050`: under exactly `S > 0`, `x > 0` and `x**2 = 1 / S`, it shows `x**(-4) == S**2`.
  * `g3050_by_the_single_step`: the same conclusion, reached as the row writes it, through the
    two named identities `x**(-4) = (x**2)**(-2)` and `(1/S)**(-2) = S**2`.
  * `fourth_negative_power_is_the_square_of_the_negative_second`: under `x != 0` alone, the
    first identity of the chain.
  * `negative_second_power_of_the_inverse_is_the_square`: under `S > 0` alone, the second
    identity of the chain.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance,
    `x = 2` and `S = 1/4`, meeting every antecedent and the conclusion.

What this program does NOT claim:
  * It does not prove that `S**n` is reached, that the first crossing stops the motion, or any
    other dynamical fact of H71, and it closes neither H71 nor H7.  No node is closed and no
    strict closure is claimed.
  * No `sorry`, no hand join, no cited source, no composition with another leaf, no definite
    integral (A06), no trigonometry (A15), and no float.  Every exponent is a whole number.
  * No hidden desired conclusion in the givens: `x**(-4) = S**2` is not an antecedent.  The only
    antecedents of `g3050` are `x > 0`, `S > 0` and `x**2 = 1/S`, which is exactly the row.
  * The hypothesis `x > 0` is not needed for the equality itself (`x**2 = 1/S` with `S > 0`
    already makes `x` nonzero); it is kept because it is an antecedent of the row, read as
    `x = S**(-1/2)` positive.  It is not dropped and no case is weakened.

Joins by reading: none beyond the statement of the micro-obligation.  The names `x` and `S` are
the symbols of the H71-E13 row; the identity holds for any real `x != 0` and `S != 0`.
"""

from fractions import Fraction as Q

from chemlean import *

x = unknown("x")
S = unknown("S")


# --- The two identities of the single step, each on its own ---------------------------------


@theorem
def fourth_negative_power_is_the_square_of_the_negative_second():
    """x != 0  ==>  x**(-4) = (x**2)**(-2).

    The exponent law: `x**(-4) = x**(2 * -2) = (x**2)**(-2)`.  This is the first equality of the
    single step, isolated so its independence from `S` is visible.
    """
    with given(x != 0):
        return show(x ** (-4) == (x**2) ** (-2))


@theorem
def negative_second_power_of_the_inverse_is_the_square():
    """S > 0  ==>  (1/S)**(-2) = S**2.

    The reciprocal of `1/S` is `S`, so `(1/S)**(-2) = 1 / (1/S)**2 = 1 / (1/S**2) = S**2`.  This
    is the second equality of the single step; `S > 0` supplies `S != 0`.
    """
    with given(S > 0):
        return show((1 / S) ** (-2) == S**2)


# --- The micro-implication ------------------------------------------------------------------


@theorem
def g3050():
    """x > 0, S > 0, x**2 = 1/S  ==>  x**(-4) = S**2.

    Substitute `x**2 = 1/S` into `x**(-4) = (x**2)**(-2)`, then use `(1/S)**(-2) = S**2`.  These
    are exactly the three antecedents of the row and exactly its conclusion, at the concrete
    `n = 2`.
    """
    with given(S > 0):  # noqa: SIM117 -- 1/S may only be built once S > 0 is given
        with given(x > 0, x**2 == 1 / S):
            return show(x ** (-4) == S**2)


@theorem
def g3050_by_the_single_step():
    """The same claim, written as the row's chain of substitutions.

    `x**(-4) = (x**2)**(-2)` by the exponent law, `= (1/S)**(-2)` by the given `x**2 = 1/S`,
    `= S**2` by the reciprocal identity.  Every link is passed to `show` by name.
    """
    with given(S > 0):  # noqa: SIM117 -- 1/S may only be built once S > 0 is given
        with given(x > 0, x**2 == 1 / S):
            return show(
                x ** (-4) == S**2,
                using=[x ** (-4) == (x**2) ** (-2), (1 / S) ** (-2) == S**2],
            )


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion -----------


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """x = 2, S = 1/4: x > 0, S > 0, x**2 = 4 = 1/S, and x**(-4) = 1/16 = S**2.

    This records that the three antecedents are satisfiable together, and that the conclusion
    holds in that instance.  It rests on nothing but its own numbers.
    """
    x0, S0 = Q(2), Q(1, 4)
    return x0 > 0 and S0 > 0 and x0**2 == 1 / S0 and x0 ** (-4) == S0**2


@main
def show_it():
    print("g3050 checked")
