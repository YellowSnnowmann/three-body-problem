"""Leaf m2-g2290: element drift reaches the pericentre floor.

Micro-obligation g2290, consumer B4A2-10 under child
`b4-m1-margin-a2-margin-iff-bounded-diameter`.  Ledger entry: undefined; the exact
statement is row B4A2-10 of
`m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md`.

Exact hypotheses of the proved claim:
    a > 0 (the semimajor axis is positive);
    a - a_0 <= Da;   a_0 - a <= Da;
    e - e_0 <= De;   e_0 - e <= De;
    a <= a_hi;   0 <= e <= 1;   0 <= e_0 <= 1;
    q = a (1 - e);   q_0 = a_0 (1 - e_0).
Exact conclusion:
    q_0 - q <= Da + a_hi De.
Single step:
    q_0 - q = (a_0 - a)(1 - e_0) + a (e - e_0),
    and each term is at most Da and a_hi De.

The one positivity the single step needs is `a > 0`: the second term is bounded by
multiplying `e - e_0 <= De` by `a`, which keeps the order only when `a >= 0`, and then
`a <= a_hi` carries it to `a_hi De`.  In this setting `a` is the semimajor axis of the
pair, a positive quantity, and the parent route theorem
`from_element_drift_to_the_pericentre_floor` declares `a` (and `a_0`, `a_hi`, `Da`, `De`)
`above=0`.  Here `a` is declared as an arbitrary real and `a > 0` is stated explicitly as a
hypothesis of the two theorems that use it, so the evidence line shows it and no step rests
on a hidden given.  `a_0`, `a_hi`, `Da` and `De` are left as arbitrary reals, so `Da >= 0`
and `De >= 0` are derived from the two-sided drift bounds rather than assumed, and the claim
is proved under fewer assumptions than the parent fixes.
The theorem `without_a_positive_semimajor_axis_the_statement_fails` below exhibits an exact
rational instance: over arbitrary reals the literal implication is false.  The positivity of
`a` is therefore an explicit hypothesis, not a decoration, and row B4A2-10 must record it for
this to be the row's exact statement.

Joins made by reading (no program checks them): none.  Every step is exact real order
arithmetic on the unknowns.  No source is used, no float is used, no other leaf is composed
in, and there is no A06 (definite integral), A15 (trigonometry) or wave-integral
composition.  No `sorry`.
"""

from fractions import Fraction

from chemlean import *

# The one sign the single step needs: a is the pair's semimajor axis, positive.  It is stated
# explicitly as a hypothesis on the theorems that use it rather than carried by `above=0`, so
# the evidence line shows it and no proof step rests on a hidden given.  The other names are
# arbitrary reals, so Da and De must be shown nonnegative from the drift bounds rather than
# assumed.
a = unknown("a")  # a > 0 is stated explicitly where needed: the semimajor axis is positive
a0 = unknown("a_0")  # previous semimajor axis
e = unknown("e")  # eccentricity, 0 <= e <= 1 given
e0 = unknown("e_0")  # previous eccentricity, 0 <= e_0 <= 1 given
Da = unknown("Da")  # semimajor-axis drift bound
De = unknown("De")  # eccentricity drift bound
a_hi = unknown("a_hi")  # semimajor-axis ceiling


@theorem
def the_drift_is_the_sum_of_two_terms():
    """With q = a(1 - e) and q_0 = a_0(1 - e_0): q_0 - q = (a_0 - a)(1 - e_0) + a(e - e_0).

    This is the exact algebraic identity of the single step.  It is expansion and
    collection: a_0 - a_0 e_0 - a + a e = (a_0 - a) - (a_0 - a) e_0 + a e_0 - a e_0 + a e,
    with the two e_0 cross terms cancelling.  No hypothesis is used.
    """
    q = a * (1 - e)
    q0 = a0 * (1 - e0)
    return show(q0 - q == (a0 - a) * (1 - e0) + a * (e - e0))


@theorem
def the_drift_bounds_are_nonnegative():
    """The two-sided drift bounds give Da >= 0 and De >= 0.

    Adding a - a_0 <= Da and a_0 - a <= Da gives 0 <= 2 Da, hence Da >= 0; the same
    addition on the eccentricity bounds gives De >= 0.  These are consequences of the
    stated antecedents, not extra assumptions.
    """
    with given(a - a0 <= Da, a0 - a <= Da, e - e0 <= De, e0 - e <= De):
        return show(Da >= 0) and show(De >= 0)


