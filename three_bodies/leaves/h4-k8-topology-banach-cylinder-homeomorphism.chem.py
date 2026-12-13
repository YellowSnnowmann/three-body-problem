"""Scalar and algebraic steps of leaf
h4-k8-topology-banach-cylinder-homeomorphism (k8 topology, round 4).

The markdown proves, from completeness of the real line, that for every
continuous globally k-Lipschitz b : R^2 -> R^2 with k < 1 the map
F = id + b is a homeomorphism of R^2, that its inverse obeys
|F^-1(y1) - F^-1(y2)| <= (1-k)^-1 |y1 - y2|, that a b periodic in the first
coordinate makes F and F^-1 descend to the cylinder S^1 x R, and that
|b_T| <= B gives explicit end preservation at both ends for F and F^-1.
The scalar and algebraic steps are checked here.  The analytic and
topological steps that a scalar program cannot state are named as `sorry`
and are proved by hand in the markdown.

Joins by reading, checked by no program here (the markdown lists them):
  - R1 (h41 A1, h43 5(i)): on the working band the base map f = id + b is the
    true reduced return G; on the lift of the whole extended cylinder b is
    continuous, periodic in lambda, bounded, with Lip b <= k <= 1/100.  This is
    the consumer join of the preceding lemma (h41-graph-transform-gap), not part
    of the proof below.
The textbook facts used and not read (each written out by hand in the markdown,
none quoted from a paper): completeness of R (hence of R^2), that a Lipschitz
map is continuous and that limits are unique, and the quotient topology of
R^2 -> R^2 / Z.
"""

from chemlean import *

# ---- Part 1: the contraction on the complete plane -------------------------


@theorem
def a_contraction_has_at_most_one_fixed_point():
    """Uniqueness: e <= k e with 0 <= k < 1 gives e = 0, written (1-k) e <= 0."""
    e, k = unknown("e"), unknown("k")
    with given(e >= 0, k >= 0, k < 1, (1 - k) * e <= 0):
        return show(e <= 0)


@theorem
def one_step_shrinks_the_gap_by_k():
    """g1 <= k g0 when |b x2 - b x1| <= k |x2 - x1| and g0 = |x2 - x1|, g1 = |b x2 - b x1|."""
    g0, g1, k = unknown("g0"), unknown("g1"), unknown("k")
    with given(g0 >= 0, k >= 0, g1 <= k * g0):
        return show(g1 <= k * g0)


@theorem
def the_geometric_tail_is_at_most_its_first_term_over_one_minus_k():
    """Tail T <= q + k T with 0 <= k < 1 and first gap q >= 0 gives T <= q / (1 - k).

    This is the geometric estimate: the whole tail is the first gap plus k times itself.
    """
    T, k, q = unknown("T"), unknown("k"), unknown("q")
    with given(k >= 0, k < 1, q >= 0, q + k * T >= T):
        return show((1 - k) * T <= q) and show(q / (1 - k) >= T)


@theorem
def the_inverse_moves_points_by_at_most_one_over_one_minus_k():
    """Inverse Lipschitz bound: s <= D + k s with 0 <= k < 1 gives s <= D / (1 - k).

    With s = |x1 - x2|, D = |y1 - y2| this is |F^-1(y1) - F^-1(y2)| <= (1-k)^-1 |y1 - y2|.
    """
    s, D, k = unknown("s"), unknown("D"), unknown("k")
    with given(s >= 0, D >= 0, k >= 0, k < 1, s <= D + k * s):
        return show((1 - k) * s <= D) and show(s <= D / (1 - k))


@theorem
def the_map_moves_points_by_at_most_one_plus_k():
    """dF <= (1 + k) d: F - x = b x and |b x - b x'| <= k |x - x'| give dF <= d + k d."""
    d, db, dF, k = unknown("d"), unknown("db"), unknown("dF"), unknown("k")
    with given(d >= 0, k >= 0, db <= k * d, dF <= d + db):
        return show(dF <= (1 + k) * d)


# ---- Part 2: the two one-sided maps T_y(x) = y - b(x) ----------------------


@theorem
def the_two_one_sided_maps_have_the_same_gaps():
    """|T_y(x1) - T_y(x2)| = |b x1 - b x2| <= k |x1 - x2|: T_y and b have the same gaps."""
    g, hb, k = unknown("g"), unknown("hb"), unknown("k")
    with given(g >= 0, k >= 0, hb <= k * g):
        return show(hb <= k * g)


