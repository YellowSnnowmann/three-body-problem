"""Scalar checks for h4-k8-topology-shadow-impossible.

The topology -- that a connected image in a disjoint union of two open sets
lies in one of them, that the image of a side misses the circle, the collar
factorisation that makes the barrier equivalent to end preservation, and the
induction along an orbit -- cannot be stated in chemlean. The proof of record
for it is the words in the .md file. What is checked here is every scalar and
order step the proof uses:

- the two *threshold* test-point inequalities, which place a full ray of a
  side onto that side and use bounded T-displacement; they do not mention c;
- the one-threshold inequality: a single J'' can serve both the end data
  (J'' >= J') and the graph data (J'' >= M);
- the graph case: a level above the maximum of c misses the graph;
- the shear and the three side identities of the graph case;
- the symmetry of the displacement bound;
- the sharpness counterexamples, one scalar witness each:
  - the side swap (lambda,T) -> (lambda,-T) needs unbounded T-displacement;
  - the translation (lambda,T) -> (lambda,T+eps) has bounded displacement
    but does not fix the circle;
  - the half-turn on the two-seam circle swaps the two sides with zero
    T-displacement, so (F),(C),(SEP),(DISP) do not force f(U+) = U+;
  - the **orientation preserving, area preserving** reflection of both
    coordinates (lambda,T) -> (-lambda,-T) still swaps the sides of a graph
    with unbounded displacement: no symmetry hypothesis replaces the ends
    condition, the obstruction is exactly the swap itself;
- the three chart d-exponents behind the analytic obstruction.

There is no `sorry` in this program; no step is delegated.
"""

from chemlean import *

# --- the barrier: two threshold test points, no graph required -------------


@theorem
def a_high_point_beyond_the_upper_threshold_is_carried_above_it():
    """B >= 0, J + B < T, Tf >= T - B give Tf > J.

    The upper test point. A point above the level J + B is carried above the
    level J by any map that moves T by at most B. No circle and no graph
    enters; J is the threshold of the upper side.
    """
    J, B, T, Tf = (unknown(n) for n in ("J", "B", "T", "Tf"))
    with given(B >= 0, J + B < T, Tf >= T - B):
        return show(Tf > J)


@theorem
def a_low_point_below_the_lower_threshold_is_carried_below_it():
    """B >= 0, T + B < K, Tf <= T + B give Tf < K.

    The lower test point: a point below the level K - B is carried below the
    level K.
    """
    K, B, T, Tf = (unknown(n) for n in ("K", "B", "T", "Tf"))
    with given(B >= 0, T + B < K, Tf <= T + B):
        return show(Tf < K)


@theorem
def one_threshold_serves_the_end_and_the_graph():
    """J' <= J'' and M <= J'' and J'' < T give J' < T and M < T.

    With J'' = max(J', M) a single level {T > J''} lies both in the end ray
    {T > J'} and in the side {T > M} of the graph: this is how the test point
    is placed at once on the end and in U+.
    """
    Jp, Jpp, M, T = (unknown(n) for n in ("Jp", "Jpp", "M", "T"))
    with given(Jp <= Jpp, Jpp >= M, Jpp < T):
        return show(Jp < T) and show(M < T)


@theorem
def a_level_above_the_maximum_of_c_misses_the_graph():
    """c <= cmax and cmax < T give c < T: the level {T > cmax} misses the graph.

    This is how a graph supplies the ends condition: with J = cmax the whole
    level {T > cmax} lies above the circle. The extrema exist because c is
    continuous on the compact circle; the scalar comparison is what places them.
    """
    c, cmax, T = unknown("c"), unknown("cmax"), unknown("T")
    with given(c <= cmax, cmax < T):
        return show(c < T)


# --- the graph case of the shear, kept for the reduction -------------------


@theorem
def the_shift_by_c_is_inverted_by_the_shift_back():
    """Psi(T) = T - c and T' + c compose to the identity, both ways."""
    T, c = unknown("T"), unknown("c")
    return show((T - c) + c == T) and show((T + c) - c == T)


@theorem
def psi_sends_the_sides_to_the_half_lines():
    """T > c iff T - c > 0, T < c iff T - c < 0, T = c iff T - c = 0."""
    T, c = unknown("T"), unknown("c")
    with given(c < T):
        up = show(T - c > 0)
    with given(c > T):
        down = show(T - c < 0)
    with given(c == T):
        zero = show(T - c == 0)
    return up and down and zero


@theorem
def the_displacement_bound_is_symmetric():
    """|T(f x) - T(x)| <= B, read with y = f x, is |T(f^-1 y) - T(y)| <= B."""
    tx, ty, B = unknown("Tx"), unknown("Ty"), unknown("B")
    with given(ty - tx >= -B, ty - tx <= B):
        return show(tx - ty <= B) and show(tx - ty >= -B)


# --- sharpness: one counterexample for each hypothesis --------------------


