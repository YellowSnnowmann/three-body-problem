"""Leaf b4-s2-tail-trichotomy-pair-changes (round 2): the trichotomy, its obstruction, and the
Case window it leaves.

Setting. G = 1. Masses m_1, m_2, m_3 > 0. E = -W < 0, W > 0. NOHIT(d): every gap is >= d > 0 for all
t >= 0, so the motion exists for all time. NFD (no final departure): liminf over t -> infinity of the
diameter is finite. Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3, b0 = Sigma / W.

For a body k with the other two i, j: R_k = |x_k - centre of mass of the other two|, and
Rmax(t) = max_k R_k(t). A *turn* is a time t_n with Rmax(t_n) > S that is a local maximum of Rmax,
where S = max(S1, 8 b0, 2 b0 / delta), delta = min over ordered pairs (a, b) of m_a/(m_a + m_b) in
(0, 1/2]. Write R_n = Rmax(t_n), r_n = the nearest gap at t_n, and at the turn u_n = E_pair - E (the
two-body energy of the nearest pair). c_k = m_k (m_i + m_j) is the mass product of the far body and
its pair; c_min <= c_k <= c_max. Q_2 = max over pairs {a,b} of m_a m_b.

MG: a common turn margin, some e > 0 with u_n >= e at every turn. BR: sup_n R_n < infinity.

What the program checks (exact arithmetic; no `sorry`): the nearest-gap bound, the section room, the
far-body separation, the two one-sided bounds on u_n, the two conversions between a margin and a
turn-radius bound, the kind-O pinch, the diameter/radius bookkeeping, the order facts, the new turn-
data obstruction (the pinch admits unbounded R_n), and the new Case-window arithmetic (a Case I
margin forces a finite radius ceiling). The physical and analytic steps are hand joins, written out
in the .md and listed there: J1 the Jacobi equations and the energy split; J2' the radial equation at
a turn; J3 a local maximum of Rmax is a turn of one R_k; J5 the triangle inequalities of the Jacobi
distances; J1' the far-set topology; J6 the pair equation and its tide bound; J7 the window bootstrap;
and NFD is taken as a definition. No source paper is used or read.
"""

from chemlean import *


def _pos(*names):
    """Positive unknowns, so a sum or a difference of them is known positive at once."""
    return tuple(unknown(n, above=0) for n in names)


def _any(*names):
    """Signed unknowns."""
    return tuple(unknown(n) for n in names)


# --------------------------------------------------------------------------------------------------
# Section room and the identification of the far body at a turn.
# --------------------------------------------------------------------------------------------------


@theorem
def the_nearest_gap_is_at_most_b0():
    """K >= 0 and E = K - U = -W give U >= W. Each term m_a m_b / r_ab is at most m_a m_b / g for the
    smallest gap g, so U <= Sigma / g. Hence W <= Sigma / g and the nearest gap is at most b0."""
    W, g, Sig, K, U = _pos("W", "g", "Sigma") + _any("K", "U")
    with given(K >= 0, U == W + K, U * g <= Sig):
        return show(W * g <= Sig) and show(g <= Sig / W)


@theorem
def the_far_body_has_the_largest_radius():
    """Nearest pair {i,j}, third body k, largest gap D, delta in (0,1), b0 the bound on r_ij:
    R_k >= D - b0 and each other Jacobi radius <= b0 + (1 - delta) D. If D delta > 2 b0 then
    R_k is strictly the largest, so Rmax picks out the third body of the nearest pair."""
    b0, dl, D, Rk, Ro = _pos("b0", "delta", "D") + _any("Rk", "Ro")
    with given(dl < 1, D * dl > 2 * b0, Rk >= D - b0, Ro <= b0 + (1 - dl) * D):
        return show(Rk > Ro)


@theorem
def a_turn_radius_exceeds_the_largest_gap_over_the_section():
    """R_k is the distance from x_k to a convex combination of x_i, x_j, so R_k <= max(r_ki, r_kj) <= D.
    Hence Rmax > S gives D > S, and S >= 2 b0 / delta puts D delta > 2 b0 (the gate of the previous
    theorem)."""
    b0, dl, S, D, R = _pos("b0", "delta", "S") + _any("D", "R")
    with given(S * dl >= 2 * b0, R > S, D >= R):
        return show(D * dl > 2 * b0)


