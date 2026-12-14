"""Micro-obligation g2743 for consumer H21R-05 of the child `h21-return-map-differentiated`.

Canonical micro-obligation g2743, serving row H21R-05 of the child
`h21-return-map-differentiated` under parent H2 (see `m1-extract-h21-return-map-differentiated.md`).

Exact hypotheses:
    eta > 0;  eta^2 + 2 t eta = 1 - q;  -eps <= t <= eps;  0 <= q <= eps;  0 < eps <= 1/8.
Exact conclusion:
    eta < 2.
Single step:
    if eta >= 2 then eta^2 = 1 - q - 2 t eta <= 1 + 2 eps eta, so eta (eta - 2 eps) <= 1; but
    eta >= 2 gives eta (eta - 2 eps) >= 2 (7/4) = 7/2 > 1, a contradiction.

Read as the row it serves.  eta is the scaled outer spin length of the return map, t the scaled
spin coupling and q the scaled outer action; the eta quadratic is H21R-04
(`scaled_definition_of_c_gives_the_eta_equation`).  Row H21R-05 supplies the upper root bound
`eta < 2` that feeds the band C07 of the child (`scaled_outer_spin_is_near_one`, first block).
This file proves only that scalar implication.  It says nothing about the return map, the band,
the orbit, or any analytic estimate it feeds.

What this program checks, exactly, under the stated assumptions:
  * `the_upper_bound_on_eta_times_eta_minus_two_eps`: under eta > 0, the eta quadratic, t >= -eps
    and q >= 0, it shows eta (eta - 2 eps) <= 1.  This is the first half of the single step: the
    equality is used to replace eta^2, and t + eps >= 0 plus q >= 0 bound the rest by 1.
  * `the_floor_when_eta_is_at_least_two`: under the counterfactual eta >= 2 and eps <= 1/8, it
    shows eta (eta - 2 eps) >= 7/2.  This is the second half of the single step, stated under the
    negation of the desired conclusion.  It is a hypothetical used only to display the
    contradiction; it is not a hypothesis of the obligation.
  * `g2743_outer_spin_below_two`: under exactly the eight antecedents above it shows eta < 2.
    This is the literal micro-implication.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance,
    eta = 9/8, t = -1/8, q = 1/64, eps = 1/8, meeting every antecedent with eta < 2.  It records
    that the hypotheses are satisfiable together with a nonzero t and q.

What this program does NOT claim:
  * It does not prove the return map, the band C07, the outer spin being near one, `eta^2` within
    5 eps, or any dynamical fact of the child.  It is the one scalar inequality the consumer
    H21R-05 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The main theorem's
    explicit antecedents are exactly the eight above.  No case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from fractions import Fraction as Q

from chemlean import *


@theorem
def the_upper_bound_on_eta_times_eta_minus_two_eps():
    """eta > 0, eta^2 + 2 t eta = 1 - q, t >= -eps, q >= 0  ==>  eta (eta - 2 eps) <= 1.

    From the equality, eta^2 - 2 eps eta = 1 - q - 2 (t + eps) eta.  Since t + eps >= 0 and
    eta > 0 the last product is at most zero, so eta^2 - 2 eps eta <= 1 - q <= 1.
    """
    eta = unknown("eta")
    t = unknown("t")
    q = unknown("q")
    eps = unknown("eps")
    with given(eta > 0), given(eta**2 + 2 * t * eta == 1 - q), given(t >= -eps), given(q >= 0):
        return show(eta * (eta - 2 * eps) <= 1)


@theorem
def the_floor_when_eta_is_at_least_two():
    """eta >= 2, eps <= 1/8  ==>  eta (eta - 2 eps) >= 7/2.

    If eta >= 2 then eta - 2 eps >= 2 - 2 (1/8) = 7/4 > 0, and eta >= 2, so the product is at
    least 2 (7/4) = 7/2.  This is a statement under the false branch eta >= 2, not an antecedent
    of obligation g2743.
    """
    eta = unknown("eta")
    eps = unknown("eps")
    with given(eta >= 2), given(eps <= exact("1/8")):
        return show(eta * (eta - 2 * eps) >= exact("7/2"))


@theorem
def g2743_outer_spin_below_two():
    """eta > 0, eta^2 + 2 t eta = 1 - q, -eps <= t <= eps, 0 <= q <= eps, 0 < eps <= 1/8
    ==>  eta < 2.

    The exact eight antecedents of g2743.  If eta >= 2 the first helper bounds
    eta (eta - 2 eps) by 1 while the second floor bounds it below by 7/2, a contradiction, so
    eta < 2.  The search proves the claim from the antecedents directly.
    """
    eta = unknown("eta")
    t = unknown("t")
    q = unknown("q")
    eps = unknown("eps")
    with (
        given(eta > 0),
        given(eta**2 + 2 * t * eta == 1 - q),
        given(-eps <= t),
        given(t <= eps),
        given(q >= 0),
        given(q <= eps),
        given(eps > 0),
        given(eps <= exact("1/8")),
    ):
        return show(eta < 2)


ETA0, T0, Q0, EPS0 = Q(9, 8), Q(-1, 8), Q(1, 64), Q(1, 8)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """eta = 9/8, t = -1/8, q = 1/64, eps = 1/8: all antecedents hold and eta = 9/8 < 2.

    The quadratic is 81/64 - 18/64 = 63/64 = 1 - 1/64, and -1/8 <= t <= 1/8, 0 <= q <= 1/8,
    0 < eps <= 1/8 all hold.
    """
    return (
        ETA0 > 0
        and ETA0**2 + 2 * T0 * ETA0 == 1 - Q0
        and -EPS0 <= T0 <= EPS0
        and 0 <= Q0 <= EPS0
        and 0 < EPS0 <= Q(1, 8)
        and ETA0 < 2
    )


@main
def show_it():
    print("g2743 checked")
