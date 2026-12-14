"""Exact scalar checks for the shared join H-J-IVT (attempt a2; see the .md beside it).

The join: a continuous advance `A` on an interval of eccentricities, whose values have a spread
of at least `c0/p^3 >= 2 pi > pi > 0`, attains a quarter turn `pi/2 + k pi`; hence `A mod pi`
attains the quarter-turn residue.  The rule is the intermediate value theorem fed by a target
chosen between the two spread endpoints.

The .md proves the medium-value rule twice: the shifted-bisection proof of record, and the
supremum proof of the earlier leaf as an independent check.  The bisection proof's non-algebraic
ingredient is the nested-interval property (completeness); its target choice uses the floor
property of the integers.  Chemlean cannot check continuity, the nested-interval limit, or the
floor step.  This program checks only the ordered-field arithmetic the hand proof feeds to
them:

  * the spread `c0/p^3 >= 2 PI >= PI > 0` from `p^3 (2 PI) <= c0` and `PI > 3`;
  * the placement `alpha < t`, `t - alpha <= PI`, `beta - alpha >= PI` implies
    `alpha < t <= beta`: the exact bracketing a sign-change IVT consumes;
  * the midpoint splits the search interval into two equal halves, and the halved length is
    positive and strictly smaller, so the bisection is proper;
  * targets `r + k PI` are exactly `PI` apart;
  * a quarter turn `A = PI/2 + k PI` satisfies `(A - PI/2)/PI = k`, i.e. it is the
    quarter-turn residue `pi/2` modulo `pi`.

No float, no sorry, no new read join.  The limit "a nested sequence of halved closed intervals
has a common point" and the floor "there is an integer in every half-open interval of length 1"
are stated as the analysis base in the .md; they are not proved here and not claimed to be.
"""

from chemlean import *


@theorem
def the_advance_spread_is_at_least_two_pi():
    """For c0 > 0, p > 0 and p^3 (2 PI) <= c0, the spread c0/p^3 is at least 2 PI.

    This is the task's exponent count.  p^3 is positive, so dividing c0 by p^3 gives at least
    2 PI.  It does not say where the spread comes from; that is the consumer's J-KEPLER together
    with the band's variation in `e`, and it is a hypothesis of H-J-IVT.
    """
    c0, p, PI = unknown("c0"), unknown("p"), unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return show(c0 / p**3 >= 2 * PI)


@theorem
def the_advance_spread_exceeds_pi_and_is_positive():
    """The same threshold gives c0/p^3 >= PI and c0/p^3 > 0.

    This is the `L >= pi > 0` hypothesis of the rule in the task's own constants.
    """
    c0, p, PI = unknown("c0"), unknown("p"), unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return show(c0 / p**3 >= PI) and show(c0 / p**3 > 0) and show(2 * PI > PI) and show(PI > 0)


@theorem
def the_floor_target_strictly_enters_the_spread():
    """If alpha < t, t - alpha <= PI and beta - alpha >= PI, then alpha < t <= beta.

    This is exactly the bracketing of the bisection.  The target `t = pi/2 + k pi` is chosen by
    the floor step so that it is the first target strictly above alpha; it then lies at most PI
    above alpha, hence inside the spread.  The signs at the two ends are strict at alpha and
    non-strict at beta, which makes the sign-change IVT apply in its strict form.

    It is the arithmetic half only; the existence of such an integer `k` is the floor property
    of the integers, stated as analysis base B1 in the .md.
    """
    alpha, t, beta, PI = unknown("alpha"), unknown("t"), unknown("beta"), unknown("PI")
    with given(PI > 0, alpha < t, t - alpha <= PI, beta - alpha >= PI):
        return show(alpha < t) and show(t <= beta) and show(alpha < beta)


@theorem
def a_whole_turn_of_slack_covers_both_endpoint_orders():
    """With beta - alpha >= 2 PI and PI > 0, the ordered spread is at least PI.

    The rule only needs `>= PI`; the consumer supplies `>= 2 PI`.  The factor two is unused
    slack, and it is what makes the conclusion robust even if only the diameter of the value set
    (not a closed attained interval) is known, since an interval of length strictly greater than
    PI cannot have two consecutive targets as its two excluded ends.
    """
    alpha, beta, PI = unknown("alpha"), unknown("beta"), unknown("PI")
    with given(PI > 0, beta - alpha >= 2 * PI):
        return show(beta - alpha >= PI) and show(2 * PI > PI) and show(2 * PI > 0)


@theorem
def the_midpoint_splits_the_search_interval_in_half():
    """For u < v, m = (u + v)/2 lies strictly between u and v and splits the length equally.

    These are the two facts that make every bisection step a genuine halving: the chosen half
    has length exactly half the previous one, and it is a nontrivial closed interval.
    """
    u, v = unknown("u"), unknown("v")
    with given(u < v):
        m = (u + v) / 2
        return (
            show(m - u == (v - u) / 2)
            and show(v - m == (v - u) / 2)
            and show(m > u)
            and show(m < v)
        )


@theorem
def a_halved_length_is_positive_and_strictly_smaller():
    """For a positive length L, L/2 is positive and strictly less than L.

    So the nested intervals of the bisection are non-degenerate at every finite stage and their
    lengths strictly decrease.  The limit "lengths tend to zero" is analysis, not algebra.
    """
    L = unknown("L")
    with given(L > 0):
        return show(L / 2 > 0) and show(L / 2 < L)


@theorem
def the_targets_are_exactly_pi_apart():
    """(r + (k + 1) PI) - (r + k PI) = PI for every real r, k and every PI.

    A residue recurs with period PI, so an interval whose length exceeds PI contains a
    representative of every residue in its interior.  Exact field arithmetic.
    """
    r, k, PI = unknown("r"), unknown("k"), unknown("PI")
    return show((r + (k + 1) * PI) - (r + k * PI) == PI)


@theorem
def a_quarter_turn_plus_k_pi_is_the_quarter_turn_residue():
    """If A = PI/2 + k PI and PI > 0, then (A - PI/2)/PI = k, so A is PI/2 modulo PI.

    This is the final identification: the attained value is a quarter turn, and its residue
    modulo PI is the quarter-turn residue.  Exact field arithmetic.
    """
    A, k, PI = unknown("A"), unknown("k"), unknown("PI")
    with given(PI > 0, PI / 2 + k * PI == A):
        return show(k * PI == A - PI / 2) and show(k == (A - PI / 2) / PI)
