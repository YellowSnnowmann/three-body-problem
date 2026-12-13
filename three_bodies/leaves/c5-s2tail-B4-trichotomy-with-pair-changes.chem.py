"""Leaf c5-s2tail-B4-trichotomy-with-pair-changes: Theorem T for orbits whose nearest pair may change.

Setting. G = 1. E = -W < 0, no hit at d, no final departure, pair changes allowed. Rmax(t) is the
largest of the three Jacobi distances R_k = |x_k - cm of the other two|. A turn is a time with
Rmax > S that is a local maximum of Rmax. At a turn the pair {i,j} is the other two bodies than the
body k with Rmax = R_k, and u = E_pair(i,j) - E, c_k = m_k (m_i + m_j).

What is shown here (algebra, checked):
- the nearest gap at any time is at most b0 = Sigma / W (from U >= W);
- if the largest gap D exceeds 2 b0 / delta, the Jacobi distance of the third body of the nearest pair
  is larger than the other two, so Rmax picks out the far body;
- the bounds (U) and (L) of Theorem T, with b = b0, and the two margin/radius conversions.

Joins that no program checks (each a `sorry` below): J1 the Jacobi equations; J2 the energy split with
the centre of mass at rest; J3 a local maximum of Rmax is a local maximum of one R_k, and the maximum of
a continuous function on an interval is a turn; J4 final departure means Rmax -> infinity; J5 the
geometric inequalities between R_k and the gaps; J6 the separation of the nearest pair for large D
(so the identity of the pair is locally constant).

Sources: r2-g3-s2-caseII-restated-trichotomy.md (read, sections 1 to 4), LEAF_B.md (read). No outside paper.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_nearest_gap_is_bounded_by_the_energy():
    """K >= 0 and E = K - U = -W give U >= W. Each term m/r <= m/g where g is the smallest gap.
    So W <= Sigma / g, that is W g <= Sigma: the nearest gap is at most b0 = Sigma / W."""
    W, g, S, K, U = (unknown(n) for n in ("W", "g", "Sigma", "K", "U"))
    with given(W > 0, g > 0, K >= 0, U == W + K, U * g <= S):
        return show(W * g <= S) and show(g <= S / W)


@theorem
def the_far_body_has_the_largest_jacobi_distance():
    """Nearest pair {i,j}, third body k, D the largest gap, delta in (0,1), b0 the bound on r_ij.
    R_k >= D - b0 and every other R <= b0 + (1 - delta) D. If D > 2 b0 / delta then R_k > other R."""
    D, b0, dl, Rk, Ro = (unknown(n) for n in ("D", "b0", "delta", "Rk", "Ro"))
    with given(b0 > 0, dl > 0, dl < 1, D * dl > 2 * b0, Rk >= D - b0, Ro <= b0 + (1 - dl) * D):
        return show(Rk > Ro)


@theorem
def a_turn_radius_is_at_most_the_largest_gap():
    """R_k is a point-to-point distance to a convex combination of x_i, x_j, so R_k <= max(r_ki, r_kj) <= D.
    Hence Rmax > S gives D > S, and S >= 2 b0 / delta puts us in the previous theorem."""
    S, D, b0, dl, R = (unknown(n) for n in ("S", "D", "b0", "delta", "R"))
    with given(b0 > 0, dl > 0, S * dl >= 2 * b0, R > S, D >= R):
        return show(D * dl > 2 * b0)


@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk in [R - b, R + b]: mu/(R+b) <= m_i/r_ik + m_j/r_jk <= mu/(R-b)."""
    R, b, mi, mj, rik, rjk = (unknown(n) for n in ("R", "b", "mi", "mj", "rik", "rjk"))
    with given(
        b > 0, R > b, mi > 0, mj > 0, rik > 0, rjk > 0, rik >= R - b, rjk >= R - b, rik <= R + b, rjk <= R + b,
        example=[R == 10, b == 1, mi == 1, mj == 1, rik == 10, rjk == 10],
    ):
        return (
            show(mi / rik <= mi / (R - b))
            and show(mj / rjk <= mj / (R - b))
            and show(mi / rik >= mi / (R + b))
            and show(mj / rjk >= mj / (R + b))
        )


