"""Leaf r2-g5-p2-no-open-certificate-for-equality: exact toy checks behind the claim that no open
(robust) certificate proves Delta = 0.

Joins by reading (no program checks them):
  1. The real statement is topological (the .md file, section 2). The toy graph below, v* = 1 + d^2
     on d in [-1, 1], only illustrates it. It is NOT the three-body v*. The facts used about the
     real v* (continuous, 1/sqrt(S) <= v* < 3/sqrt(S)) are H16 (d), (e) of
     p2-equality-is-stable-manifold.md, hand proof, needs review.
  2. That a validated finite-time flow enclosure with strict inequalities is a robust predicate is
     continuous dependence of the flow plus openness of strict inequalities. Textbook, not read
     in repo form, named sorry below.
  3. The sign facts (Delta < 0 returns, Delta > 0 escapes with R' bounded below) are Theorem A of
     p2-equality-is-stable-manifold.md, conditional on H16.
No outside source was read. Nothing here is a float run: all numbers are Fractions.
"""

from fractions import Fraction as Q

from chemlean import *

# Toy section: (d, v) with d in [-1, 1], v in [0, 4]. Toy graph v*(d) = 1 + d^2 (continuous,
# values in [1, 2], strictly inside the v range, as H16 (d) and vmax = 3/sqrt(S) give for the real one).


def vstar(d):
    return 1 + d * d


def delta(d, v):
    return v - vstar(d)


@theorem
def a_box_around_a_graph_point_holds_both_signs_of_delta():
    """For every graph point (d0, v*(d0)) and every half-width w in a list down to 1/10^6, the box
    |d - d0| < w, |v - v0| < w contains the points (d0, v0 - w/2) with Delta < 0 and
    (d0, v0 + w/2) with Delta > 0, and both lie in the section."""
    ok = True
    for d0 in [Q(-1), Q(-1, 3), Q(0), Q(2, 7), Q(1)]:
        v0 = vstar(d0)
        for k in range(0, 7):
            w = Q(1, 10**k)
            lo, hi = v0 - w / 2, v0 + w / 2
            ok &= delta(d0, lo) < 0 < delta(d0, hi)
            ok &= 0 <= lo < hi <= 4
            ok &= abs(lo - v0) < w and abs(hi - v0) < w
    return ok


@theorem
def a_bracket_that_straddles_the_graph_never_proves_equality():
    """A bracket certificate on speeds [a, b] at fixed data d (Delta(a) < 0 < Delta(b)) is true
    for every width b - a > 0, and every rational sub-point of it other than v*(d) has Delta != 0.
    So 'the bracket is narrow' proves no equality: checked for widths 2^-k up to 2^-40 with
    exact rationals at d = 1/3, using the rational point v* = 10/9 of the toy graph."""
    d = Q(1, 3)
    v0 = vstar(d)
    ok = v0 == Q(10, 9)
    for k in range(1, 41):
        w = Q(1, 2**k)
        a, b = v0 - w, v0 + w
        ok &= delta(d, a) < 0 < delta(d, b)
        # the midpoint of the left half and of the right half are not on the graph
        ok &= delta(d, (a + v0) / 2) != 0 and delta(d, (v0 + b) / 2) != 0
    return ok


@theorem
def an_open_condition_met_at_a_graph_point_is_met_off_the_graph():
    """Toy robust certificate C(d, v): |v - 1 - d^2| < eps for a fixed eps = 1/1000. It holds at
    (d0, v*(d0)). It also holds at (d0, v*(d0) + eps/2), which is not on the graph. So C does not
    imply membership in the graph."""
    eps = Q(1, 1000)
    ok = True
    for d0 in [Q(-1), Q(0), Q(1, 2), Q(1)]:
        v0 = vstar(d0)
        ok &= abs(delta(d0, v0)) < eps
        v1 = v0 + eps / 2
        ok &= abs(delta(d0, v1)) < eps and delta(d0, v1) != 0
    return ok


@theorem
def a_closed_condition_can_hold_only_on_the_graph():
    """The contrast: the exact condition v = v*(d) (a closed condition, an algebraic identity in
    the toy) is true on the graph and false at every point of the offset list. So a valid
    certificate for equality has to be of this closed kind. In the toy this is trivially true
    because v* is known in closed form; for the real v* no closed form is known."""
    ok = True
    for d0 in [Q(-1), Q(0), Q(1, 2), Q(1)]:
        ok &= delta(d0, vstar(d0)) == 0
        for s in [Q(1, 10**k) for k in range(1, 8)]:
            ok &= delta(d0, vstar(d0) + s) != 0 and delta(d0, vstar(d0) - s) != 0
    return ok


# --- Hand parts, as named sorries ---


@theorem
def finite_time_flow_certificates_with_strict_inequalities_are_open():
    """For the real flow: if g_i(Phi_T(x0)) > 0 for finitely many continuous g_i, then the same holds
    on a neighbourhood of x0 in the section."""
    return sorry(
        "continuous dependence of the finite-time flow on the start (textbook ODE theorem, "
        "on the open set where the flow exists up to T, no collision), then preimage of an open "
        "set under a continuous map is open. Not read in repo form, not shown by program"
    )


@theorem
def the_real_graph_has_empty_interior_in_the_section():
    """Sigma = {v = v*(d)} with v* continuous and 1/sqrt(S) <= v* < 3/sqrt(S) has empty interior."""
    return sorry(
        "rests on H16 (d), (e): hand proof of note 16, needs review. The step from them to "
        "empty interior is shown by hand in section 2 of the .md file, not by program"
    )


@theorem
def the_sign_dichotomy_for_the_real_flow():
    """Delta < 0 returns, Delta > 0 escapes with R' bounded below, Delta = 0 is W^s_loc."""
    return sorry(
        "Theorem A of p2-equality-is-stable-manifold.md, conditional on H16 and J1. Not rerun here"
    )