@theorem
def a_far_turn_leaves_room_for_the_pair():
    """At a turn r <= b0 (nearest gap) and R >= S >= 8 b0. So R >= 8 r, R - r >= 7 R / 8,
    R + r <= 9 R / 8, and R - r > 0."""
    R, r, b0, S = _pos("R", "r", "b0", "S")
    with given(r <= b0, R >= S, S >= 8 * b0):
        a1 = show(R >= 8 * r)
        a2 = show(R - r >= 7 * R / 8)
        a3 = show(R + r <= 9 * R / 8)
        a4 = show(R - r > 0)
    return a1 and a2 and a3 and a4


# --------------------------------------------------------------------------------------------------
# The potential and kinetic bounds at a turn, and the two one-sided bounds on u_n.
# --------------------------------------------------------------------------------------------------


@theorem
def the_pair_potential_beats_eight_ninths_of_B_over_R():
    """The pull of k on the pair is Phi = m_k (m_i/d_i + m_j/d_j) with d_i, d_j in [R-r, R+r] (J5);
    the lower bound Phi >= B/(R+r) is that geometry. With R + r <= 9 R / 8 it gives Phi >= 8 B/(9 R)."""
    R, r, B, Phi = _pos("R", "r", "B") + _any("Phi",)
    with given(Phi >= B / (R + r), R + r <= 9 * R / 8):
        return show(Phi >= 8 * B / (9 * R))


@theorem
def the_outer_kinetic_energy_is_at_most_thirty_two_over_49():
    """K_out = (nu/2)|Y'|^2. At a turn R' = 0 and R'' <= 0, so K_out <= B R / (2 (R-r)^2) (J2', the
    radial equation, distance bounds J5). With R - r >= 7 R / 8 this is K_out <= 32 B/(49 R)."""
    R, r, B, w, T = _pos("R", "r", "B", "w") + _any("T",)
    with given(w == R - r, w >= 7 * R / 8, T >= 0, T <= B * R / (2 * w ** 2)):
        return show(T <= 32 * B / (49 * R))


@theorem
def the_margin_at_a_turn_is_at_least_104_over_441():
    """u = E_pair - E = Phi - K_out. With Phi >= 8 B/(9 R) and K_out <= 32 B/(49 R):
    u >= (8/9 - 32/49) B/R = 104 B / (441 R) > 0. The constant is sharp for R >= 8 b0."""
    R, B, pot, T, u = _pos("R", "B") + _any("pot", "T", "u")
    with given(u == pot - T, pot >= 8 * B / (9 * R), T <= 32 * B / (49 * R)):
        return show(u >= 104 * B / (441 * R)) and show(u > 0)


@theorem
def the_margin_at_a_turn_is_at_most_B_over_R_minus_r():
    """Phi <= B/(R-r) (the same geometry, upper side) and K_out >= 0, so u <= B/(R-r); with
    B <= B_max the pointwise upper bound is u <= B_max/(R-r)."""
    R, r, B, Bmax, w, pot, T, u = _pos("R", "r", "B", "Bmax", "w") + _any("pot", "T", "u")
    with given(w == R - r, B <= Bmax, pot <= B / w, T >= 0, u == pot - T):
        a1 = show(u <= B / w)
        a2 = show(u <= Bmax / w)
    return a1 and a2


@theorem
def a_turn_radius_bound_gives_one_common_margin():
    """Every turn has R_n <= Sigma and B >= B_min, so u_n >= 104 B/(441 R_n) >= 104 B_min/(441 Sigma).
    A positive uniform margin u* = 104 B_min / (441 Sigma)."""
    R, B, Bmin, Sig, u = _pos("R", "B", "Bmin", "Sigma") + _any("u",)
    with given(R <= Sig, B >= Bmin, u >= 104 * B / (441 * R)):
        return show(u >= 104 * Bmin / (441 * Sig))


@theorem
def one_common_margin_bounds_every_turn_radius():
    """u_n >= u* > 0 and u_n <= B_max/(R_n - r_n) with r_n <= b0 give R_n - r_n <= B_max/u* and
    R_n <= b0 + B_max/u*. A finite bound Sigma* on the turn radii."""
    R, r, b0, Bmax, w, us, u = _pos("R", "r", "b0", "Bmax", "w", "u_star") + _any("u",)
    with given(w == R - r, r <= b0, u >= us, u <= Bmax / w):
        a1 = show(w <= Bmax / us)
        a2 = show(R <= b0 + Bmax / us)
    return a1 and a2


# --------------------------------------------------------------------------------------------------
# The kind-O pinch (the two-sided bound on u_n R_n), with pair changes allowed.
# --------------------------------------------------------------------------------------------------


