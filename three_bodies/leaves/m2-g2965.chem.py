"""Micro-obligation g2965: a rational pair clears to integers.

Canonical micro-obligation g2965, serving consumer
{"child": "O1", "id": "O1-14"}.

Ledger: undefined.  The consumer row itself was read from
three_bodies/leaves/m1-extract-o1.md line 126 (row O1-14).  That row states the
same hypotheses, conclusion and single step as the task, and marks the row
CHECKED with the a1 lemma
`a_rational_solution_of_x2_plus_y2_eq_3_clears_to_integers`.  This leaf proves
the row standalone; it draws nothing from an omitted ledger.

Exact hypotheses: x = p/q; y = r/s; q > 0; s > 0.
Exact conclusion: (p*s)^2 + (r*q)^2 = (x^2 + y^2)*(q*s)^2.
Single step: substitute and expand:
  (p/q)^2*(q*s)^2 = (p*s)^2 and (r/s)^2*(q*s)^2 = (r*q)^2.

The two fractions are written only after their denominators are known
positive: `given(q > 0)` is entered before `x == p / q`, and `given(s > 0)`
before `y == r / s`.  chemlean refuses to evaluate a division by a symbol it
cannot see is nonzero, and these are exactly the hypotheses q > 0 and s > 0.
No positivity is assumed of p, r, x or y; they range over all reals.

The two half identities are checked as separate theorems, each directly.  The
main theorem g2965 is checked directly too and calls neither of them, so there
is no composition dependency between theorems.  The obligation's antecedents
are exactly the four stated hypotheses.

Joins made by reading (no program checks them): none in the proof.  Every step
is exact polynomial arithmetic over the six real unknowns.  There is no flow,
no normal form, no remainder estimate, no cited source, no integral (A06), no
trigonometry (A15) and no wave composition.  No float is used.  The desired
conclusion is not among the givens: the givens are q > 0, s > 0, x = p/q and
y = r/s, not the clearing identity.
"""

from chemlean import *

x = unknown("x")
y = unknown("y")
p = unknown("p")
q = unknown("q")
r = unknown("r")
s = unknown("s")


@theorem
def the_x_fraction_clears_to_the_square():
    """q > 0 gives (p/q)^2 * (q*s)^2 = (p*s)^2.

    (p/q)^2 = p^2/q^2 and (q*s)^2 = q^2*s^2, so the product is p^2*s^2.
    q > 0 keeps q nonzero, so p/q is defined.
    """
    with given(q > 0):
        return show((p / q) ** 2 * (q * s) ** 2 == (p * s) ** 2)


@theorem
def the_y_fraction_clears_to_the_square():
    """s > 0 gives (r/s)^2 * (q*s)^2 = (r*q)^2.

    (r/s)^2 = r^2/s^2 and (q*s)^2 = q^2*s^2, so the product is r^2*q^2.
    s > 0 keeps s nonzero, so r/s is defined.
    """
    with given(s > 0):
        return show((r / s) ** 2 * (q * s) ** 2 == (r * q) ** 2)


@theorem
def g2965():
    """x = p/q, y = r/s, q > 0, s > 0 give
    (p*s)^2 + (r*q)^2 = (x^2 + y^2)*(q*s)^2.

    Substitute x = p/q and y = r/s, then expand.  Multiplying (x^2 + y^2) by
    (q*s)^2 distributes over the sum; the x term is (p/q)^2*(q*s)^2 =
    (p*s)^2 and the y term is (r/s)^2*(q*s)^2 = (r*q)^2.  The right side is
    exactly their sum.  q > 0 and s > 0 keep the two denominators nonzero.
    """
    with given(q > 0), given(s > 0), given(x == p / q), given(y == r / s):
        return show((p * s) ** 2 + (r * q) ** 2 == (x**2 + y**2) * (q * s) ** 2)
