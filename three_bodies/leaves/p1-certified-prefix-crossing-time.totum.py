"""Lemma p1-certified-prefix, step 3: interval Newton isolates the crossing time.

The theorem `interval_newton_isolates_the_crossing_time` was a named `sorry` of
`p1-certified-prefix.totum.py` until 2026-12-17. It is here because it calls section 3 of
`b4-f-foundations-validated-tracking`, and that program uses `p1-certified-prefix` (for the KS
identities), so `p1-certified-prefix` cannot use it: two programs cannot use each other. The hand
proof is in `p1-certified-prefix.md` (section 3, step 3, and section 4.2).

The claim. On a step [t_n, t_n+1] of the certified prefix, let g = R^2 - S0^2 have
g(t_n) < 0 < g(t_n+1) by enclosure, and let the interval enclosure G' of g' on the step be at least
lo > 0. Then g has one root t* on the step, and the interval Newton boxes, J and then
N(J) cap J with N(J) = c - g(c) / G'(J) and c the midpoint of J, all contain t* and shrink to it.

How it is shown. Every step is a call:
- a root is on the step: the intermediate value theorem (J5 of validated-tracking, a named sorry);
- it is the only one: `transversal_crossing_is_unique_when_the_derivative_is_positive` of
  p1-certified-prefix (checked), with g(t2) - g(t1) >= lo (t2 - t1) from the mean value theorem
  (J4) and the interval inclusion (J2);
- N(J) contains t*: g(c) = s (c - t*) with s = g'(xi) for some xi in J (J4), and s lies in
  G'(J) = [lo, hi] (J2), so the containment algebra of validated-tracking applies (checked, for
  c - t* > 0 and for c - t* < 0);
- N(J) cap J lies in one half of J, so the width halves at each step and tends to 0 (checked
  there, by `repeats` and `for_each_n`).

Joined by reading (no program checks these):
- that the g, g', lo, hi, c and t* of this claim are the letters of the called theorems (s, d =
  c - t*, the half-width w), and that J is symmetric about its midpoint c (validated-tracking H3);
- at c = t* the box N(J) is the one point t*, which contains it;
- the readings of validated-tracking for J2, J4, J5 (textbook, quoted, not read; named sorries).
Sources: Moore, interval analysis; textbook, NOT read. Nothing rests on it beyond J2, J4, J5.
"""

from totum import *

_vt = use("b4-f-foundations-validated-tracking")
_prefix = use("p1-certified-prefix")


@theorem
def interval_newton_isolates_the_crossing_time():
    """Transversal crossing, f' enclosure positive: interval Newton gives one root in a shrinking
    box. The root exists (J5), it is the only one (the checked uniqueness, with J4 and J2), every
    Newton box contains it (J4, J2 and the checked containment), and the boxes shrink to it (the
    checked halving). What is read is listed at the top of this file."""
    return (
        _vt.intermediate_value_theorem_for_a_continuous_crossing()
        and _vt.mean_value_theorem_for_a_C1_crossing()
        and _vt.the_interval_value_contains_the_range()
        and _prefix.transversal_crossing_is_unique_when_the_derivative_is_positive()
        and _vt.the_interval_newton_operator_contains_the_root_right()
        and _vt.the_interval_newton_operator_contains_the_root_left()
        and _vt.the_interval_newton_intersection_lies_in_one_half()
        and _vt.the_interval_newton_width_halves_at_every_step()
        and _vt.the_interval_newton_width_tends_to_zero()
    )
