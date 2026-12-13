"""Exponent bookkeeping for leaf r3-k4-cnew-audit-uses (second attempt).

What this file checks: for each class (A, B, C) of use of the section function C,
the power of p that the coordinate change of note 183 (1) leaves in the quantity the
consumer needs, and whether it is enough. Two shift sizes are carried:

* GENERIC: C_old - C_new = O(p^6) everywhere. It follows from the sizes that note 183 (1)
  states for the change (O(p^6) inner, O(p^7) scaled outer). Join NF_SIZES.
* SECTION: C_old - C_new = O(p^7) at the sections. This is R1 of the ledger, reduced in
  r3-k4-cnew-section-shift to its own five joins. Join R1.

The point of the second attempt: no class-A conclusion needs SECTION; GENERIC is enough,
because the class-A leaves are proofs in the coordinates of (1) and only their
conclusions are carried to the physical coordinates. R1 is needed only by a hit test of
width between p^5 and p^4 in v.

What this file does NOT check (named sorries below): the sizes of note 183 (1), R1, and the
reading of each leaf (the table of the markdown). Only integer powers of p. No float.
"""

from chemlean import *

# Powers of p.
INNER = 6  # note 183 (1): the change is O(p^6) in the inner variables
OUTER_SCALED = 7  # note 183 (1): O(p^7) in the scaled outer variables p^2 Y, V/p
DELTA = 3  # Delta = 2 pi a0 p^3, one circuit
V_ZOOM = 2  # v = (C - sigma p)/p^2, u = b/p^2
SECTION_C = 7  # R1: C_old - C_new = O(p^7) at the sections


@theorem
def the_generic_shift_of_C_is_p6():
    """C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H) with L exact and dC/dH bounded. In scaled outer
    variables p h moves by p^7, so h (and H) by p^6, so C by p^6."""
    generic_C = OUTER_SCALED - 1
    return show(generic_C == 6)


@theorem
def the_generic_shift_of_v_is_p4():
    generic_v = (OUTER_SCALED - 1) - V_ZOOM
    return all([show(generic_v == 4), show(generic_v > 0)])


@theorem
def a_bound_on_v_transfers_with_the_generic_shift():
    """h331 (H33new) gives v_new -> 0. v_old = v_new + O(p^4) at any point, so v_old -> 0.
    No per-circuit row of C_old is used, and R1 is not used."""
    generic_v = (OUTER_SCALED - 1) - V_ZOOM
    return show(generic_v >= 1)


@theorem
def the_shift_of_a_window_increment_does_not_grow_with_the_window():
    """The increment of C over a window is end minus start. Its shift is at most two point
    shifts, 2 p^6, whatever the number of circuits (up to p^-6 in h64 L5). In v: p^4."""
    endpoints = 2
    return all([show(endpoints == 2), show((OUTER_SCALED - 1) - V_ZOOM == 4)])


@theorem
def C1_for_C_old_per_circuit_would_need_R1():
    """If one insists on C1 for C_old circuit by circuit: the generic shift gives p^(6-3) = p^3,
    above p^4; the section shift gives p^4. So C1 for C_old needs R1. No consumer asks for it."""
    return all([show((OUTER_SCALED - 1) - DELTA == 3), show(SECTION_C - DELTA == 4), show(3 < 4)])


@theorem
def the_phase_shift_is_p6_from_the_sizes():
    """phi = arg(X + i Y1), A = X f + Y1 g. A is a function of the scaled outer variables: moves
    p^7. The frame f, g is built from k (inner, p^6) and m (outer, p^7). With |A| >= 1/sqrt 6
    (h332 J4) the angle moves by O(p^6). C2 needs D0 phi to move by O(p^3): p^(6-3) = p^3."""
    phi_shift = min(INNER, OUTER_SCALED)
    return all([show(phi_shift == 6), show(phi_shift - DELTA >= 3)])


@theorem
def the_u_shift_is_p4_and_its_D0_shift_is_the_u_row_error():
    """b = p^2 u is inner: moves p^6, so u moves p^4, D0 u moves p^(4-3) = p. The u rows of note
    183 (2) carry an error O(p). So the u rows survive, with a changed constant, and no room."""
    u_shift = INNER - V_ZOOM
    return all([show(u_shift == 4), show(u_shift - DELTA == 1)])