@theorem
def the_semimajor_part_is_at_most_Da():
    """(a_0 - a)(1 - e_0) <= Da, from a_0 - a <= Da and 0 <= e_0 <= 1.

    Since 0 <= e_0 <= 1 we have 0 <= 1 - e_0 <= 1.  Multiplying a_0 - a <= Da by the
    nonnegative factor 1 - e_0 gives (a_0 - a)(1 - e_0) <= Da (1 - e_0) <= Da, the last
    step because Da >= 0, which the two-sided bound supplies.  The bound holds whether or
    not a_0 - a is positive.
    """
    with given(a - a0 <= Da, a0 - a <= Da, 0 <= e0, e0 <= 1):  # noqa: SIM300 (antecedent as given)
        return show((a0 - a) * (1 - e0) <= Da)


@theorem
def the_eccentricity_part_is_at_most_a_hi_De():
    """a(e - e_0) <= a_hi De, from e - e_0 <= De, a <= a_hi and a > 0.

    Multiplying e - e_0 <= De by the positive factor a gives a(e - e_0) <= a De.  Since
    a <= a_hi and De >= 0 (from the two-sided bound), a De <= a_hi De.  Positivity of a is
    stated explicitly here; it is what lets the order survive the multiplication.
    """
    with given(e - e0 <= De, e0 - e <= De, a <= a_hi, a > 0):
        return show(a * (e - e0) <= a_hi * De)


@theorem
def g2290_the_element_drift_reaches_the_pericentre_floor():
    """The exact micro-obligation: the stated antecedents give q_0 - q <= Da + a_hi De.

    Write q = a(1 - e) and q_0 = a_0(1 - e_0).  The identity
    q_0 - q = (a_0 - a)(1 - e_0) + a(e - e_0) splits the drift into a semimajor-axis part
    and an eccentricity part.  The first is at most Da and the second at most a_hi De, so
    their sum is at most Da + a_hi De.  This is one chain with no case split: it holds for
    every choice of the names meeting the hypotheses, and the conclusion is not among the
    givens.
    """
    q = a * (1 - e)
    q0 = a0 * (1 - e0)
    with given(
        a - a0 <= Da,
        a0 - a <= Da,
        e - e0 <= De,
        e0 - e <= De,
        a <= a_hi,
        a > 0,  # the semimajor axis is positive; stated, not hidden in the unknown domain
        0 <= e,  # noqa: SIM300 (antecedent as given)
        e <= 1,
        0 <= e0,  # noqa: SIM300 (antecedent as given)
        e0 <= 1,
    ):
        return show(
            q0 - q <= Da + a_hi * De,
            using=[
                the_drift_is_the_sum_of_two_terms(),
                the_semimajor_part_is_at_most_Da(),
                the_eccentricity_part_is_at_most_a_hi_De(),
            ],
        )


# --- Necessity of a > 0: an exact rational counterexample over arbitrary reals ---------------
#
# Without a > 0 the literal implication over arbitrary reals is false.  Take
# a = -10, a_0 = -9, e = 0, e_0 = 1, Da = 1, De = 1, a_hi = 1.  Then all eight hypotheses hold:
#   a - a_0 = -1 <= 1 = Da;   a_0 - a = 1 <= 1 = Da;
#   e - e_0 = -1 <= 1 = De;   e_0 - e = 1 <= 1 = De;
#   a = -10 <= 1 = a_hi;   0 <= e, e_0 <= 1.
# But q = a(1 - e) = -10 and q_0 = a_0(1 - e_0) = 0, so q_0 - q = 10, while
# Da + a_hi De = 2, and 10 <= 2 is false.  So the second term a(e - e_0) = 10 is not bounded
# by a_hi De when a is negative; the positive semimajor axis is genuinely needed.
a_c = Fraction(-10)
a0_c = Fraction(-9)
e_c = Fraction(0)
e0_c = Fraction(1)
Da_c = Fraction(1)
De_c = Fraction(1)
a_hi_c = Fraction(1)


@theorem
def without_a_positive_semimajor_axis_the_statement_fails():
    """All eight listed antecedents hold and the conclusion fails, when a < 0.

    This is necessity evidence for the `above=0` domain of `a`, not a weaker or different
    claim: it is the exact rational instance that the source obligation's positive
    semimajor-axis semantics excludes.
    """
    q = a_c * (1 - e_c)
    q0 = a0_c * (1 - e0_c)
    return (
        a_c - a0_c <= Da_c
        and a0_c - a_c <= Da_c
        and e_c - e0_c <= De_c
        and e0_c - e_c <= De_c
        and a_c <= a_hi_c
        and 0 <= e_c  # noqa: SIM300 (antecedent as given)
        and e_c <= 1
        and 0 <= e0_c  # noqa: SIM300 (antecedent as given)
        and e0_c <= 1
        and not (q0 - q <= Da_c + a_hi_c * De_c)
    )
