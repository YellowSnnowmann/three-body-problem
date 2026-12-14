"""Micro-obligation g1893, ledger row M1O-A1 for consumer child m1o-outside-band-lyapunov.

The exact claim (m1-extract-m1o-outside-band-lyapunov.md, row M1O-A1; shard-1.json gid g1893):

    H: 1 <= R <= B;  p >= 1 an integer.
    C: R^p <= B^p.
    Step: R <= B under a monotone positive power.

What chemlean can express.  `Unknown.__pow__` accepts only a whole-number literal exponent, so
`R ** p` with a symbolic `p` is refused ("the power of an unknown has to be a whole number"),
and `exp`/`log` of an unknown are not in the language (docs/specs/language.md,
docs/specs/every-case.md).  The integer power is therefore carried by its definition as a
running product, and the exponent by the number of steps of a `repeats` induction:

    a_0 = R,   a_{k+1} = R * a_k      (a_k = R^(k+1))
    b_0 = B,   b_{k+1} = B * b_k      (b_k = B^(k+1))

So `a_k` is the product of `k + 1` copies of R, which is `R^(k+1)`, and `b_k` is `B^(k+1)`.
`repeats` proves a claim after any number of steps by induction (docs/specs/every-case.md):
the claim holds at the start, and one step keeps it.  With R and B fixed under
`1 <= R <= B`, the two kept claims are

    keeps = [a <= b,  a >= 1].

At the start (`k = 0`, so the exponent `p = 1`) they are `R <= B` and `R >= 1`, which are the
row's hypotheses.  One step makes `a' = a * R` and `b' = b * B`.  From `a <= b`, `a >= 1` and
`R <= B` with `1 <= R`, the product step gives `a * R <= b * B`; and `a >= 1` with `R >= 1`
gives `a * R >= 1`.  Thus both claims hold after any number of steps, hence `R^p <= B^p` for
every integer `p >= 1`.  The exponent `p` of the row is `k + 1`, the number of steps plus one,
so no `p >= 1` is missed.

The identification `a_k = R^(k+1)`, `b_k = B^(k+1)` is the *definition* of the integer power,
not a hand join: the first steps are also checked literally against `R**1`, `R**2`, `R**3` and
the same for B in `the_recurrence_reproduces_the_literal_powers`, so the recurrence and the
`**` operator agree wherever both can be written.

JOINS MADE BY READING: none.  The whole implication is checked by chemlean's induction rule and
its exact order reasoning.  No A06, no A15, no wave-integral or other composition, no cited
source, no float, no `sorry`.  R and B are plain real unknowns; `1 <= R` and `R <= B` are the
only antecedents, exactly the row's.  The conclusion is not among the givens.  Floats are not
used.  This program checks scalar algebra and an induction only, and proves no dynamics.
"""

from chemlean import *

# The two positive bases of the row.  They are plain unknowns: `1 <= R` and `R <= B` are given
# in the theorem below, exactly as the row states them, and no domain bound is added.
R = unknown("R")
B = unknown("B")


@theorem
def g1893():
    """1 <= R <= B and p >= 1 a whole number imply R^p <= B^p.

    The exponent p is the number of steps plus one.  The running products start at a_0 = R and
    b_0 = B, which is p = 1, and one step makes a' = a * R, b' = b * B, so a_k = R^(k+1) and
    b_k = B^(k+1).  Two claims are kept: a <= b (the row's conclusion) and a >= 1 (the
    positivity the product step needs).  At the start they are R <= B and R >= 1, both given.
    A step keeps a <= b because a, b, R, B are positive and R <= B; it keeps a >= 1 because
    R >= 1.  By induction both hold after any number of steps, hence R^p <= B^p for every
    integer p >= 1.  No case is dropped: p = 1 is the start, and every larger p is reached by
    one more step.
    """
    a = unknown("R^p")  # a_k = R^(k+1), the running R-power
    b = unknown("B^p")  # b_k = B^(k+1), the running B-power
    with given(1 <= R, R <= B):  # noqa: SIM300 (as the row states it)
        return repeats(
            [(a, a * R), (b, b * B)],
            start=[(a, R), (b, B)],
            keeps=[a <= b, a >= 1],
        )


@theorem
def the_recurrence_reproduces_the_literal_powers():
    """A cross-check on the encoding, not a different claim.

    With a_0 = R, a_{k+1} = R * a_k, and b_0 = B, b_{k+1} = B * b_k, the first running
    products are a_0 = R = R^1, a_1 = R^2, a_2 = R^3, and the same for B.  This shows the
    recurrence and chemlean's `**` agree wherever both can be written, so reading a_k, b_k as
    R^(k+1), B^(k+1) is the definition of the power.  It also checks the p = 1 and p = 2
    instances of the conclusion, R <= B and R^2 <= B^2.
    """
    with given(1 <= R, R <= B):  # noqa: SIM300 (as the row states it)
        a0, b0 = R, B
        a1, b1 = a0 * R, b0 * B
        a2, b2 = a1 * R, b1 * B
        return (
            show(a0 == R**1)
            and show(b0 == B**1)
            and show(a1 == R**2)
            and show(b1 == B**2)
            and show(a2 == R**3)
            and show(b2 == B**3)
            and show(a0 <= b0)
            and show(a1 <= b1)
            and show(a2 <= b2)
        )