@theorem
def the_margin_at_a_turn_is_positive_from_six_b():
    """For R >= 6b, b > 0, c > 0:  c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R > 0."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def a_margin_bounds_the_turn_radius():
    """u >= e > 0 and u (R - b) <= c with R > b give R <= b + c / e."""
    u, e, c, R, b = (unknown(n) for n in ("u", "e", "c", "R", "b"))
    with given(e > 0, c > 0, R > b, u >= e, u * (R - b) <= c):
        return show(R - b <= c / e) and show(R <= b + c / e)


@theorem
def a_small_margin_means_a_large_radius():
    """u R >= (2/21) c_min and u <= e give R >= (2/21) c_min / e."""
    u, e, c, R = (unknown(n) for n in ("u", "e", "c", "R"))
    with given(e > 0, c > 0, R > 0, u * R >= (2 / 21) * c, u <= e):
        return show(R * e >= (2 / 21) * c) and show(R >= (2 / 21) * c / e)


@theorem
def the_common_constants_cover_every_far_body():
    """c_min <= c_k <= c_max. From u >= (2/21) c_k / R get u >= (2/21) c_min / R. From u <= c_k/(R-b)
    get u <= c_max / (R - b)."""
    u, R, b, ck, cmin, cmax = (unknown(n) for n in ("u", "R", "b", "ck", "cmin", "cmax"))
    with given(R > b, b > 0, R > 0, cmin > 0, cmin <= ck, ck <= cmax, u * R >= (2 / 21) * ck, u * (R - b) <= ck,
        example=[R == 10, b == 1, ck == 2, cmin == 1, cmax == 3, u == Fraction(1, 5)],
    ):
        return show(u * R >= (2 / 21) * cmin) and show(u * (R - b) <= cmax)


@theorem
def the_jacobi_equations_and_the_energy_split():
    """J1, J2: Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)], R R'' = |Q'|^2 - R'^2 + Q.Q'';
    with the centre of mass at rest E = E_pair + nu |Q'|^2/2 - Phi. Valid at every time for every
    choice of the far body, since neither uses the gate."""
    return sorry("hand calculus: Jacobi equations, second derivative of |Q|, kinetic energy split")


@theorem
def a_local_maximum_of_Rmax_is_a_turn_of_one_R_k():
    """J3: Rmax = max_k R_k, each R_k smooth where positive. If Rmax has a local maximum at t0 and
    Rmax(t0) = R_k(t0) then R_k <= Rmax <= Rmax(t0) = R_k(t0) near t0, so R_k has a local maximum:
    R_k' = 0, R_k'' <= 0. A continuous function on a closed interval with larger interior value
    than both ends has an interior maximum, a local maximum."""
    return sorry("elementary real analysis: compact maximum, local maximum of a max, second derivative test")


@theorem
def final_departure_is_Rmax_going_to_infinity():
    """J4: no final departure iff liminf Rmax < infinity. If Rmax -> infinity then D -> infinity and the
    nearest pair is unique and constant for large t (J6), so one body k has R_k -> infinity; conversely
    R_k -> infinity gives Rmax -> infinity."""
    return sorry("by reading: the_end_state, fact_what_is_left; plus J6 for constancy of the pair")


@theorem
def the_geometry_of_the_jacobi_distances():
    """J5: for the nearest pair {i,j} with r_ij <= b0, third body k, a_j = m_j/mu <= 1:
    r_ik, r_jk in [R_k - b0, R_k + b0]; R_k >= D - b0; R_i <= r_ij + (m_k/(m_j+m_k)) r_jk <= b0 + (1-delta) D."""
    return sorry("hand: triangle inequality for the Jacobi vectors")


@theorem
def trichotomy_with_pair_changes():
    """E < 0, no hit, no final departure, pair changes allowed, S = max(S1, 6 b0, 2 b0 / delta), b0 = Sigma/W.
    At every turn (U) and (L) hold with the nearest pair. Hence exactly one of
    B: sup over turns of R_n < infinity and every turn has u >= (2/21) c_min / sup R_n;
    O: R_n unbounded along turns and inf u_n = 0 (u_n > 0 at every turn).
    A common turn margin holds iff B."""
    return (
        the_nearest_gap_is_bounded_by_the_energy()
        and the_far_body_has_the_largest_jacobi_distance()
        and a_turn_radius_is_at_most_the_largest_gap()
        and the_interaction_is_between_two_bounds()
        and the_margin_at_a_turn_is_positive_from_six_b()
        and a_margin_bounds_the_turn_radius()
        and a_small_margin_means_a_large_radius()
        and the_common_constants_cover_every_far_body()
        and the_jacobi_equations_and_the_energy_split()
        and a_local_maximum_of_Rmax_is_a_turn_of_one_R_k()
        and final_departure_is_Rmax_going_to_infinity()
        and the_geometry_of_the_jacobi_distances()
    )


@theorem
def is_kind_O_empty_with_pair_changes():
    """Open, and not touched by B4. B4 restates the margin as a bound on turn radii; it does not bound them.
    Also the pair-virial route of the frozen Case I does not carry over: it needs a fixed pair over a window."""
    return sorry("open: sup of turn radii is finite for every orbit with E < 0, no hit, no final departure?")
