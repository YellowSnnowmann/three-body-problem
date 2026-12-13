"""Leaf h4-k8-topology-global-barrier-endpoint: scalar and bookkeeping steps.

Joins by reading, not checked here (listed at the top of the .md file):

- (B) the global map f = id + b is a homeomorphism of the cylinder
  Z = R x S^1 with |b_T| <= B (h41 Lemma B, h43 5(i); Banach existence is a
  sorry there).
- (G) graph separation: C = graph(c) of a continuous c separates Z into the two
  open connected components U+ = {T > c}, U- = {T < c} (T1 to T3, proved by
  hand in r3-k8-topology-graph-separation).
- (R1) f = G on the working band, so the base map of h5, h43 and h44 is this
  same f (r3-k8-topology-audit-global-extension R1).
- (S) the shadow: h5 supplies one orbit of f whose two ends lie on the two
  sides of C (h5 Z1, Z4 and section 3).

Checked here: the two test-point inequalities, the symmetry of the displacement
bound, and the endpoint arithmetic that puts h5's two graph-orbit ends on the
two sides of the circle. The connectedness step (T1 to T3) and the integer
induction are `sorry`, proved in words in the .md file.
"""

from chemlean import *


@theorem
def a_high_point_is_mapped_above_the_circle():
    """c(lambda) <= cmax, T(x) > cmax + B and |T(f x) - T(x)| <= B give T(f x) > c(lambda(f x)): f(U+) meets U+."""
    c, cmax, B, T, T1 = unknown("c"), unknown("cmax"), unknown("B"), unknown("T"), unknown("T1")
    with given(c <= cmax, B >= 0, T > cmax + B, T1 >= T - B):
        return show(T1 > c)


@theorem
def a_low_point_is_mapped_below_the_circle():
    """c(lambda) >= cmin, T(x) < cmin - B and |T(f x) - T(x)| <= B give T(f x) < c(lambda(f x)): f(U-) meets U-."""
    c, cmin, B, T, T1 = unknown("c"), unknown("cmin"), unknown("B"), unknown("T"), unknown("T1")
    with given(c >= cmin, B >= 0, T < cmin - B, T1 <= T + B):
        return show(T1 < c)


@theorem
def the_displacement_bound_is_the_same_for_f_inverse():
    """|T(f x) - T(x)| <= B, read with y = f x, is |T(y) - T(f^-1 y)| <= B: f^-1 has the same bound B."""
    tx, ty, B = unknown("Tx"), unknown("Ty"), unknown("B")
    with given(ty - tx >= -B, ty - tx <= B):
        return show(tx - ty <= B) and show(tx - ty >= -B)


@theorem
def the_shadow_ends_lie_on_the_two_sides_of_the_circle():
    """Base error delta < 1/10, the first graph node at j >= 4 and the last at j <= 3, and the circle inside (33/10, 37/10): 4 - delta > 37/10 and 3 + delta < 33/10."""
    delta = unknown("delta")
    with given(delta >= 0, delta < 1 / 10):
        return show(4 - delta > 37 / 10) and show(3 + delta < 33 / 10)


@theorem
def the_graph_of_a_continuous_function_cuts_the_cylinder_in_two():
    """U+ = {T > c} and U- = {T < c} are open, connected, disjoint, and cover Z minus C: they are the two components."""
    return sorry(
        "r3-k8-topology-graph-separation (a) and (b), proved by hand there from T1 to T3; "
        "reproduced in section 3 of the .md"
    )


@theorem
def an_orbit_stays_on_the_side_of_its_first_point():
    """f(U+) = U+ and f(U-) = U-: the side is constant along every integer orbit."""
    return sorry(
        "f(U+) is connected (T1) and misses C (injectivity and f(C) = C), so it lies in U+ or U- (T3); "
        "it meets U+ at the high test point, so f(U+) is contained in U+. The same for f^-1 gives equality. "
        "Induction on l. Proved in words in sections 4 and 5 of the .md from T1 to T3"
    )


# Prints:
#
#     barrier: two test points + connected image + T1 to T3
#     assembly: h5 shadow ends g_0 in U+, g_n in U- contradict f(U+) = U+
#
@main
def summary():
    print("barrier: two test points + connected image + T1 to T3")
    print("assembly: h5 shadow ends g_0 in U+, g_n in U- contradict f(U+) = U+")
