"""Micro-obligation g3854: the periapsis/apocentre identities q + Q = 2a and q Q = a^2(1-e^2).

Canonical micro-obligation g3854, serving consumer B4A2-08 of child
`b4-m1-margin-a2-margin-iff-bounded-diameter` (parent M1, LEAF_B.md).  The row is
"B4A2-08. periapsis/apocentre identities" of
`three_bodies/leaves/m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md`.

Exact hypotheses: q = a(1-e); Q = a(1+e).
Exact conclusion: q + Q = 2a and q Q = a^2(1-e^2).
Single step: add the two definitions; multiply and use a difference of squares.

Ledger: undefined.  The claim is quoted from the task and from row B4A2-08 of the extract
above; nothing rests on a ledger.

Read as the row it serves.  `q` is the periapsis distance and `Q` the apocentre distance of an
osculating Kepler ellipse with semi-major axis `a` and eccentricity `e`; the identities say the
two distances add to twice the semi-major axis and multiply to `a^2` times `1 - e^2`.  This file
proves only that pair of exact algebraic identities; it makes no claim that any orbit exists or
that the elements are bounded.

What this program checks, exactly, under the stated assumptions:
  * `the_endpoint_sum`: under q = a(1-e), Q = a(1+e) it shows q + Q == 2a.
  * `the_endpoint_product`: under the same two equations it shows q * Q == a**2 * (1 - e**2).
  * `g3854_periapsis_identities`: under exactly the same two equations it shows both
    identities together, the literal micro-implication.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance
    meeting the two equations and both conclusions.

What this program does NOT claim:
  * It does not prove that an osculating ellipse exists, that the elements are bounded, that
    Theorem B or the child holds, or any dynamical fact.  It is the one pair of algebraic
    identities the consumer B4A2-08 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents are
    exactly the two equations above, and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The names a, e, q, Q are
the symbols of the B4A2-08 row; the algebra holds for any real values of them, with no sign
assumed on a or on e.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  `a` and `e` carry no sign or bound: the identities are
# polynomial in them, so every sign of a and every value of e is covered.  `q` and `Q` are the
# periapsis and apocentre distances, linked to a and e only by the two `given` equations.
a = unknown("a")
e = unknown("e")
q = unknown("q")
Qap = unknown("Q")


# --- The two halves of the single step -----------------------------------------------------------


@theorem
def the_endpoint_sum():
    """q = a(1-e), Q = a(1+e)  ==>  q + Q = 2a.

    Add the two definitions: a(1-e) + a(1+e) = a - a e + a + a e = 2a, the `a e` terms
    cancelling.  No sign of a or e is used.
    """
    with given(q == a * (1 - e), Qap == a * (1 + e)):
        return show(q + Qap == 2 * a)


@theorem
def the_endpoint_product():
    """q = a(1-e), Q = a(1+e)  ==>  q Q = a^2 (1 - e^2).

    Multiply the two definitions: (a(1-e))(a(1+e)) = a^2 (1-e)(1+e) = a^2 (1 - e^2), the
    product (1-e)(1+e) being a difference of squares.  No sign of a or e is used.
    """
    with given(q == a * (1 - e), Qap == a * (1 + e)):
        return show(q * Qap == a * a * (1 - e * e))


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def g3854_periapsis_identities():
    """q = a(1-e), Q = a(1+e)  ==>  q + Q = 2a and q Q = a^2(1-e^2).

    Both halves of the single step in one statement: add the two definitions for the sum,
    and multiply them with a difference of squares for the product.  These are exactly the
    two conclusions and exactly the two antecedents of g3854.
    """
    with given(q == a * (1 - e), Qap == a * (1 + e)):
        return show(q + Qap == 2 * a) and show(q * Qap == a * a * (1 - e * e))


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """a = 5, e = 3/5, q = 2, Q = 8: q = a(1-e) = 5*(2/5) = 2, Q = a(1+e) = 5*(8/5) = 8,
    q + Q = 10 = 2a, and q Q = 16 = 25*(1 - 9/25) = a^2(1-e^2)."""
    a0, e0, q0, Q0 = Q(5), Q(3, 5), Q(2), Q(8)
    return (
        q0 == a0 * (1 - e0)
        and a0 * (1 + e0) == Q0
        and q0 + Q0 == 2 * a0
        and q0 * Q0 == a0 * a0 * (1 - e0 * e0)
    )


@main
def show_it():
    print("g3854 checked")
