"""Finite cover by (box, S) pairs (r2-g3-s2-finite-cover-good-S.md).

Checked here: two small algebra facts (the window-end counterexample, and
the sign bookkeeping for a persisting simple crossing). The analysis is in
the markdown file.

JOINS BY READING (no program here checks them):
  J1. The flow of the three-body problem is real analytic on its open
      domain, so f(t, y) = I(Phi(t, y)) is analytic. Textbook, not read.
  J2. Isolated zeros of a non-zero analytic function of one variable on a
      compact interval are finitely many. Textbook, not read.
  J3. Implicit function theorem, intermediate value theorem, compactness
      (finite subcover). Textbook, not read.
  J4. The section function I is read as a real analytic function of the
      state. The leaf r2-g3-s2-inertia-section is in the tree (I is the
      polar moment of inertia, a polynomial); only its part (a) was read.
Sources: s2-transversal-exit-section.md D1, D2 (read). Nothing rests on a
paper.
"""

from chemlean import *


@theorem
def a_crossing_at_the_window_end_leaves_the_window_when_pushed():
    """Model g(t,y) = t + y - T, crossing at t = T for y = 0, slope 1 (transversal).
    For y < 0 and t <= T, g < 0: no crossing is left in the window [0,T]."""
    t, y, T = (unknown(name) for name in ("t", "y", "T"))
    with given(y < 0, t <= T):
        return show(t + y - T < 0)


@theorem
def a_simple_crossing_keeps_a_negative_left_end():
    """If g(a) <= -2 eta, eta > 0 and |g(a,y)-g(a,y0)| <= eta, then g(a,y) < 0."""
    ga, ha, eta = (unknown(name) for name in ("ga", "ha", "eta"))
    with given(eta > 0, ga <= -2 * eta, ha - ga <= eta):
        return show(ha < 0)


@theorem
def a_simple_crossing_keeps_a_positive_right_end():
    """If g(b) >= 2 eta, eta > 0 and |g(b,y)-g(b,y0)| <= eta, then g(b,y) > 0."""
    gb, hb, eta = (unknown(name) for name in ("gb", "hb", "eta"))
    with given(eta > 0, gb >= 2 * eta, gb - hb <= eta):
        return show(hb > 0)


@theorem
def analytic_flow_and_finiteness_of_zeros():
    """J1 and J2: analytic dependence on initial data; finite zero sets on a compact interval."""
    return sorry(
        "analytic_flow_and_isolated_zeros: textbook, J1 and J2 in the md; not read"
    )


@theorem
def implicit_function_and_compactness_for_the_cover():
    """J3: analytic implicit function theorem, IVT, and finite subcover of a compact K."""
    return sorry(
        "ift_ivt_compactness: textbook, J3 in the md; not read"
    )
