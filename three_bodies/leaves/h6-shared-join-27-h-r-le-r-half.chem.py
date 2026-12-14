"""Exact scalar checks for the shared join h6-shared-join-27-h-r-le-r-half (see the .md beside it).

The consumer h4-k4-cnew-mean-tide-bound takes ``r <= R/2`` as a hypothesis of G-geom, in
``tide_high``, ``tide_low``, ``body_high``, ``body_low`` and
``the_multipole_ratio_is_at_most_a_half``.  On the safe prefix note 185 section 2 gives uniformly

    r <= r_+,        R >= c p^{-2},        r_+, c free of the band width d.

This program proves the missing regime implication: with those two bounds, ``r <= R/2`` holds for
every ``0 < p`` with ``p^2 <= c/(2 r_+)``.  The threshold is free of ``d`` because ``r_+`` and ``c``
are.  Checked here, exactly and for every case:

  * the threshold ``2 r_+ p^2 <= c`` and the outer lower bound ``R p^2 >= c`` give ``R >= 2 r_+``;
  * ``r <= r_+`` then gives ``r <= R/2``;
  * the threshold condition is exactly ``p^2 <= c/(2 r_+)``;
  * the chart ``xi = 1/(p^2 R)`` with ``0 < xi <= X`` supplies ``R p^2 = 1/xi >= 1/X``, so the
    task's ``c = const`` is the consumer's own chart bound ``c = 1/X``;
  * the chart form of the threshold ``2 r_+ p^2 <= 1/X`` gives ``r <= R/2`` too.

No analysis is used: this is ordered-field arithmetic.  There is no sorry and no float.  The only
inputs are the ``with given`` hypotheses ``r <= r_+`` and ``R p^2 >= c``; those are the consumer's
existing read ``r-plus`` of note 185 section 2.  This program does not re-derive them and introduces
no new read join.
"""

from chemlean import *


@theorem
def the_threshold_makes_R_at_least_twice_r_plus():
    """With 0 < p, r_+ > 0, c > 0: the small-p threshold 2 r_+ p^2 <= c and the outer lower
    bound R p^2 >= c give R >= 2 r_+.

    Since 2 r_+ p^2 <= c <= R p^2, the difference (R - 2 r_+) p^2 is nonnegative; p^2 > 0
    divides it away."""
    p, R, rp, c = (unknown(v) for v in ("p", "R", "rp", "c"))
    with given(
        p > 0,
        rp > 0,
        c > 0,
        R > 0,
        R * p**2 >= c,
        2 * rp * p**2 <= c,
        example=[p == exact("1/2"), R == 4, rp == 1, c == 1],
    ):
        return show(2 * rp <= R)


@theorem
def the_safe_prefix_has_r_at_most_half_the_outer_distance():
    """With r <= r_+ and the threshold, the safe prefix obeys r <= R/2: by the previous theorem
    R >= 2 r_+, and r <= r_+ gives 2 r <= 2 r_+ <= R."""
    rr, R, rp, p, c = (unknown(v) for v in ("rr", "R", "rp", "p", "c"))
    with given(
        p > 0,
        rp > 0,
        c > 0,
        R > 0,
        rr >= 0,
        rr <= rp,
        R * p**2 >= c,
        2 * rp * p**2 <= c,
        example=[p == exact("1/2"), R == 4, rp == 1, c == 1, rr == exact("1/2")],
    ):
        return show(rr <= R / 2)


@theorem
def the_threshold_condition_is_p_squared_at_most_c_over_twice_r_plus():
    """For r_+ > 0, 2 r_+ p^2 <= c is equivalent to p^2 <= c/(2 r_+).  This is the threshold
    p <= p_0 = sqrt(c/(2 r_+)); p_0 depends on r_+ and c only, hence is free of d."""
    p, rp, c = unknown("p"), unknown("rp", above=0), unknown("c")
    with given(
        p > 0,
        rp > 0,
        c > 0,
        p**2 <= c / (2 * rp),
        example=[p == exact("1/2"), rp == 1, c == exact("1/2")],
    ):
        return show(2 * rp * p**2 <= c)


@theorem
def the_p_squared_form_returns_the_threshold_condition():
    """The converse: 2 r_+ p^2 <= c gives p^2 <= c/(2 r_+) for r_+ > 0."""
    p, rp, c = unknown("p"), unknown("rp", above=0), unknown("c")
    with given(
        p > 0,
        rp > 0,
        c > 0,
        2 * rp * p**2 <= c,
        example=[p == exact("1/2"), rp == 1, c == exact("1/2")],
    ):
        return show(p**2 <= c / (2 * rp))


@theorem
def the_chart_bound_supplies_the_outer_distance_lower_bound():
    """In the consumer's exterior chart xi = 1/(p^2 R), the fixed chart bound 0 < xi <= X gives
    R p^2 = 1/xi >= 1/X.  So the task's constant c can be taken as c = 1/X, with X free of d."""
    p, xi, X, R = unknown("p", above=0), unknown("xi", above=0), unknown("X", above=0), unknown("R")
    with given(
        p > 0,
        xi > 0,
        X > 0,
        xi <= X,
        R > 0,
        1 / (p**2 * xi) == R,
        example=[p == exact("1/2"), xi == exact("1/2"), X == 1, R == 8],
    ):
        return show(R * p**2 >= 1 / X)


@theorem
def the_chart_threshold_gives_r_at_most_half_the_outer_distance():
    """The chart form of the small-p threshold 2 r_+ p^2 <= 1/X (i.e. p^2 <= 1/(2 X r_+)),
    together with r <= r_+ and the chart bound xi <= X, gives r <= R/2.  This is the consumer's
    instance with every constant free of the band width d."""
    rr, R, rp, p, xi, X = (
        unknown("rr"),
        unknown("R"),
        unknown("rp", above=0),
        unknown("p", above=0),
        unknown("xi", above=0),
        unknown("X", above=0),
    )
    with given(
        p > 0,
        rp > 0,
        X > 0,
        xi > 0,
        xi <= X,
        R > 0,
        1 / (p**2 * xi) == R,
        rr >= 0,
        rr <= rp,
        2 * rp * p**2 <= 1 / X,
        example=[p == exact("1/2"), xi == exact("1/2"), X == 1, R == 8, rp == 1, rr == 0],
    ):
        return show(rr <= R / 2)
