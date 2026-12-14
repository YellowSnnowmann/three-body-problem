"""Micro-obligation g3856: both class-`A` bounds are the single value `C/x = abs(d)`.

Canonical micro-obligation g3856, serving consumer `m1o-no-summable-shortcut` (row MS-01 of the
mechanical micro-ledger
`three_bodies/leaves/m1-extract-m1o-no-summable-shortcut.md`, child
`m1o-no-summable-shortcut`, parent M1), whose route name is `no_summable_shortcut`.

Exact hypotheses (all of them, and nothing else):

    C > 0;
    c = C;
    p = 3;
    R > 0;
    x = R^3;
    abs(d) = C/x.

Exact conclusion:

    c R^(-p) <= abs(d)  and  abs(d) <= C R^(-3).

Single step:

    R^(-3) = 1/R^3 = 1/x; with c = C and p = 3 both bounds equal C/x = abs(d).

Read as the row it serves.  `R` is a return radius, `x = R^3` its cube, `C > 0` the common
constant, `c` the class constant specialised to `C`, `p` the exponent specialised to `3`, and
`d` the per-trip loss with `abs(d) = C/x` its magnitude.  The row says the lower class-`A`
bound `c R^(-p)` and the upper bound `C R^(-3)` are both equal to the one value `C/x = abs(d)`,
so at `p = 3` and `c = C` the two sides of the class-`A` membership sandwich coincide.  This
file proves only that scalar equality; it makes no claim about any orbit, about `R_n -> infinity`,
or about summability.

The exponent `p` is pinned to `3` by a hypothesis, so `R^(-p)` is `R^(-3)`; the program writes
the exponent as the whole number `3` because chemlean's `**` takes a whole number, and carries
`p == 3` among the givens so the antecedent is present and records that the row's exponent `-p`
is `-3`; the algebraic chain itself uses the literal exponent and the three equalities.  The
hypothesis `x = R^3` is what makes `1/x == R^(-3)`; it is also what shows `x` is not zero, so
the quotient `C/x` is defined.  Because the `given(...)` arguments are built before the block
opens, the two facts `R > 0` and `x = R^3` are given in the first context manager and the
remaining antecedents in the second; Python enters them left to right, so `C/x` is built only
after `x = R^3` is in force.  The union of the two is exactly the six hypotheses above, with
nothing added and nothing dropped.

What this program checks, exactly, under the stated assumptions:
  * `the_negative_power_is_the_reciprocal_of_x`: R^(-3) = 1/x, from x = R^3 and R > 0.  The
    single substitution `R^(-3) = 1/R^3 = 1/x` at the heart of the row.
  * `the_micro_obligation`: the micro-implication itself, under exactly the six antecedents,
    giving `c R^(-3) <= abs(d)` and `abs(d) <= C R^(-3)`.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: one exact rational instance
    meeting every antecedent and both bounds, so the antecedent set is not empty.

What this program does NOT claim:
  * It does not prove that `R_n -> infinity`, that any sum diverges or is summable, that `A`
    is the notes' class, or any orbit-level fact of the child.  It is the one scalar equality
    row MS-01 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, no float, and no hidden desired conclusion in the givens.
    The antecedents are exactly the six relations and inequalities above, and no case is
    weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The names `C`, `c`, `p`,
`R`, `x`, `d` are the symbols of the MS-01 row; the arithmetic holds for any real values of them
meeting the six antecedents.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  No sign or bound is a property of the symbol itself; every
# positivity below is one of the six `given` antecedents, so the antecedent set is exactly the
# row's.  `d` carries no sign, because the row states the bound through `abs(d)`.
C = unknown("C")
c = unknown("c")
p = unknown("p")
R = unknown("R")
x = unknown("x")
d = unknown("d")


# --- The single substitution at the heart of the row --------------------------------------------


@theorem
def the_negative_power_is_the_reciprocal_of_x():
    """x = R^3, R > 0  ==>  R^(-3) = 1/x.

    `R^(-3) = 1/R^3`, and `x = R^3` rewrites the denominator to `x`.  This is the only place
    `x = R^3` and `R > 0` are used to turn the class-`A` exponents into the quotient `C/x`.
    The `x = R^3` given also shows `x` is not zero, so `1/x` is defined.
    """
    with given(R > 0, x == R**3, example=[R == 1, x == 1]):
        return show(1 / x == R ** (-3))


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def the_micro_obligation():
    """C > 0, c = C, p = 3, R > 0, x = R^3, abs(d) = C/x
    ==>  c R^(-p) <= abs(d) and abs(d) <= C R^(-3).

    With `p = 3` the left side is `c R^(-3)`; with `c = C` it is `C R^(-3)`; and with `x = R^3`
    it is `C/x = abs(d)`.  The upper bound is the same chain: `abs(d) = C/x = C R^(-3)`.  So both
    bounds are the single value `C/x = abs(d)`, which proves the two inequalities (as equalities
    read in each direction).  These are exactly the six antecedents above and exactly the two
    conclusions.
    """
    # `R > 0` and `x = R^3` open first: they are the two facts the quotient `C/x` needs to be
    # defined when the second context manager's arguments are built.  The second adds the
    # remaining four antecedents; the union is exactly the six hypotheses of the row.
    with (
        given(R > 0, x == R**3, example=[R == 1, x == 1]),
        given(
            C > 0,
            c == C,
            p == 3,
            abs(d) == C / x,
            example=[C == 1, c == 1, p == 3, d == 1, x == 1, R == 1],
        ),
    ):
        return show(c * R ** (-3) <= abs(d)) and show(abs(d) <= C * R ** (-3))


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """C = 1, c = 1, p = 3, R = 1, x = 1, d = 1: every antecedent and both bounds hold.

    Check: 1 > 0; c = C = 1; p = 3; R = 1 > 0; x = 1 = R^3; abs(d) = 1 = C/x; and
    1 = c R^(-p) <= abs(d) = 1 <= C R^(-3) = 1.  The return value verifies each of them
    exactly in rational arithmetic, so the antecedent set is not empty and the implication is
    not vacuously true.  These are exact fractions, not floats.
    """
    C0, c0, p0, R0, x0, d0 = Q(1), Q(1), 3, Q(1), Q(1), Q(1)
    return (
        C0 > 0
        and c0 == C0
        and p0 == 3
        and R0 > 0
        and x0 == R0**3
        and abs(d0) == C0 / x0
        and c0 * R0 ** (-p0) <= abs(d0)
        and abs(d0) <= C0 * R0 ** (-3)
    )


# Prints:
#
#     g3856: at p = 3, c = C both bounds are C/x = abs(d)
#
@main
def show_it():
    print("g3856: at p = 3, c = C both bounds are C/x = abs(d)")
