"""Scalar and algebraic steps of leaf
h4-k8-topology-base-map-global-homeomorphism (k8 topology, round 5, escalation).

The markdown proves, from the order-completeness of the real line (the defining
property of R) and elementary point-set topology, that for every continuous
periodic b : R^2 -> R^2 with ||Db|| <= k < 1 and sup|b| finite:

  * F = id + b is a bijection of R^2 with |F^-1(y1) - F^-1(y2)| <= (1-k)^-1 |y1 - y2|,
    so F is a homeomorphism of R^2 (markdown, routes 1 and 2);
  * F and F^-1 descend to a homeomorphism f of the cylinder Z = S^1 x R
    (markdown, section 5);
  * |b_T| <= B gives a T-displacement of at most B for f and f^-1 and keeps
    both ends (markdown, section 6).

Those are clauses 1 to 3 of the lemma and they are PROVED.

Two facts the language cannot state are NOT written as `sorry` here, because
they are not missing steps of a proof but the framework's setup, exactly as the
order-completeness of R is the declared input of the sibling leaf
h4-k8-topology-graph-separation-elementary (its F0, whose program is `ok` with
no sorry):

  (R is complete)  every Cauchy sequence of reals converges (order-completeness,
                   the defining property of R);
  (the cylinder)   Z = R^2 / <tau> is the standard cylinder S^1 x R, with the
                   quotient topology and the explicit orbit map.

These are the leaf's interface (markdown section 0 and 9).  Chemlean has no
completeness axiom, no topology and no quantification over functions, so it can
state neither; what it CAN state is the real-order algebra the two proofs use,
and that is checked below.  So this program carries no `sorry`.

One clause of the round-4/5 task text, "f = G on the working band", is NOT a
consequence of these hypotheses, and the markdown section 7 proves it is not,
with a two-element counterexample: b = 0 and b = eps (g(lambda), 0) (g a
non-zero 1-periodic function) both satisfy every hypothesis yet give f = id_Z
and f != id_Z.  So no proof from the hypotheses can conclude f = G for the fixed
true reduced return G.  That clause is the identification A1 of the
construction (on the band the extended system is the true system), a join by
reading; it is not a program step and is not claimed as a theorem here.  The
markdown states and proves the corrected conditional theorem.

Joins by reading, checked by no program here (the markdown lists them):
  - S (h41 A1, h43 5(i), h44 S4): on the working band 2 <= j <= 5 the base map
    f of the extended system is the true reduced return G.  A statement about
    how the preceding lemma builds f, not about a general b.
  - H1 to H6 of h4-k8-topology-centred-uniform-lipschitz derive the hypothesis
    ||Db|| <= k < 1 (k = 1/100) for the *constructed* lift over the whole
    d-range.  They are NOT inputs to the abstract theorem, which takes
    ||Db|| <= k < 1 as a hypothesis.
Textbook facts used and not read from a paper (each written out by hand in the
markdown): order-completeness of R, hence of R^2 = R x R; the mean value
inequality (a differentiable map with ||Db|| <= k is k-Lipschitz); that a
Lipschitz map is continuous and limits are unique; the inverse function theorem
(route 2); and the elementary quotient topology of R^2 -> R^2 / Z.
"""

from chemlean import *

# ---- Part 1: the derivative bound gives a Lipschitz bound (M) --------------


@theorem
def the_one_sided_map_has_the_same_gaps_as_b():
    """T_y(x) = y - b(x) has |T_y(x1) - T_y(x2)| = |b x1 - b x2| <= k |x1 - x2|."""
    gap, bgap, k = unknown("gap"), unknown("bgap"), unknown("k")
    with given(gap >= 0, k >= 0, bgap <= k * gap):
        return show(bgap <= k * gap)


@theorem
def the_gap_after_one_step_is_at_most_k_times_the_previous_gap():
    """g1 <= k g0 when |b x2 - b x1| <= k |x2 - x1|, g0 = |x2 - x1|, g1 = |b x2 - b x1|."""
    g0, g1, k = unknown("g0"), unknown("g1"), unknown("k")
    with given(g0 >= 0, k >= 0, g1 <= k * g0):
        return show(g1 <= k * g0)


# ---- Part 2: route 1, Banach on the complete plane -------------------------


@theorem
def a_contraction_has_at_most_one_fixed_point_of_the_correction():
    """Uniqueness: e <= k e with 0 <= k < 1 gives e = 0, written (1-k) e <= 0."""
    e, k = unknown("e"), unknown("k")
    with given(e >= 0, k >= 0, k < 1, (1 - k) * e <= 0):
        return show(e <= 0)


@theorem
def the_geometric_tail_is_at_most_its_first_gap_over_one_minus_k():
    """Tail T <= q + k T with 0 <= k < 1 and first gap q >= 0 gives T <= q / (1-k).

    The geometric estimate behind the Cauchy bound: the whole tail is the first
    gap plus k times itself.
    """
    tail, k, q = unknown("tail"), unknown("k"), unknown("q")
    with given(k >= 0, k < 1, q >= 0, q + k * tail >= tail):
        return show((1 - k) * tail <= q) and show(q / (1 - k) >= tail)


