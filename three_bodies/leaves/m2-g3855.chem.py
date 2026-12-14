"""Micro-obligation g3855 for consumer B4A2-12 (row B4A2-12 of m1-extract).

Canonical micro-obligation g3855, serving consumer B4A2-12 of the mechanical micro-ledger
`three_bodies/leaves/m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md` (child
`b4-m1-margin-a2-margin-iff-bounded-diameter`, parent M1), whose route name is
`the_passage_is_not_an_independent_step`.

Exact hypotheses (all of them, and nothing else):

    q_K(t*) = q_0;
    r(t*) <= q_K(t*) + eta;
    min r <= r(t*);
    eta >= 0.

Exact conclusion:

    min r <= q_0 + eta.

Single step:

    min r <= r(t*) <= q_K(t*) + eta = q_0 + eta.

Read as the row it serves.  `q_K(t*)` is the frozen osculating Kepler arc at the pericentre
time `t*`, `q_0` the osculating pericentre at the start of the period, `r(t*)` the true pair
gap at `t*`, `min r` the least pair gap over the phase, and `eta` the one-period proximity
error.  The hypothesis `q_K(t*) = q_0` is the pericentre value of the frozen arc at `t*`; the
hypothesis `r(t*) <= q_K(t*) + eta` is one half of the proximity input; `min r <= r(t*)` says
the least gap is no larger than the gap at `t*`.  The claim is the passage chain: the least gap
is bounded by `q_0 + eta`.  This file proves only that scalar implication; it makes no claim
that `t*` exists, that `q_K` is periodic, or that `q_0` is a pericentre of any orbit.

What this program checks, exactly, under the stated assumptions:
  * `the_middle_bound_is_q0_plus_eta`: q_K(t*) = q_0  ==>  q_K(t*) + eta = q_0 + eta.  The
    substitution that rewrites the right end of the chain.
  * `the_passage_is_not_an_independent_step`: the micro-obligation itself, under exactly the
    four antecedents above, giving min r <= q_0 + eta.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: one exact rational instance
    meeting every antecedent and the conclusion, so the antecedent set is not empty.

What this program does NOT claim:
  * It does not prove that `t*` exists, that the frozen arc is periodic, that a period or a
    pericentre time exists, that `q_0` equals the true pericentre, or any dynamical fact of
    the child.  It is the one scalar chain B4A2-12 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, no float, and no hidden desired conclusion in the givens.
    The antecedents are exactly the three relations and the one inequality above, and no case
    is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The names `min r`,
`q_0`, `q_K(t*)`, `r(t*)`, `eta` are the symbols of the B4A2-12 row; the order arithmetic
holds for any real values of them.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  No sign and no positivity is assumed of any of them
# beyond the four `given` antecedents below.
_min_r = unknown("min r")
_q0 = unknown("q0")
_qK = unknown("q_K t times")
_r_star = unknown("r t times")
_eta = unknown("eta")


# --- The substitution at the right end of the chain ---------------------------------------------


@theorem
def the_middle_bound_is_q0_plus_eta():
    """q_K(t*) = q_0  ==>  q_K(t*) + eta = q_0 + eta.

    The right end of the chain: substituting the pericentre value of the frozen arc at `t*`
    for the osculating pericentre `q_0`.  This is the only place the equality hypothesis is
    used.
    """
    with given(_qK == _q0):
        return show(_qK + _eta == _q0 + _eta)


# --- The micro-implication ---------------------------------------------------------------------


@theorem
def the_passage_is_not_an_independent_step():
    """q_K(t*) = q_0, r(t*) <= q_K(t*) + eta, min r <= r(t*), eta >= 0
    ==>  min r <= q_0 + eta.

    The chain min r <= r(t*) <= q_K(t*) + eta = q_0 + eta.  The first inequality is the
    hypothesis min r <= r(t*); the second is the proximity half r(t*) <= q_K(t*) + eta; the
    equality rewrites q_K(t*) to q_0.  These are exactly the four antecedents above (eta >= 0
    is carried as given; the chain does not need its sign) and exactly the conclusion.
    """
    with given(
        _qK == _q0,
        _r_star <= _qK + _eta,
        _min_r <= _r_star,
        _eta >= 0,
    ):
        return show(_min_r <= _q0 + _eta)


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------


QK0, Q00, RSTAR0, MINR0, ETA0 = Q(1), Q(1), Q(1), Q(9, 10), Q(1, 10)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """q_K(t*) = q_0 = 1, r(t*) = 1, min r = 9/10, eta = 1/10: every antecedent and the
    conclusion hold.

    Check: 1 = 1; 1 <= 1 + 1/10; 9/10 <= 1; 1/10 >= 0; and 9/10 <= 1 + 1/10.  The return
    value verifies each of them exactly in rational arithmetic, so the antecedent set is not
    empty and the implication is not vacuously true.
    """
    return (
        QK0 == Q00
        and RSTAR0 <= QK0 + ETA0
        and MINR0 <= RSTAR0
        and ETA0 >= 0
        and MINR0 <= Q00 + ETA0
    )


@main
def show_it():
    print("g3855: q_K(t*)=q_0, r(t*)<=q_K(t*)+eta, min r<=r(t*), eta>=0")
    print("give min r <= q_0 + eta; checked for every real r(t*), q_K(t*), q_0, min r, eta.")