@theorem
def the_kind_O_pinch():
    """At every far turn, whatever the pair: 104 B_min/441 <= u_n R_n and u_n (R_n - r_n) <= B_max.
    Also u_n R_n <= (8/7) B_max, since r_n <= R_n / 8. The two sides differ by a bounded factor, so
    no inequality on u alone separates BR from kind O."""
    R, r, Bmin, Bmax, u = _pos("R", "r", "Bmin", "Bmax") + _any("u",)
    with given(r <= R / 8, u * R >= 104 * Bmin / 441, u * (R - r) <= Bmax):
        a1 = show(u * R >= 104 * Bmin / 441)
        a2 = show(u * (R - r) <= Bmax)
        a3 = show(u * R <= 8 * Bmax / 7)
    return a1 and a2 and a3


# --------------------------------------------------------------------------------------------------
# The bookkeeping between the radius of a nearest pair and the diameter.
# --------------------------------------------------------------------------------------------------


@theorem
def the_nearest_radius_and_the_diameter_differ_by_at_most_the_gap():
    """rho = R of a nearest pair at t, diam = the largest gap. rho <= diam <= rho + g, and g <= b0.
    So the diameter is bounded exactly when the radius of the nearest pair is."""
    rho, diam, g, Pe = _any("rho", "diam", "g", "P_over_e")
    with given(rho <= diam, diam <= rho + g, g <= Pe):
        return show(rho <= diam) and show(diam <= rho + Pe)


@theorem
def a_turn_radius_bound_bounds_the_diameter():
    """rho <= Sigma and diam <= rho + b0 give diam <= Sigma + b0 at every time."""
    rho, diam, Sig, Pe = _any("rho", "diam", "Sigma", "P_over_e")
    with given(rho <= Sig, diam <= rho + Pe):
        return show(diam <= Sig + Pe)


@theorem
def an_interior_maximum_exceeds_the_turn_bound():
    """Order facts of the far-set maximum argument (J1'): if R(T) > L + S and both ends of [s1, s2]
    have R <= L + S, the maximum of R on [s1, s2] is interior and its value exceeds Sigma."""
    L, RT, Eend, Sig, S = _any("L", "RT", "Eend", "Sigma", "S")
    with given(Eend <= L + S, RT > Sig, RT > L + S, Sig > 0):
        return show(RT > Eend) and show(RT > Sig)


# --------------------------------------------------------------------------------------------------
# NEW. The obstruction: the turn-wise data admit unbounded turn radii.
# --------------------------------------------------------------------------------------------------


@theorem
def the_turn_wise_data_admit_unbounded_radii():
    """OBSTRUCTION. For EVERY R >= 8 b0 there are turn-data satisfying all four turn inequalities:
    with 0 < r <= b0 and B_min <= B <= B_max and u = 104 B / (441 R),
       104 B_min / 441 <= u R,  u <= B / (R - r),  u (R - r) <= B_max.
    Since R ranges over all of [8 b0, infinity), the local estimates of the pinch are satisfied with
    R arbitrarily large. So no consequence of the turn-wise estimates bounds the turn radii: the
    equivalence MG <=> BR cannot be upgraded to a bound by the pinch and the turn geometry alone."""
    R, r, b0, B, Bmin, Bmax, u = _pos("R", "r", "b0", "B", "Bmin", "Bmax", "u")
    with given(r <= b0, R >= 8 * b0, B >= Bmin, B <= Bmax, u == 104 * B / (441 * R),
               example=[R == 8, b0 == 1, r == 1, B == 1, Bmin == 1, Bmax == 1,
                        u == 104 / (441 * 8)]):
        a1 = show(u * R >= 104 * Bmin / 441)
        a2 = show(u <= B / (R - r))
        a3 = show(u * (R - r) <= Bmax)
    return a1 and a2 and a3


# --------------------------------------------------------------------------------------------------
# NEW. The Case window: a Case I margin forces a finite radius ceiling.
# --------------------------------------------------------------------------------------------------


