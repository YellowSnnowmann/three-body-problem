"""Scalar and order checks for leaf h4-k8-topology-winding-from-lifting (K8).

The three winding-number facts of Lemma A are proved in the `.md`: from the
lifting theory of the covering `q : R -> S^1` (path lifting L1, unique lifting
L2), the explicit continuous argument on the circle minus a point (E5, which
also gives the surjectivity of `q` and the local inverses E4), and the
pointwise-ratio homotopy step (L3').

chemlean cannot state continuity, a lift, a branch, a covering map, a degree or
surjectivity, so that topology is words in the `.md` and is **not** a program
claim; there is no program `sorry` for it, exactly as in the sibling leaves
h4-k8-topology-graph-separation-elementary and h4-k8-topology-sphere-jordan-read.

What is checked here is the real-order and integer arithmetic the proof uses:
the shrinking-segment order step of (b), the outer-point order step of (b), the
half-radius step of (a), the additive degree arithmetic of L2c, and the
zero-ratio step of L3'.  No sorries.

Joins made by reading, checked by no program here: none.  The one unproved
input of the `.md` is the foundation P (the real line, the usual complex
exponential, and the standard trigonometry of the circle); it is elementary
analysis, not a paper.
"""

from chemlean import *


@theorem
def the_shrinking_segment_stays_inside_the_outer_disc():
    """Step (b): |gamma| <= R < |w| keeps the straight-line homotopy to 0 off w."""
    s, r, R, W = unknown("s"), unknown("r"), unknown("R"), unknown("W")
    with given(s >= 0, s <= 1, r >= 0, r <= R, R < W):
        return show((1 - s) * r < W)


@theorem
def the_outer_point_is_farther_than_the_curve():
    """Step (b): r <= R < W gives W - r > 0, so gamma_s(t) != w for every s."""
    r, R, W = unknown("r"), unknown("R"), unknown("W")
    with given(r <= R, R < W):
        return show(W - r > 0)


@theorem
def the_reduced_radius_is_positive():
    """Step (a): rho > 0 gives rho - rho/2 = rho/2 > 0, the radius of the ball kept off gamma."""
    rho = unknown("rho")
    with given(rho > 0):
        return show(rho - rho / 2 == rho / 2) and show(rho - rho / 2 > 0)


@theorem
def a_degree_of_a_product_adds():
    """Lemma L2c: the endpoint difference of (alpha~ + eta~) is the sum of the two
    endpoint differences, deg(alpha) + deg(eta)."""
    a0, a1, e0, e1 = unknown("a0"), unknown("a1"), unknown("e0"), unknown("e1")
    return show((a1 + e1) - (a0 + e0) == (a1 - a0) + (e1 - e0))


@theorem
def a_zero_degree_ratio_does_not_change_the_degree():
    """Lemma L3': deg(beta) = deg(alpha) + deg(eta) and deg(eta) = 0 give
    deg(beta) = deg(alpha)."""
    p, q, b = unknown("p"), unknown("q"), unknown("b")
    with given(b == p + q, q == 0):
        return show(b == p)


# Prints:
#
#     winding facts: proved in the .md from the circle argument and lifting
#
@main
def report():
    print("winding facts: proved in the .md from the circle argument and lifting")
