"""Leaf m2-g1585: the uniform excess bound (ledger row R-E07).

Micro-obligation **g1585**, serving consumer **R-E07** under child **R**
("Exclude a last outward leg with no return"), child of parent **B** ("Safe and
bounded").  The row is R-E07 of `m1-extract-r.md`.

Exact hypotheses:

    u >= u* > 0,   R - r <= B_k / u,   B_k <= B_max.

Exact conclusion:

    R - r <= B_max / u*.

Single step: `B_k/u <= B_max/u*` because `B_k <= B_max` and `u >= u* > 0`;
then transitivity with `R - r <= B_k/u`.

The two halves of that step, both exact:

* `B_k/u <= B_k/u*` : divide `B_k >= 0` by `u >= u* > 0`;
* `B_k/u* <= B_max/u*` : divide `B_k <= B_max` by `u* > 0`.

Joins made by reading (no program checks them): none.  Every step is exact
order/quotient algebra over the reals.  No source is used, no float is used,
there is no definite integral (A06), no trigonometry (A15), and no
wave-integral composition.  No `sorry`.

One reading is load-bearing, and it is named here rather than hidden.  `B_k` is
the standing quantity of the R setting, `B_k = m_k (m_i + m_j)` with positive
masses (section 0 of `m1-extract-r.md`), so `B_k > 0`; `B_max` is the maximum of
the three such `B_k`, so it too is positive.  The program carries `B_k > 0` (and
`u > 0`, `u* > 0`) as an `above=0` domain, which is the meaning of those
quantities in the setting, not a further hypothesis of the implication.

Read over *arbitrary* reals instead, the three-line implication is false: with
`B_k = -2`, `B_max = -1`, `u = 10`, `u* = 1`, `R - r = -0.2`, the hypotheses
`u >= u* > 0`, `R - r <= B_k/u = -0.2` and `B_k <= B_max` all hold, while the
conclusion `R - r <= B_max/u* = -1` fails.  The false case needs `B_k < 0`,
which the standing definition `B_k = m_k (m_i + m_j) > 0` excludes.  Nothing
else is assumed.
"""

from chemlean import *

# Domains carry the quantities whose signs the setting fixes.  `B_k` is
# `m_k (m_i + m_j)` with positive masses, so it is above 0.  The hypothesis
# `u >= u* > 0` is the pair `u >= u*` (below) together with `u, u* > 0` (here).
B_k = unknown("B_k", above=0)
B_max = unknown("B_max")
u = unknown("u", above=0)
u_star = unknown("u_star", above=0)
R_minus_r = unknown("R_minus_r")


@theorem
def a_model_meets_the_hypotheses():
    """Non-vacuity: u=2, u*=1, B_k=3, B_max=4, R-r=1 meets every hypothesis.

    The conclusion also holds for this model, `1 <= 4/1`.  This shows the
    hypotheses are consistent; it is not a case of the proof.
    """
    with given(B_k == 3, B_max == 4, u == 2, u_star == 1, R_minus_r == 1):
        return (
            show(u >= u_star)
            and show(u_star > 0)
            and show(R_minus_r <= B_k / u)
            and show(B_k <= B_max)
            and show(R_minus_r <= B_max / u_star)
        )


@theorem
def the_excess_over_the_larger_speed_is_below_the_excess_over_the_threshold():
    """`B_k/u <= B_k/u*` from `B_k >= 0` and `u >= u* > 0`.

    Division by the larger positive number `u` makes a nonnegative numerator
    no larger: `B_k/u <= B_k/u*`.
    """
    with given(u >= u_star):
        return show(B_k / u <= B_k / u_star)


@theorem
def the_threshold_excess_is_below_the_max_excess():
    """`B_k/u* <= B_max/u*` from `B_k <= B_max` and `u* > 0`.

    Division by the fixed positive `u*` preserves the order.
    """
    with given(B_k <= B_max):
        return show(B_k / u_star <= B_max / u_star)


@theorem
def the_uniform_excess_bound():
    """`B_k/u <= B_max/u*` from `B_k <= B_max` and `u >= u* > 0`.

    The two halves above, in one statement: the intermediate quantity `B_k/u*`
    lies between them.
    """
    with given(u >= u_star, B_k <= B_max):
        return show(B_k / u <= B_max / u_star)


@theorem
def g1585():
    """The exact micro-implication: `R-r <= B_k/u`, `B_k <= B_max`,
    `u >= u* > 0` give `R-r <= B_max/u*`.

    Transitivity: `R-r <= B_k/u <= B_max/u*`.  The second inequality is the
    single step, supplied by `the_uniform_excess_bound`.
    """
    with given(u >= u_star, R_minus_r <= B_k / u, B_k <= B_max):
        return show(
            R_minus_r <= B_max / u_star,
            using=[B_k / u <= B_max / u_star],
        )