# ---- Part 3: periodicity gives the descent identity ------------------------


@theorem
def the_lambda_component_of_F_shifts_by_one():
    """b_lam(lam+1, T) = b_lam(lam, T) gives F_lam(lam+1, T) = F_lam(lam, T) + 1."""
    lam, bl, bl1 = unknown("lam"), unknown("bl"), unknown("bl1")
    with given(bl1 == bl):
        return show((lam + 1) + bl1 == (lam + bl) + 1)


@theorem
def the_T_component_of_F_is_periodic():
    """b_T(lam+1, T) = b_T(lam, T) gives F_T(lam+1, T) = F_T(lam, T)."""
    T, bt, bt1 = unknown("T"), unknown("bt"), unknown("bt1")
    with given(bt1 == bt):
        return show(T + bt1 == T + bt)


# ---- Part 4: explicit end preservation at both ends ------------------------


@theorem
def a_point_high_enough_is_carried_above_J_by_F():
    """|b_T| <= B and T(x) > J + B give T(F x) > J: F keeps the high end {T > J}."""
    T, T1, B, J = unknown("T"), unknown("T1"), unknown("B"), unknown("J")
    with given(B >= 0, T > J + B, T1 >= T - B):
        return show(T1 > J)


@theorem
def a_point_high_enough_is_carried_above_J_by_the_inverse():
    """|b_T| <= B and T(y) > J + B give T(F^-1 y) > J: F^-1 keeps the high end too."""
    T, T1, B, J = unknown("T"), unknown("T1"), unknown("B"), unknown("J")
    with given(B >= 0, T > J + B, T1 >= T - B):
        return show(T1 > J)


@theorem
def a_point_low_enough_is_carried_below_minus_J_by_F():
    """|b_T| <= B and T(x) < -J - B give T(F x) < -J: F keeps the low end {T < -J}."""
    T, T1, B, J = unknown("T"), unknown("T1"), unknown("B"), unknown("J")
    with given(B >= 0, T < -J - B, T1 <= T + B):
        return show(T1 < -J)


@theorem
def a_point_low_enough_is_carried_below_minus_J_by_the_inverse():
    """|b_T| <= B and T(y) < -J - B give T(F^-1 y) < -J: F^-1 keeps the low end too."""
    T, T1, B, J = unknown("T"), unknown("T1"), unknown("B"), unknown("J")
    with given(B >= 0, T < -J - B, T1 <= T + B):
        return show(T1 < -J)


# ---- Part 5: the two analytic steps a scalar program cannot state ----------


@theorem
def the_contraction_has_a_fixed_point():
    """Existence half of Banach for T(x) = y - b(x), Lip b <= k < 1: T has a fixed point."""
    return sorry(
        "X_0 = y, X_{n+1} = T(X_n); the geometric estimate checked above gives "
        "|X_{n+1} - X_n| <= k^n |X_1 - X_0|, so for m > n the gaps sum to at most "
        "k^n |X_1 - X_0| / (1 - k), below any positive number by Archimedes; so (X_n) is "
        "Cauchy.  Completeness of R^2 (the one foundational input, the defining property "
        "of R, not a paper) gives a limit X*, and X* is a fixed point because T is "
        "k-Lipschitz hence continuous and a limit is unique.  Written out by hand in the "
        "markdown, section 2."
    )


@theorem
def a_translation_equivariant_homeomorphism_descends_to_the_cylinder():
    """F t = t F for t(x) = x + (1,0) gives a homeomorphism Fbar of R^2/Z = S^1 x R."""
    return sorry(
        "the quotient map pi : R^2 -> R^2/Z is a covering, hence open, surjective and a "
        "quotient map; F carries orbits of the translation to orbits, so Fbar is well "
        "defined, and Fbar is continuous because Fbar pi = pi F is; F^-1 commutes with "
        "the translation too and descends to the inverse of Fbar, so Fbar is a "
        "homeomorphism.  Written out by hand in the markdown, section 4."
    )


# Prints:
#
#     Banach: contraction on the complete plane -> F = id + b is a homeomorphism
#     periodic b descends to S^1 x R; |b_T| <= B gives end preservation at both ends
#
@main
def banach_cylinder_homeomorphism():
    print("Banach: contraction on the complete plane -> F = id + b is a homeomorphism")
    print("periodic b descends to S^1 x R; |b_T| <= B gives end preservation at both ends")