@theorem
def an_unbounded_T_displacement_is_needed_for_a_side_swap():
    """T > B/2 and B > 0 give T - (-T) > B.

    The map (lambda, T) -> (lambda, -T) fixes the circle {T = 0} and swaps the
    two sides, but its T-displacement 2|T| is not bounded by B at the point T.
    So bounded displacement (DISP) is worth something.
    """
    T, B = unknown("T"), unknown("B")
    with given(B > 0, T > B / 2):
        return show(T - (-T) > B)


@theorem
def forgetting_c_at_one_node_moves_a_point_off_the_circle():
    """c == T and eps > 0 give T + eps != c.

    The map (lambda, T) -> (lambda, T + eps) has bounded T-displacement eps, but
    f(C) != C; a point on the circle jumps off it.
    """
    T, c, eps = unknown("T"), unknown("c"), unknown("eps")
    with given(c == T, eps > 0):
        return show(T + eps != c)


@theorem
def the_half_turn_swaps_the_two_arcs():
    """0 < a and a < 1/2 give 1/2 < a + 1/2 < 1.

    The counterexample that decides the ends condition (ENDS) is needed and not
    just unimplied by (SEP). Take Z = S^1 x R with the two vertical seams
    C = ({lambda = 0} u {lambda = 1/2}) x R, and f the half-turn in lambda,
    f(lambda, T) = (lambda + 1/2, T). Then C is closed, f(C) = C, f is a
    homeomorphism with T-displacement 0, and Z \\ C is the two open connected
    nonempty sides (0, 1/2) x R and (1/2, 1) x R. But f carries the first arc
    onto the second, so f swaps the two sides. Hence (F), (C), (SEP) and
    (DISP) all hold and f(U+) = U+ is false; the graph/ends condition fails
    here. This is the scalar step: the half-turn maps (0, 1/2) into (1/2, 1).
    """
    a = unknown("a")
    with given(a > 0, a < 1 / 2):
        return show(a + 1 / 2 > 1 / 2) and show(a + 1 / 2 < 1)


@theorem
def a_reflection_of_both_coordinates_swaps_the_sides():
    """T > 0 gives -T < 0.

    The new counterexample. f(lambda, T) = (-lambda, -T) fixes the graph
    C = {T = 0}, and a point of U+ = {T > 0} is carried into U- = {T < 0}:
    f swaps the two sides. Unlike the reflection (lambda,T) -> (lambda,-T),
    this f is orientation preserving (next theorem) and area preserving, and
    its T-displacement 2|T| is still unbounded. So no symmetry of f replaces
    the ends condition; the obstruction is exactly the swap.
    """
    T = unknown("T")
    with given(T > 0):
        return show(-T < 0)


@theorem
def the_reflection_of_both_coordinates_is_orientation_preserving():
    """a == -1, b == 0, c == 0, d == -1 give a d - b c > 0.

    The Jacobian of (lambda, T) -> (-lambda, -T) on the (lambda, T) chart. Its
    determinant is (+1): the swap is through an orientation preserving
    (hence area preserving) map, so orientation alone does not forbid it.
    """
    a, b, c, d = (unknown(n) for n in ("a", "b", "c", "d"))
    with given(a == -1, b == 0, c == 0, d == -1):
        return show(a * d - b * c > 0)


# --- the analytic obstruction: the three chart d-exponents ----------------


@theorem
def the_naive_chart_d_exponent_is_negative():
    """k >= 1 gives -(3/2 + k) < 0.

    In the chart T = t/p^12 the twist derivative of order k has d-exponent
    -(3/2 + k), negative for every k >= 1: it grows like a power of 1/d and so
    is not O(p^9) with a d-free constant. This is why the p^12 chart fails as a
    d-uniform bound.
    """
    k = unknown("k")
    with given(k >= 1):
        return show(-(3 / 2 + k) < 0)


@theorem
def the_centred_chart_d_exponent_is_nonnegative():
    """k >= 1 gives 3 (k - 1) / 2 >= 0.

    In the centred chart T = t/(c p^12 d^(5/2)) the twist derivative of order k
    has d-exponent 3(k-1)/2, nonnegative for every k >= 1 and zero at k = 1:
    the centred chart is the minimal one that is d-free.
    """
    k = unknown("k")
    with given(k >= 1):
        return show(3 * (k - 1) / 2 >= 0)


@theorem
def the_note185_chart_d_exponent_is_positive():
    """k >= 1 gives 12 k - 3/2 > 0.

    Note 185's chart T' = j eps^-12 has d-exponent 12k - 3/2 > 0 for every
    k >= 1: it is d-free too, but over-rescaled.
    """
    k = unknown("k")
    with given(k >= 1):
        return show(12 * k - 3 / 2 > 0)


# Prints:
#
#     barrier: threshold test points; the barrier is exactly "no end swap"
#     sharpness: a side swap needs an end swap, not a symmetry or a bound alone
#     obstruction: the p^12 chart loses a power of d, the centred chart does not
#
@main
def summary():
    print('barrier: threshold test points; the barrier is exactly "no end swap"')
    print("sharpness: a side swap needs an end swap, not a symmetry or a bound alone")
    print("obstruction: the p^12 chart loses a power of d, the centred chart does not")
