"""Micro-obligation g3441 for consumers B-28 and B4A2-15.

Canonical micro-obligation g3441.  Consumers:
  * B-28, the child `B (Safe and bounded)` of Q in `m1-extract-b.md` (row B-28);
  * B4A2-15, the leaf b4-m1-margin-a2-margin-iff-bounded-diameter (its
    `the_strict_floor_becomes_a_fresh_launch_margin` step), also recorded as M1-02 in
    `m1-extract-m.md`.

Exact hypotheses:
    q0 >= d + delta / 2
    Q0 = 2 a0 - q0
    a0 >= q0
    a0 <= a_hi
    q0 <= Q0
    a0 > 0
    a_hi > 0
    delta > 0

Exact conclusion:
    kappa (q0 - d)(Q0 - d) / a0 >= kappa (delta / 2)^2 / a_hi

Single step: Q0 - d >= q0 - d >= delta / 2, and replacing a0 by the larger a_hi in the
denominator weakens the quotient.

Read the conclusion as the row it serves.  q0 is the osculating pericentre and Q0 the
osculating apocentre of a launch orbit, with a0 its semi-major axis and a_hi the uniform
upper bound on the semi-major axis.  The quotient J = kappa (q0 - d)(Q0 - d) / a0 is the
launch margin against the hit distance d; the right side is the fresh floor
j_* = kappa (delta / 2)^2 / a_hi.  The step says the strict gap floor clears both factors
(q0 - d) and (Q0 - d) by delta / 2, and the semi-major axis is no larger than a_hi, so the
margin is at least the floor.  kappa is a positive constant of the model; its positivity is
carried by the symbol's domain, exactly as in the parent leaf, and is not one of the
antecedents of this micro-implication.

What this program checks, exactly, under the stated assumptions:
  * `the_two_gaps_clear_half_the_slack`: under the gap, the apocentre identity, a0 >= q0,
    q0 <= Q0 and delta > 0, it shows both q0 - d >= delta / 2 and Q0 - d >= delta / 2.
  * `the_larger_semi_major_axis_has_the_smaller_reciprocal`: under a0 > 0, a_hi > 0 and
    a0 <= a_hi, it shows 1 / a0 >= 1 / a_hi.
  * `g3441`: under exactly the eight antecedents above, it shows the conclusion.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational
    instance meeting every antecedent and the conclusion.

What this program does NOT claim:
  * It does not prove that the launch orbit exists, that J is realised at a launch, that any
    gap is positive, or any dynamical fact of node B.  It is the one scalar inequality the
    consumers B-28 and B4A2-15 take from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents
    are exactly the eight above, and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The names q0, Q0, a0,
a_hi, d, delta, kappa are the symbols of row B-28; the algebra holds for any real values of
them meeting the hypotheses.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  `kappa` is a positive constant of the model, as in
# b4-m1-margin-a2-margin-iff-bounded-diameter.chem.py; its positivity is the symbol's domain,
# not an extra `given`.  Every other symbol takes any real value until a `given` constrains it.
kap = unknown("kappa", above=0)
q0 = unknown("q0")
Q0 = unknown("Q0")
a0 = unknown("a0")
a_hi = unknown("a_hi")
d = unknown("d")
delta = unknown("delta")


# --- The two gap lower bounds ----------------------------------------------------------------


@theorem
def the_two_gaps_clear_half_the_slack():
    """q0 >= d + delta/2, Q0 = 2 a0 - q0, a0 >= q0, q0 <= Q0, delta > 0
    ==> q0 - d >= delta/2 and Q0 - d >= delta/2.

    The first bound is the floor rearranged.  For the second, Q0 >= q0 gives
    Q0 - d >= q0 - d, and q0 - d is already at least delta/2.
    """
    with given(
        q0 >= d + delta / 2,
        2 * a0 - q0 == Q0,
        a0 >= q0,
        q0 <= Q0,
        delta > 0,
    ):
        return show(q0 - d >= delta / 2) and show(Q0 - d >= delta / 2)


# --- The denominator comparison -------------------------------------------------------------


@theorem
def the_larger_semi_major_axis_has_the_smaller_reciprocal():
    """a0 > 0, a_hi > 0, a0 <= a_hi ==> 1 / a0 >= 1 / a_hi.

    The reciprocals of two positive numbers are ordered oppositely to the numbers; replacing
    the denominator a0 by the larger a_hi can only weaken the quotient.
    """
    with given(a0 > 0, a_hi > 0, a0 <= a_hi):
        return show(1 / a0 >= 1 / a_hi)


# --- The micro-implication ------------------------------------------------------------------


@theorem
def g3441():
    """q0 >= d + delta/2, Q0 = 2 a0 - q0, a0 >= q0, a0 <= a_hi, q0 <= Q0, a0 > 0,
    a_hi > 0, delta > 0
    ==> kappa (q0 - d)(Q0 - d)/a0 >= kappa (delta/2)^2/a_hi.

    Both gap factors are at least delta/2, so their product is at least (delta/2)^2.  The
    positive denominator a0 is at most a_hi, so 1/a0 is at least 1/a_hi.  Multiplying the two
    lower bounds gives (q0 - d)(Q0 - d)/a0 >= (delta/2)^2/a_hi, and kappa > 0 preserves it.
    """
    with given(
        q0 >= d + delta / 2,
        2 * a0 - q0 == Q0,
        a0 >= q0,
        a0 <= a_hi,
        q0 <= Q0,
        a0 > 0,
        a_hi > 0,
        delta > 0,
        example=[
            kap == 2,
            q0 == 1,
            Q0 == 3,
            a0 == 2,
            a_hi == 3,
            d == 0,
            delta == 1,
        ],
    ):
        return show(kap * (q0 - d) * (Q0 - d) / a0 >= kap * (delta / 2) * (delta / 2) / a_hi)


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion -----------


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """kappa = 2, q0 = 1, Q0 = 3, a0 = 2, a_hi = 3, d = 0, delta = 1: the eight antecedents
    hold, and 2 (1 - 0)(3 - 0)/2 = 3 >= 1/6 = 2 (1/2)^2/3."""
    k0, qq, QQ, aa, ah, dd, de = Q(2), Q(1), Q(3), Q(2), Q(3), Q(0), Q(1)
    return (
        qq >= dd + de / 2
        and 2 * aa - qq == QQ
        and aa >= qq
        and aa <= ah
        and qq <= QQ
        and aa > 0
        and ah > 0
        and de > 0
        and k0 * (qq - dd) * (QQ - dd) / aa >= k0 * (de / 2) * (de / 2) / ah
    )


@main
def show_it():
    print("g3441 checked")
