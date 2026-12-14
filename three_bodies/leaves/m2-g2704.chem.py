"""Micro-obligation g2704 for consumer B4A2-11 (the proximity localises the periapsis).

Canonical micro-obligation g2704, serving row B4A2-11 of the mechanical micro-ledger
`three_bodies/leaves/m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md`
(child `b4-m1-margin-a2-margin-iff-bounded-diameter`, parent M1).

The ledger entry is "undefined"; the exact statement is the one supplied with this leaf, and
it is row B4A2-11 of that extract, whose route name is
`the_proximity_localises_the_periapsis`.

Exact hypotheses (all of them, and nothing else):

    min r <= q_0 + eta;
    min r >= q_0 - eps;
    eta <= eps_0;
    eps <= eps_0;
    eps_0 > 0.

Exact conclusion:

    min r - q_0 <= eps_0  and  q_0 - min r <= eps_0.

Single step: subtract q_0 from each bound and use eta, eps <= eps_0.

Read as the row it serves.  `min r` is the least pair gap over the phase, `q_0` the
osculating pericentre at the start of the period, and `eta`, `eps` the two one-period
proximity errors, both bounded by `eps_0`.  The claim is that the least gap `min r` and the
osculating pericentre `q_0` are within `eps_0` of each other: the two one-sided bounds
`min r <= q_0 + eta` and `min r >= q_0 - eps`, with `eta, eps <= eps_0`, squeeze the
difference `min r - q_0` into `[-eps_0, eps_0]`.  This is the "proximity localises the
periapsis" step the consumer feeds to B4A2-12 through B4A2-14.  This file proves only that
scalar implication; it makes no claim that `min r` is attained, that a period exists, or that
`q_0` is a pericentre of any orbit.

What this program checks, exactly, under the stated assumptions:
  * `the_upper_bound_gives_the_first_half`: min r <= q_0 + eta and eta <= eps_0
    ==> min r - q_0 <= eps_0.  The upper localisation against the larger error.
  * `the_lower_bound_gives_the_second_half`: min r >= q_0 - eps and eps <= eps_0
    ==> q_0 - min r <= eps_0.  The lower localisation against the larger error.
  * `the_proximity_localises_the_periapsis`: the micro-obligation itself, under exactly the
    five antecedents above, giving both halves of the conclusion.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: one exact rational instance
    meeting every antecedent and the conclusion, so the antecedent set is not empty.

What this program does NOT claim:
  * It does not prove that `min r` is attained, that a period or a pericentre time exists,
    that `q_0` equals the true pericentre, or any dynamical fact of the child.  It is the
    one scalar implication B4A2-11 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, no float, and no hidden desired conclusion in the givens.
    The antecedents are exactly the three inequalities and the one strict inequality above,
    and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The names `min r`, `q_0`,
`eta`, `eps`, `eps_0` are the symbols of the B4A2-11 row; the order arithmetic holds for any
real values of them.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  No sign is assumed of any of them silently: every fact
# about them is one of the five `given` antecedents in `the_proximity_localises_the_periapsis`.
_min_r = unknown("min r")
_q0 = unknown("q0")
_eta = unknown("eta")
_eps = unknown("eps")
_eps0 = unknown("eps0")


# --- The first half: the upper localisation ----------------------------------------------------


@theorem
def the_upper_bound_gives_the_first_half():
    """min r <= q_0 + eta and eta <= eps_0  ==>  min r - q_0 <= eps_0.

    Subtract `q_0` from the upper localisation to get `min r - q_0 <= eta`, and `eta <= eps_0`
    then bounds it by `eps_0`.  This is the first half of the single step, using exactly the
    upper localisation and the `eta` error bound.
    """
    with given(_min_r <= _q0 + _eta, _eta <= _eps0):
        return show(_min_r - _q0 <= _eps0)


# --- The second half: the lower localisation ---------------------------------------------------


@theorem
def the_lower_bound_gives_the_second_half():
    """min r >= q_0 - eps and eps <= eps_0  ==>  q_0 - min r <= eps_0.

    Subtract `q_0` from the lower localisation to get `min r - q_0 >= -eps`, i.e.
    `q_0 - min r <= eps`, and `eps <= eps_0` then bounds it by `eps_0`.  This is the second
    half of the single step, using exactly the lower localisation and the `eps` error bound.
    """
    with given(_min_r >= _q0 - _eps, _eps <= _eps0):
        return show(_q0 - _min_r <= _eps0)


# --- The micro-implication ---------------------------------------------------------------------


@theorem
def g2704():
    """min r <= q_0 + eta, min r >= q_0 - eps, eta <= eps_0, eps <= eps_0, eps_0 > 0
    ==>  min r - q_0 <= eps_0 and q_0 - min r <= eps_0.

    The two halves together: the upper bound gives the first inequality and the lower bound
    gives the second, each after subtracting `q_0` and using the corresponding error bound.
    These are exactly the two conclusions of g2704 (row B4A2-11) and exactly the five
    antecedents above.  `eps_0 > 0` is one of the antecedents and is carried as given; the two
    order conclusions do not need its sign.
    """
    with given(
        _min_r <= _q0 + _eta,
        _min_r >= _q0 - _eps,
        _eta <= _eps0,
        _eps <= _eps0,
        _eps0 > 0,
    ):
        return show(_min_r - _q0 <= _eps0) and show(_q0 - _min_r <= _eps0)


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------

MINR0, Q00, ETA0, EPS0i, EPS0_0 = Q(21, 20), Q(1), Q(1, 10), Q(1, 10), Q(1, 4)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """min r = 21/20, q_0 = 1, eta = 1/10, eps = 1/10, eps_0 = 1/4: every antecedent and both
    halves of the conclusion hold.

    Check: min r = 21/20 = 1.05, q_0 + eta = 1.1, q_0 - eps = 0.9, so
    `min r <= q_0 + eta` and `min r >= q_0 - eps` hold; eta = eps = 1/10 <= 1/4 = eps_0 and
    eps_0 > 0; and min r - q_0 = 1/20 <= 1/4, q_0 - min r = -1/20 <= 1/4.  Every antecedent is
    met and the conclusion is true, so the implication is not vacuous.  This instance is
    evidence only and not a weaker or different claim.
    """
    return (
        MINR0 <= Q00 + ETA0
        and Q00 - EPS0i <= MINR0
        and ETA0 <= EPS0_0
        and EPS0i <= EPS0_0
        and EPS0_0 > 0
        and MINR0 - Q00 <= EPS0_0
        and Q00 - MINR0 <= EPS0_0
    )


@main
def show_it():
    print("g2704 checked")
