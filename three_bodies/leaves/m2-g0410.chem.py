"""Micro-obligation g0410, ledger row M1O-P1 for consumer child m1o-outside-band-lyapunov.

The exact claim (m1-extract-m1o-outside-band-lyapunov.md, row M1O-P1):

    H: C > 0;  B >= 1;  p >= 1 an integer.
    C: B^p >= 1.
    Step: B >= 1 gives B^p >= 1^p = 1 by monotonicity of a positive integer power.

What chemlean can express.  `Unknown.__pow__` accepts only a whole-number literal exponent, so
`B ** p` with a symbolic `p` is refused ("the power of an unknown has to be a whole number"),
and `exp`/`log` of an unknown are not in the language (docs/specs/language.md,
docs/specs/every-case.md).  The integer power is therefore carried by its definition as a
running product, and the exponent by the number of steps of a `repeats` induction:

    q_0 = 1,   q_{k+1} = B * q_k.

So q_k is the product of k copies of B, which is B^k.  `repeats` proves a claim after any
number of steps by induction (docs/specs/every-case.md): the claim holds at the start, and one
step keeps it.  With `keeps = [q >= 1]` and `B >= 1` fixed, one step sends q >= 1 to
B * q >= 1, so q_k >= 1 for every whole k.  The exponent `p >= 1` of the row is the whole
number of steps, so this is exactly B^p >= 1 for every integer p >= 1.  No symbolic exponent is
formed and none is needed; the induction is the machine form of "monotonicity of a positive
integer power".

The identification q_k = B^k is the *definition* of the integer power, not a hand join: the
first steps are also checked literally against B**1, B**2, B**3 in
`the_recurrence_reproduces_the_literal_powers`, so the recurrence and the `**` operator agree
wherever both can be written.

JOINS MADE BY READING: none.  The whole implication is checked by chemlean's induction rule and
its exact order reasoning.  No A06, no A15, no wave-integral or other composition, no cited
source, no float, no `sorry`.  `C > 0` is carried as `unknown("C", above=0)` and is not needed
for the inequality; it is stated only because it is one of the row's antecedents.

Floats are not used.  This program checks scalar algebra and an induction only, and proves no
dynamics.
"""

from chemlean import *

# C > 0, a stated antecedent of the row.  It plays no part in B^p >= 1; it is carried unchanged
# so that the antecedents here are exactly the row's.
C = unknown("C", above=0)

# B >= 1 is the one antecedent the inequality uses.  It is a `given` below, not a domain,
# because the domain would be the strict B > 1 and the row says B >= 1.
B = unknown("B")


@theorem
def g0410():
    """C > 0, B >= 1, p >= 1 a whole number imply B^p >= 1.

    The exponent p is the number of steps of the induction.  The running product q starts at
    q_0 = 1 = B^0 and one step makes q_{k+1} = B * q_k, so q_k = B^k.  The claim kept is
    q >= 1: it holds at the start (1 >= 1), and if q >= 1 and B >= 1 then B * q >= 1.  By
    induction it holds after any number of steps, hence B^p >= 1 for every whole p, and in
    particular for every integer p >= 1.  `C > 0` is shown from its domain and is otherwise
    unused, as in the row.
    """
    q = unknown("q")
    with given(B >= 1):
        return show(C > 0) and repeats(
            [(q, B * q)],
            start=[(q, 1)],
            keeps=[q >= 1],
        )


@theorem
def the_recurrence_reproduces_the_literal_powers():
    """A cross-check on the encoding, not a different claim.

    With q_0 = 1 and q_{k+1} = B * q_k, the first running products are q_1 = B, q_2 = B^2,
    q_3 = B^3.  This shows the recurrence and chemlean's `**` agree wherever both can be
    written, so reading q_k as B^k is the definition of the power.  It also checks q_1 >= 1,
    the p = 1 instance of the induction's conclusion.
    """
    with given(B >= 1):
        q0 = 1
        q1 = B * q0
        q2 = B * q1
        q3 = B * q2
        return show(q1 == B**1) and show(q2 == B**2) and show(q3 == B**3) and show(q1 >= 1)
