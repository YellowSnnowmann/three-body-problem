"""Leaf h4-k8-topology-displacement-side-preservation: the scalar core of the ray proof.

The lemma (see the .md file) is: if f is a homeomorphism of the cylinder
Z = S^1 x R with f(C) = C for C the graph of a continuous c, and f moves the
real coordinate T by at most B, then f keeps each side U+ = {T > c},
U- = {T < c}. The proof in the .md uses, beyond the hypotheses, only

  (IVT) the intermediate value theorem for a continuous real function on a
        closed interval, and
  (BND) a continuous real function on the circle is bounded above and below,

together with the two scalar order steps checked below. chemlean has no
continuous functions on an interval, no topological spaces, and no sets, so
IVT and the set-theoretic steps are named sorries; the scalar order steps are
checked here exactly. The .md gives a second, independent proof by connectedness
(no IVT); its topological steps are of the same kind and are proved there, not
named here.

Joins by reading, not checked here (each is proved in words in the .md file):

- (A1) sums, differences and composites of continuous maps are continuous
  (Appendix A).
- (BND) a continuous real c on the compact S^1 is bounded above and below
  (Appendix A, from the least-upper-bound property of R).
- (IVT) a continuous real phi on [T1, T2] with phi(T1) < 0 < phi(T2) has a zero
  (Appendix A, from the least-upper-bound property of R).

Checked here: the two far-end order steps of the ray argument (a point far above
the graph has positive height after the map; a point far below has negative
height), and that f^-1 carries the same displacement bound B.
"""

from chemlean import *


@theorem
def a_point_far_above_the_graph_maps_above_it():
    """c <= cmax, B >= 0, T > cmax + B and T1 >= T - B give c < T1.

    This is the far end of the upper ray: the height of the image is positive."""
    c, cmax, B, T, T1 = unknown("c"), unknown("cmax"), unknown("B"), unknown("T"), unknown("T1")
    with given(c <= cmax, B >= 0, cmax + B < T, T1 >= T - B):
        return show(c < T1)


@theorem
def a_point_far_below_the_graph_maps_below_it():
    """c >= cmin, B >= 0, T < cmin - B and T1 <= T + B give c > T1.

    This is the far end of the lower ray: the height of the image is negative."""
    c, cmin, B, T, T1 = unknown("c"), unknown("cmin"), unknown("B"), unknown("T"), unknown("T1")
    with given(c >= cmin, B >= 0, cmin - B > T, T1 <= T + B):
        return show(c > T1)


@theorem
def the_inverse_moves_the_height_by_at_most_B():
    """With y = f(x), |T(f x) - T(x)| <= B reads |T(y) - T(f^-1 y)| <= B.

    So f^-1 has the same displacement bound B; no separate bound is needed."""
    tx, ty, B = unknown("Tx"), unknown("Ty"), unknown("B")
    with given(ty - tx >= -B, ty - tx <= B):
        return show(tx - ty <= B) and show(tx - ty >= -B)


@theorem
def a_continuous_interval_function_that_changes_sign_has_a_zero():
    """IVT: the one external theorem of the proof. Not statable in chemlean."""
    return sorry(
        "the intermediate value theorem: a continuous real phi on a closed interval "
        "[A, B] with phi(A) < 0 < phi(B) has a zero in (A, B). Proved in Appendix A "
        "from the least-upper-bound property of R; chemlean has no continuous functions "
        "on an interval, so it is a named sorry here."
    )


@theorem
def the_image_of_the_upper_side_meets_the_circle_nowhere():
    """f(U+) and f(U-) miss C. From f(C) = C and injectivity of f; pure logic, not statable here."""
    return sorry(
        "if f(x) = z were in C = f(C), then z = f(w) for some w in C, and injectivity "
        "gives x = w in C, contrary to x in U+ (or U-). So no point of a side is carried "
        "onto the circle. Uses only f(C) = C and that f is injective."
    )


@theorem
def every_vertical_ray_is_carried_into_its_own_side():
    """Each ray {lambda} x (c(lambda), inf) maps into U+, the ray below into U-."""
    return sorry(
        "section 3: along a ray the height phi = h o f is continuous (h = T - c, A1); "
        "it is positive far above and negative far below by the checked order steps and "
        "the boundedness of c; it is never zero because a side misses C; IVT then forbids "
        "a sign change, so phi keeps one sign on the whole ray. IVT is the only external "
        "fact; no connectedness of the sides and no graph-separation theorem is used."
    )


@theorem
def both_sides_are_fixed_by_the_homeomorphism():
    """f(U+) = U+, f(U-) = U-, f^-1(U+) = U+, f^-1(U-) = U-."""
    return sorry(
        "sections 3 to 5: U+ is the union of its rays, each of which maps into U+, so "
        "f(U+) subset U+; f^-1 has the same bound and f^-1(C) = C, so the same argument "
        "gives f^-1(U+) subset U+; applying f gives U+ = f(f^-1(U+)) subset f(U+) subset U+, "
        "so equality. The same for U-."
    )


# Prints:
#
#     side preservation: vertical rays + IVT (no graph-separation theorem needed)
#     result: f(U+) = U+, f(U-) = U-, and the same for f^-1
@main
def summary():
    print("side preservation: vertical rays + IVT (no graph-separation theorem needed)")
    print("result: f(U+) = U+, f(U-) = U-, and the same for f^-1")
