"""Micro-obligation g1075, serving consumers O1-02 (child O1) and R7-E08
(child r7-soft-exclusion-impossible, child of parent R).

Canonical micro-obligation g1075.  Exact hypotheses: q in Q, q > 0, r in R,
r > 0, r^2 = q.  Exact conclusion: 1/r = r/q.  Single step: multiply numerator
and denominator of 1/r by r; substitute r*r = q.

The single step in full: for r != 0,

    1/r = (1*r)/(r*r) = r/(r*r),

and substituting the hypothesis r*r = q into the denominator gives r/q.  The
two consumer rows state the same identity: O1-02 of m1-extract-o1.md under
r > 0, r^2 = q, and R7-E08 of m1-extract-r7-soft-exclusion-impossible.md under
q in Q, q > 0, r in R, r > 0, r^2 = q.  This leaf takes the union as its exact
antecedents: q in Q, q > 0, r real, r > 0, r*r = q.  q > 0 is not an extra
constraint over O1-02: from r > 0 and r*r = q the square q is positive, which
`the_square_is_positive` records.

What this program checks, exactly, under the stated assumptions:

  * `multiplying_numerator_and_denominator_by_r_keeps_the_value`: under
    r > 0,  1/r = r/(r*r).  This is the first half of the single step.
  * `the_square_is_positive`: under r > 0 and r*r = q,  q > 0.  So the q > 0
    antecedent of R7-E08 is implied by the r > 0, r^2 = q antecedents of
    O1-02, and adding it adds no case.
  * `substituting_the_square_gives_r_over_q`: under q > 0, r > 0, r*r = q,
    r/(r*r) = r/q.  This is the second half of the single step.
  * `g1075`: under exactly the stated antecedents, 1/r = r/q.
  * `the_two_halves_of_the_single_step`: under the stated antecedents, both
    halves of the single step and their chain, each stated separately.
  * `a_rational_instance_satisfies_the_identity`: one exact rational instance,
    q = 49/25, r = 7/5, where every quantity is exact and the identity holds.

Every equality is chemlean's exact symbolic arithmetic over real unknowns; no
float is used.  chemlean has no predicate for "q is in Q", so the rational
typing q in Q of R7-E08 is carried by the statement, not by an algebraic
hypothesis; it is not needed for the identity, which holds for every real q
with q > 0, r > 0, r*r = q.  The proof consumes only q > 0, r > 0 and
r*r = q, exactly the scalar antecedents.  No `sorry`, no cited source, no
A06/A15/wave-integral composition, no composition dependency between theorems,
and no hand join.
"""

from chemlean import *

q = unknown("q")
r = unknown("r")


@theorem
def multiplying_numerator_and_denominator_by_r_keeps_the_value():
    """Under r > 0:  1/r = r/(r*r).

    Multiplying numerator and denominator of 1/r by the same nonzero r leaves
    the fraction unchanged: (1*r)/(r*r) = r/(r*r).  r > 0 supplies r != 0.
    """
    with given(r > 0):
        return show(1 / r == r / (r * r))


@theorem
def the_square_is_positive():
    """Under r > 0 and r*r = q:  q > 0.

    The square of a nonzero real is positive, and r > 0 gives r != 0; with
    r*r = q this is q > 0.  So the q > 0 antecedent of R7-E08 follows from the
    r > 0, r^2 = q antecedents of O1-02, and it excludes no case of the row.
    """
    with given(r > 0, r * r == q):
        return show(q > 0)


@theorem
def substituting_the_square_gives_r_over_q():
    """Under q > 0, r > 0, r*r = q:  r/(r*r) = r/q.

    Substituting the hypothesis r*r = q into the denominator of r/(r*r) gives
    r/q.  q > 0 keeps q != 0, so the right-hand fraction is defined.
    """
    with given(q > 0, r > 0, r * r == q):
        return show(r / (r * r) == r / q)


@theorem
def g1075():
    """Under q in Q, q > 0, r real, r > 0, r*r = q:  1/r = r/q.

    The obligation.  First 1/r = r/(r*r), multiplying numerator and denominator
    by the nonzero r; then r*r = q turns the denominator into q.  Hence
    1/r = r/q.  The antecedents are exactly the stated ones; q in Q is the
    rational typing of the row and does not enter the algebra.
    """
    with given(q > 0, r > 0, r * r == q):
        return show(1 / r == r / q)


@theorem
def the_two_halves_of_the_single_step():
    """Under q > 0, r > 0, r*r = q: both halves of the single step and the chain.

    Spells the single step out in its own words, without calling another
    theorem:

        1/r = r/(r*r)        (multiply numerator and denominator by r)
        r/(r*r) = r/q        (substitute r*r = q)
        1/r = r/q            (the chain)

    No composition dependency: each link is checked here directly.
    """
    with given(q > 0, r > 0, r * r == q):
        return show(1 / r == r / (r * r)) and show(r / (r * r) == r / q) and show(1 / r == r / q)


@theorem
def a_rational_instance_satisfies_the_identity():
    """A check, not the proof: q = 49/25, r = 7/5 gives 1/r = r/q = 5/7.

    Every number is an exact rational; r = 7/5 is the positive root of
    q = (7/5)^2 = 49/25, so the antecedents hold and the identity is evaluated
    exactly.  The symbolic theorem `g1075` is what covers every case.
    """
    qq = exact("49/25")
    rr = exact("7/5")
    return (
        show(qq > 0)
        and show(rr > 0)
        and show(rr * rr == qq)
        and show(1 / rr == rr / qq)
        and show(1 / rr == exact("5/7"))
    )


@main
def show_it():
    print("g1075 checked")
