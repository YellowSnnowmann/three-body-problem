"""Micro-obligation g0603 for consumers B-27 and B4A2-14.

Canonical micro-obligation g0603.  Consumers:
  * B-27, the child `B (Safe and bounded)` of Q in LEAF_B.md;
  * B4A2-14, the leaf b4-m1-margin-a2-margin-iff-bounded-diameter (its
    `the_floor_becomes_a_fresh_launch_margin` step).

Exact hypotheses:
  * min r >= d + delta
  * min r <= q0 + eps0
  * eps0 <= delta / 2
  * delta > 0

Exact conclusion: q0 >= d + delta / 2.

Single step: q0 >= min r - eps0 >= d + delta - delta / 2.

Read the conclusion as the row it serves.  A gap floor `min r >= d + delta`, an
osculating-pericentre localisation `min r <= q0 + eps0`, and an error bound
`eps0 <= delta / 2` together put the osculating pericentre `q0` a half-slack above the
hit distance `d`.  This is the non-circular step that turns the strict floor `d + delta`
into the fresh launch margin `J >= kappa (delta / 2)^2 / a_hi` in B4A2-14 and supplies the
same floor-to-pericentre step to B-27.  The conclusion is NOT assumed anywhere.

What this program checks, exactly, under the stated assumptions:
  * `g0603`: under the four hypotheses above, q0 >= d + delta / 2.
    q0 >= min r - eps0 comes from min r <= q0 + eps0; then
    min r - eps0 >= (d + delta) - (delta / 2) = d + delta / 2.
  * `the_upper_bound_becomes_a_lower_bound_on_q0`: min r <= q0 + eps0 ==> q0 >= min r - eps0.
  * `the_floor_and_the_error_bound_combine`: min r >= d + delta and eps0 <= delta / 2
    ==> min r - eps0 >= d + delta / 2.
  * `the_middle_term_is_the_half_slack`: with no assumption, d + delta - delta / 2
    = d + delta / 2, the arithmetic of the middle of the single step.

What this program does NOT claim:
  * It makes no dynamical, geometric or flow claim.  It does not assert that a floor
    `min r >= d + delta` holds, nor that `q0` is a pericentre of any orbit; those are the
    hypotheses and read-only joins of the consumer leaves, none used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every quantity is a real unknown.
  * No join is made by reading: the only antecedents are the four inequalities above.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *


@theorem
def the_middle_term_is_the_half_slack():
    """With no assumption: d + delta - delta / 2 = d + delta / 2.

    This pins the middle term of the single step q0 >= min r - eps0
    >= d + delta - delta / 2: subtracting half the slack delta leaves the half-slack
    bound d + delta / 2.
    """
    d = unknown("d")
    delta = unknown("delta")
    return show(d + delta - delta / 2 == d + delta / 2)


@theorem
def the_upper_bound_becomes_a_lower_bound_on_q0():
    """min r <= q0 + eps0  ==>  q0 >= min r - eps0.

    The first half of the single step: rearranging the localisation
    min r <= q0 + eps0 gives a lower bound on the osculating pericentre q0 in terms of
    the actual least gap min r and the error eps0.
    """
    minr = unknown("min r")
    q0 = unknown("q0")
    eps0 = unknown("eps0")
    with given(minr <= q0 + eps0):
        return show(q0 >= minr - eps0)


@theorem
def the_floor_and_the_error_bound_combine():
    """min r >= d + delta, eps0 <= delta / 2, delta > 0  ==>  min r - eps0 >= d + delta / 2.

    The second half of the single step: the floor min r >= d + delta and the error bound
    eps0 <= delta / 2 give min r - eps0 >= (d + delta) - (delta / 2) = d + delta / 2.
    """
    minr = unknown("min r")
    eps0 = unknown("eps0")
    d = unknown("d")
    delta = unknown("delta")
    with given(minr >= d + delta, eps0 <= delta / 2, delta > 0):
        return show(minr - eps0 >= d + delta / 2)


@theorem
def g0603():
    """The micro-obligation g0603, exactly.

    Under exactly
        min r >= d + delta,  min r <= q0 + eps0,  eps0 <= delta / 2,  delta > 0,
    conclude
        q0 >= d + delta / 2.

    Single step: q0 >= min r - eps0 >= d + delta - delta / 2 = d + delta / 2.  The first
    inequality is the rearrangement of min r <= q0 + eps0; the second is the floor
    min r >= d + delta together with eps0 <= delta / 2; the equality is the half-slack
    arithmetic.  This is the exact conclusion, with the four antecedents and nothing else.
    """
    minr = unknown("min r")
    q0 = unknown("q0")
    eps0 = unknown("eps0")
    d = unknown("d")
    delta = unknown("delta")
    with given(
        minr >= d + delta,
        minr <= q0 + eps0,
        eps0 <= delta / 2,
        delta > 0,
    ):
        return show(q0 >= d + delta / 2)