@theorem
def a_fixed_neighbourhood_absorbs_every_shift():
    """h64 N_delta0 has a radius delta0 fixed before p. The shifts in (u1, u2, v, phi) are
    p^4, p^4, p^4, p^6. All go to zero. So LOC holds in either coordinates for p small."""
    shifts = [INNER - V_ZOOM, INNER - V_ZOOM, (OUTER_SCALED - 1) - V_ZOOM, min(INNER, OUTER_SCALED)]
    return all([show(s > 0) for s in shifts])


@theorem
def a_hit_test_of_width_p_to_the_s_in_v_closes_for_s_below_4_without_R1():
    """A band of width p^s in v contains the shift if s < (shift exponent). Generic: 4. With R1: 5."""
    generic_v = (OUTER_SCALED - 1) - V_ZOOM
    section_v = SECTION_C - V_ZOOM
    return all([show(generic_v == 4), show(section_v == 5)])


@theorem
def the_tube_of_h44_cannot_be_pulled_back():
    """The tube of h44 has radius p^M, M > 12, in the weighted normal coordinates. Every shift is
    at most p^7 in C, so far above p^M. The tube must stay in the coordinates of (1) (route B)."""
    M_min = 13
    return all([show(SECTION_C < M_min), show((OUTER_SCALED - 1) - V_ZOOM < M_min)])


@theorem
def class_B_refined_row_of_C_breaks_for_C_old():
    """D0 C = p^4 [Lambda X Y1 + O(p)] needs a shift O(p^5) in D0 C. With R1 it is p^4: the size of
    the signal. Without R1 it is p^3: larger than the signal."""
    return all([show(SECTION_C - DELTA == 4), show(not (SECTION_C - DELTA >= 5))])


@theorem
def class_B_C_row_divided_by_Delta_p4_is_order_one():
    """h62 divides the C row by Delta p^4 = p^7. The shift p^7 gives p^0."""
    return show(SECTION_C - (DELTA + 4) == 0)


@theorem
def class_B_slow_entry_equals_the_v_shift_per_circuit():
    """Slow entry Delta p^2 = p^5. v shift at a section p^5. Ratio p^0."""
    return all([show(DELTA + 2 == 5), show(SECTION_C - V_ZOOM == 5)])


@theorem
def the_gap_beats_the_remainders_in_the_coordinates_of_1():
    """h41-graph-transform-gap: worst rate 1 - kappa p^5 against perturbations p^9 and p^12.
    This is a statement on the map in the coordinates of (1); the margin is p^4."""
    return all([show(9 - 5 == 4), show(12 > 5)])


# ---- Hand joins, named. Each stands for a statement, not a case.


@theorem
def NF_SIZES_note_183_change_sizes():
    return sorry(
        "NF_SIZES: the change of note 183 (1) is O(p^6) in the inner variables (s, b) and O(p^7)"
        " in the scaled outer variables (p^2 Y, V/p), with any fixed number of derivatives on a"
        " smaller domain, it fixes L exactly, and the same estimates hold uniformly on the band"
        " (|A| >= 1/sqrt 6, R bounded below in scaled variables). Stated in note 183 section 1"
        " and read there; it is a hand proposal of that note, not proved in any leaf"
    )


@theorem
def R1_the_section_shift_is_p7():
    return sorry(
        "R1: C_old - C_new = O(p^7) at the sections, for the full state. Needed here only by a hit"
        " test whose width in v lies between p^5 and p^4 (d = p^s with 4 <= s < 5, r3-k4-cnew-h4-pullback"
        " route B). Reduced in r3-k4-cnew-section-shift to S-torque, S-ripple, S-other, S-spin, S-cross"
    )


@theorem
def CLASSIFICATION_each_use_is_in_the_class_the_table_says():
    return sorry(
        "CLASSIFICATION: the reading of the leaves in the markdown table, including that each"
        " class-A and class-B leaf derives its rows in the coordinates of note 183 (1) (from the"
        " inner-averaged potential), not from the physical flow. A reading, not a program"
    )