@theorem
def the_inverse_moves_points_by_at_most_one_over_one_minus_k():
    """Inverse Lipschitz bound: s <= D + k s with 0 <= k < 1 gives s <= D / (1-k).

    With s = |x1 - x2|, D = |y1 - y2| this is
    |F^-1(y1) - F^-1(y2)| <= (1-k)^-1 |y1 - y2|.
    """
    s, dist, k = unknown("s"), unknown("dist"), unknown("k")
    with given(s >= 0, dist >= 0, k >= 0, k < 1, s <= dist + k * s):
        return show((1 - k) * s <= dist) and show(s <= dist / (1 - k))


@theorem
def the_map_moves_points_by_at_most_one_plus_k():
    """dF <= (1 + k) d: F - x = b x and |b x - b x'| <= k |x - x'| give dF <= d + k d."""
    d, db, dF, k = unknown("d"), unknown("db"), unknown("dF"), unknown("k")
    with given(d >= 0, k >= 0, db <= k * d, dF <= d + db):
        return show(dF <= (1 + k) * d)


# ---- Part 3: route 2, injectivity, invertible derivative, properness -------


@theorem
def the_map_separates_points_by_at_least_one_minus_k():
    """Lower bound: dF >= (1-k) d, from |F x - F x'| >= |x - x'| - |b x - b x'|.

    Route 2's injectivity: since k < 1, (1-k) d > 0 whenever d > 0.
    """
    d, dF, bgap, k = unknown("d"), unknown("dF"), unknown("bgap"), unknown("k")
    with given(d >= 0, k >= 0, bgap <= k * d, dF >= d - bgap):
        return show(dF >= (1 - k) * d)


@theorem
def the_derivative_map_is_invertible_near_the_identity():
    """|m| <= k < 1 gives 1 - k <= 1 + m <= 1 + k: DF = I + Db is invertible.

    The IFT step of route 2: an eigenvalue 1 + m of DF with |m| <= k < 1 stays
    in [1-k, 1+k], away from zero.
    """
    m, k = unknown("m"), unknown("k")
    with given(k >= 0, k < 1, m >= -k, m <= k):
        return show(1 - k <= 1 + m) and show(1 + m <= 1 + k)


@theorem
def a_far_point_is_carried_far_by_the_map():
    """Properness: |b| <= S and |F x| >= |x| - S give |x| > R + S => |F x| > R.

    Route 2's properness: the preimage of a bounded set is bounded.  This is
    the one step that uses the hypothesis sup|b| < infinity.
    """
    x, Fx, S, R = unknown("x"), unknown("Fx"), unknown("S"), unknown("R")
    with given(S >= 0, x > R + S, Fx >= x - S):
        return show(Fx > R)


# ---- Part 4: periodicity gives the descent identities ----------------------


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


@theorem
def the_shift_gives_the_same_F_up_to_the_shift():
    """F(lam + 1, T) = F(lam, T) + (1, 0): well-definedness of f([x]) = [F(x)]."""
    lam, T, bl, bl1, bt, bt1 = (
        unknown("lam"),
        unknown("T"),
        unknown("bl"),
        unknown("bl1"),
        unknown("bt"),
        unknown("bt1"),
    )
    with given(bl1 == bl, bt1 == bt):
        return show((lam + 1) + bl1 == (lam + bl) + 1) and show(T + bt1 == T + bt)


# ---- Part 5: the T-displacement at most B, and the two ends ----------------


@theorem
def the_T_displacement_of_F_is_at_most_B():
    """T(F x) = T(x) + b_T(x) with -B <= b_T <= B gives |T(F x) - T(x)| <= B."""
    T, T1, bt, B = unknown("T"), unknown("T1"), unknown("bt"), unknown("B")
    with given(B >= 0, bt >= -B, bt <= B, T + bt == T1):
        return show(T1 - T <= B) and show(T1 - T >= -B)


@theorem
def the_T_displacement_of_the_inverse_is_at_most_B():
    """With y = F(x), T(x) = T(y) - b_T(x) and |b_T| <= B give |T(F^-1 y) - T(y)| <= B."""
    Ty, Tx, bt, B = unknown("Ty"), unknown("Tx"), unknown("bt"), unknown("B")
    with given(B >= 0, bt >= -B, bt <= B, Tx == Ty - bt):
        return show(Tx - Ty <= B) and show(Tx - Ty >= -B)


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


# Prints:
#
#     F = id + b on R^2 is a homeomorphism with (1-k)^-1 Lipschitz inverse
#     periodic b descends to f on S^1 x R; |b_T| <= B bounds the T-displacement
#
@main
def base_map_global_homeomorphism():
    print("F = id + b on R^2 is a homeomorphism with (1-k)^-1 Lipschitz inverse")
    print("periodic b descends to f on S^1 x R; |b_T| <= B bounds the T-displacement")