@theorem
def a_case_one_margin_forces_a_radius_ceiling():
    """CASE WINDOW. If 2 W d > Q_2 (Q_2 the largest pair product) and the current pair has
    m = m_i m_j <= Q_2, then delta = W - m/(2 d) > 0. A margin u >= delta/2 together with the upper
    pinch u <= c/(R - r), the room w = R - r > 0, r <= b0 and c <= c_max gives
    R <= r + 2 c / delta <= b0 + 2 c_max / delta. Uniformly over pairs, with
    delta_min = W - Q_2/(2 d) > 0, every turn has R_n <= b0 + 2 c_max / delta_min."""
    W, d, Q, m, delta, c, cmax, r, b0, R, u, w = (
        _pos("W", "d", "Q2", "m", "delta", "c", "cmax", "r", "b0", "R", "u", "w")
    )
    with given(2 * W * d > Q, m <= Q, delta == W - m / (2 * d), u >= delta / 2, u <= c / w,
               c <= cmax, w == R - r, r <= b0,
               example=[W == 1, d == 1, Q == 1, m == 1, delta == 1 / 2, c == 1, cmax == 1,
                        r == 1, b0 == 1, R == 5, u == 1 / 4, w == 4]):
        a1 = show(delta > 0)
        a2 = show(R <= b0 + 2 * cmax / delta)
    return a1 and a2


# --------------------------------------------------------------------------------------------------
# The assembly. Only checked arithmetic is called; the physical and analytic steps are the hand
# joins J1, J2', J3, J5, J6, J7 and the far-set topology J1', written out in the markdown.
# --------------------------------------------------------------------------------------------------


@theorem
def a_common_turn_margin_iff_bounded_turn_radii():
    """MG iff BR. (BR => MG) a_turn_radius_bound_gives_one_common_margin. (MG => BR)
    one_common_margin_bounds_every_turn_radius. Both directions use the two one-sided bounds and
    nothing else: no gate, no switch, no fixed pair."""
    return (
        the_nearest_gap_is_at_most_b0()
        and the_far_body_has_the_largest_radius()
        and a_turn_radius_exceeds_the_largest_gap_over_the_section()
        and a_far_turn_leaves_room_for_the_pair()
        and the_pair_potential_beats_eight_ninths_of_B_over_R()
        and the_outer_kinetic_energy_is_at_most_thirty_two_over_49()
        and the_margin_at_a_turn_is_at_least_104_over_441()
        and the_margin_at_a_turn_is_at_most_B_over_R_minus_r()
        and a_turn_radius_bound_gives_one_common_margin()
        and one_common_margin_bounds_every_turn_radius()
    )


@theorem
def bounded_turn_radii_iff_bounded_diameter():
    """BR iff bounded diameter, under NOHIT and NFD. (bounded diameter => BR) the definition of R_n
    and a_turn_radius_bound_bounds_the_diameter. (BR => bounded diameter) the far-set maximum
    argument (J1', the hand topology), with an_interior_maximum_exceeds_the_turn_bound for the order
    facts and the_nearest_radius_and_the_diameter_differ_by_at_most_the_gap for the bookkeeping."""
    return (
        the_nearest_radius_and_the_diameter_differ_by_at_most_the_gap()
        and a_turn_radius_bound_bounds_the_diameter()
        and an_interior_maximum_exceeds_the_turn_bound()
    )


@theorem
def trichotomy_with_pair_changes():
    """The three-way equivalence. Under NOHIT and NFD, for an orbit of any masses with pair changes:

      MG (a common turn margin) <=> BR (sup of the turn radii finite) <=> bounded diameter;

    and the pinch 104 B_min/441 <= u_n R_n and u_n (R_n - r_n) <= B_max holds at every turn. This is
    an equivalence, not a bound: by the_turn_wise_data_admit_unbounded_radii it cannot be upgraded to
    a bound by the turn-wise estimates. Its content is the reduction MG = BR = (bounded diameter)."""
    return (
        a_common_turn_margin_iff_bounded_turn_radii()
        and bounded_turn_radii_iff_bounded_diameter()
        and the_kind_O_pinch()
        and the_turn_wise_data_admit_unbounded_radii()
    )


@theorem
def kind_O_is_confined_to_case_two():
    """The one place the reduction shrinks the core. If 2 W d > Q_2 = max over pairs of m_a m_b, then
    at every far turn the pair virial (J6, J7, hand) gives a margin u_n >= delta_min/2 with
    delta_min = W - Q_2/(2 d) > 0, and a_case_one_margin_forces_a_radius_ceiling gives
    R_n <= b0 + 2 c_max / delta_min < infinity. So sup_n R_n < infinity (BR): a kind-O orbit forces
    2 W d <= Q_2. Hence Q_II is confined to the single Case II window {2 W d <= Q_2}."""
    return (
        a_case_one_margin_forces_a_radius_ceiling()
        and the_margin_at_a_turn_is_at_most_B_over_R_minus_r()
        and trichotomy_with_pair_changes()
    )
