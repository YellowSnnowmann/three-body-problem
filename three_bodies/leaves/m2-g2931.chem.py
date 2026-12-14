"""Leaf m2-g2931: order of powers on (0, 1], micro-obligation g2931.

Canonical micro-obligation g2931, consumer H72-16 under child H72 (parent H7).
Ledger entry: undefined in this worktree; the claim is transcribed from the
shard task and from row H72-16 of m1-extract-h72.md.

Exact hypotheses: 0 < x <= 1, integers k <= j.
Exact conclusion: x^j <= x^k.
Single step: on 0 < x <= 1, a larger exponent gives a smaller power.

What is expressible here, and what is not
-----------------------------------------
`chemlean` claims hold real unknowns, whole numbers, + - * / and powers whose
exponent is a whole-number *literal* (see `claims.py`, which raises "a power in
a claim is a whole number from 0 to ..." for any other exponent, and
`Unknown.__pow__`, which refuses a non-integer power). There is no symbolic
integer exponent: `x ** j` with `j` an integer-valued unknown cannot be written.
So the general schema "for all integers k <= j, x^j <= x^k" is outside the
prover's fragment. That obstruction is recorded as D-EXP-SCHEMA in
m1-extract-h72.md, which also says H72-16 is expressible only at the concrete
pairs (k, j) = (3, 5) and (5, 7).

This program therefore proves the two concrete instances H72 uses, at
(k, j) = (3, 5) and (5, 7). It does not prove, and does not claim to prove,
the general schema; that gap is stated in m2-g2931.md and an honest `gap` is
reported. Adding a rule for symbolic integer-exponent monotonicity belongs in
chemlean, with its part in certificates.py, its tests and an ADR, as a pull
request - not in this leaf.

Joins made by reading (no program checks them): the reading that row H72-16's
`k` and `j` are the concrete `k = 3, j = 5` and `k = 5, j = 7` instances named
by D-SCHEMA-4 in m1-extract-h72.md. Nothing else is joined by reading. There is
no flow, no cited source, no A06 integral, no A15 trigonometry, no wave
composition and no composition dependency on another leaf. No float is used:
the unknown is symbolic and every exponent is a whole number.
"""

from chemlean import *

x = unknown("x")


@theorem
def instance_k3_j5_exponent_arithmetic():
    """k = 3, j = 5: 5 = 3 + 2 and 5 >= 3."""
    return show(5 == 3 + 2) and show(5 >= 3)


@theorem
def instance_k5_j7_exponent_arithmetic():
    """k = 5, j = 7: 7 = 5 + 2 and 7 >= 5."""
    return show(7 == 5 + 2) and show(7 >= 5)


@theorem
def fifth_power_is_cube_times_square():
    """For every real x: x**5 = x**3 * x**2, by the exponent law."""
    return show(x**5 == x**3 * x**2)


@theorem
def seventh_power_is_fifth_times_square():
    """For every real x: x**7 = x**5 * x**2, by the exponent law."""
    return show(x**7 == x**5 * x**2)


@theorem
def square_at_most_one_on_unit_interval():
    """With 0 < x <= 1: x**2 <= 1, since a base at most one keeps its square so."""
    with given(x > 0, x <= 1):
        return show(x**2 <= 1)


@theorem
def cube_is_positive():
    """With x > 0: x**3 > 0, an odd power of a positive number."""
    with given(x > 0):
        return show(x**3 > 0)


@theorem
def fifth_power_is_positive():
    """With x > 0: x**5 > 0, an odd power of a positive number."""
    with given(x > 0):
        return show(x**5 > 0)


@theorem
def g2931_instance_k3_j5():
    """The micro-obligation at k = 3, j = 5, under exactly 0 < x <= 1.

    x**5 = x**3 * x**2, the leftover factor x**2 is at most 1 and x**3 is
    positive, so x**5 <= x**3. This is the single step: the larger exponent 5
    gives the smaller power.
    """
    with given(x > 0, x <= 1):
        return show(
            x**5 <= x**3,
            using=[
                x**5 == x**3 * x**2,
                x**2 <= 1,
                x**3 > 0,
            ],
        )


@theorem
def g2931_instance_k5_j7():
    """The micro-obligation at k = 5, j = 7, under exactly 0 < x <= 1.

    x**7 = x**5 * x**2, the leftover factor x**2 is at most 1 and x**5 is
    positive, so x**7 <= x**5. This is the single step: the larger exponent 7
    gives the smaller power.
    """
    with given(x > 0, x <= 1):
        return show(
            x**7 <= x**5,
            using=[
                x**7 == x**5 * x**2,
                x**2 <= 1,
                x**5 > 0,
            ],
        )


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity: x = 1/2 meets 0 < x <= 1 and both concrete conclusions."""
    with given(x == 1 / 2):
        return show(x > 0) and show(x <= 1) and show(x**5 <= x**3) and show(x**7 <= x**5)
