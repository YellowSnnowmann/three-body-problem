"""Finite checks for the shared join h6-shared-join-18-h-traverse-claim-t.

See the .md beside this file. Claim T is the intermediate-value theorem applied to a continuous
t along the image orbit:
t(s_0) >= 5 d at one time and t(s_1) <= 2 d at another force a traverse with t = 5 d at one
end, t = 2 d at the other, and 2 d <= t <= 5 d between.  The hand proof (the .md) is the
min/max-of-a-closed-set argument.  Chemlean cannot check the existence of a minimum of a closed
set, nor the intermediate value theorem; this program checks only the exact scalar arithmetic
of the band and its two ends:

  * d > 0 makes the band nonempty and strictly straddled: 2 d <= 5 d and 2 d < 5 d, the
    straddle the consumer checks in the_two_end_tests_straddle_the_band;
  * d > 0 is necessary, not decoration: d < 0 reverses the band and d = 0 collapses it;
  * a value at or above 5 d is at or above the low end, a value at or below 2 d is at or below
    the high end, and a strict band value lies in the closed band;
  * the two hypotheses put the 5 d end strictly above the 2 d end, so the traverse has
    positive length (s' < s* in the .md).

It proves no continuity, no supremum and no intermediate value: those are the hand proof's
standard base (section A of the .md).  No float is used, and there is no sorry.
"""

from chemlean import *


@theorem
def a_positive_width_makes_the_band_nonempty_and_strict():
    """For d > 0 the band [2 d, 5 d] is nonempty and its ends are distinct: 2 d <= 5 d and
    2 d < 5 d.  This is exactly the straddle the consumer uses in
    the_two_end_tests_straddle_the_band, restated for the shared statement."""
    d = unknown("d")
    with given(d > 0, example=[d == 1]):
        return show(2 * d <= 5 * d) and show(2 * d < 5 * d)


@theorem
def a_negative_width_reverses_the_band():
    """The hypothesis d > 0 is necessary: for d < 0 the order of the two ends reverses,
    5 d < 2 d, so the statement '2 d < 5 d' is false and the traverse conclusion would have
    the high end below the low end."""
    d = unknown("d")
    with given(d < 0, example=[d == -1]):
        return show(5 * d < 2 * d)


@theorem
def a_zero_width_collapses_the_band():
    """For d = 0 the two ends coincide, 2 d = 5 d = 0, so the band is a single value and a
    traverse from 5 d to 2 d is degenerate.  Together with the previous theorem this shows the
    statement is asked only for d > 0."""
    d = unknown("d")
    with given(d == 0, example=[d == 0]):
        return show(2 * d == 5 * d) and show(5 * d == 2 * d)


@theorem
def a_value_at_or_above_five_d_is_above_the_low_end():
    """If t >= 5 d and d > 0 then t >= 2 d.  So the t = 5 d end of the traverse is on or above
    the low end of the band."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, t >= 5 * d, example=[d == 1, t == 6]):
        return show(t >= 2 * d)


@theorem
def a_value_at_or_below_two_d_is_below_the_high_end():
    """If t <= 2 d and d > 0 then t <= 5 d.  So the t = 2 d end of the traverse is on or below
    the high end of the band."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, t <= 2 * d, example=[d == 1, t == 1]):
        return show(t <= 5 * d)


@theorem
def a_strict_band_value_lies_in_the_closed_band():
    """The proof shows 2 d < t < 5 d on the open segment and 2 d <= t <= 5 d at the closed ends.
    Hence every value on the traverse lies in the closed band: 2 d < t and t < 5 d give
    2 d <= t and t <= 5 d."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, 2 * d < t, t < 5 * d, example=[d == 1, t == 3]):
        return show(2 * d <= t) and show(t <= 5 * d)


@theorem
def the_two_ends_are_strictly_separated():
    """t(s_0) >= 5 d and t(s_1) <= 2 d with d > 0 force t(s_1) < t(s_0).  In the .md this is
    what makes the traverse nondegenerate (s' < s*), since the two ends carry different values.
    The arithmetic is t(s_0) - t(s_1) = (t(s_0) - 5 d) + 3 d + (2 d - t(s_1)) >= 3 d > 0."""
    d = unknown("d")
    t0 = unknown("t0")
    t1 = unknown("t1")
    with given(d > 0, t0 >= 5 * d, t1 <= 2 * d, example=[d == 1, t0 == 5, t1 == 2]):
        return show(t1 < t0)


@theorem
def a_strictly_ordered_pair_is_a_nonempty_segment():
    """The traverse's two times satisfy s' < s*, so the segment [s', s*] is nonempty and its
    ends are distinct: s' <= s* and s' != s*."""
    a, b = unknown("a"), unknown("b")
    with given(a < b, example=[a == 0, b == 1]):
        return show(a <= b) and show(a != b)
