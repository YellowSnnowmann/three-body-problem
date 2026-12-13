from chemlean import *

# Lemma r2-g6-r-note179-sec5-descent-and-transfer-to-178.
#
# JOINS BY READING (no program here checks them; the md lists them in full):
#   J1. Note 178's proof, steps T1 to T6 (md section 3), is read and re-stated by hand.
#   J2. FL-eq (the first-leg interface for equal inner masses, with algebraic inputs)
#       is a sorry below. It rests on note 179 sections 1 to 4 (audited in a sibling leaf,
#       proved-conditional) and on the extension from rational to bounded-degree algebraic
#       inputs (md section 5, by hand).
#   J3. Note 131 section 1 (a positive clock gap bounds the turn radius) is read, not checked.
#   J4. Sutherland's three theorems are used only inside note 179 section 1, not here.
# Sources: notes 41, 122, 125, 126, 128, 131, 132, 177, 178, 179 (read, in this repo; 128 and 125
# partly). Note 123 (conjugate bounds) NOT read; its use is only as quoted by 125, 131, 132.
# Float runs: none. All identities are exact.


# ----------------------------------------------------------------------------
# Audit of the reciprocals that note 179 section 5 adjoins.
# ----------------------------------------------------------------------------


@theorem
def four_K_minus_m_is_a_positive_constant():
    """K = m + c is the TOTAL mass (note 122 section 1), so 4K - m = 3m + 4c > 0.

    No reciprocal of 4K - m needs adjoining: it is a fixed positive rational. The same fact
    shows S(+-1) = 3/4 cannot satisfy m S = 3 K xi^2 (that would force m = 4K > m + c).
    """
    m, c = [unknown(n) for n in ("m", "c")]
    with given(m > 0, c > 0):
        K = m + c
        return show(4 * K - m == 3 * m + 4 * c) and show(4 * K - m > 0)


@theorem
def S_at_plus_minus_one_cannot_meet_the_radial_equation():
    """Equation (3) of note 179 at xi^2 = 1 reads m (3/4) = 3 K, i.e. m = 4K, impossible for K = m + c."""
    m, c = [unknown(n) for n in ("m", "c")]
    with given(m > 0, c > 0):
        return show(m * (3 / 4) - 3 * (m + c) < 0)


@theorem
def three_K_minus_w_squared_is_at_least_K_over_two_when_z_squared_is_near_2K():
    """On the real failure sequence z^2 -> 2K, so z^2 <= 5K/2 eventually. With w = e.z, e^2 = 1,
    Cauchy-Schwarz gives w^2 <= z^2, hence 3K - w^2 >= K/2. (Note 179 section 5, repaired.)"""
    K, w2, z2 = [unknown(n) for n in ("K", "w2", "z2")]
    with given(K > 0, w2 <= z2, z2 <= 5 * K / 2):
        return show(3 * K - w2 >= K / 2)


@theorem
def cauchy_schwarz_for_the_unit_axis_e():
    """With e.e = 1: z.z - (e.z)^2 = |e x z|^2 >= 0 (Lagrange identity), so w^2 <= z^2."""
    e1, e2, e3, z1, z2, z3 = [unknown(n) for n in ("e1", "e2", "e3", "z1", "z2", "z3")]
    with given(e1**2 + e2**2 + e3**2 == 1):
        w = e1 * z1 + e2 * z2 + e3 * z3
        zz = z1**2 + z2**2 + z3**2
        cross = (e2 * z3 - e3 * z2) ** 2 + (e3 * z1 - e1 * z3) ** 2 + (e1 * z2 - e2 * z1) ** 2
        return show(zz - w**2 == cross)


@theorem
def mass_difference_reciprocal_is_not_needed_for_fixed_equal_masses():
    """For m1 = m2 the factor (m1 - m2) of note 177 section 1 is the constant 0 and is dropped; the
    moments M_j = m1 b1^j + m2 b2^j with b = (+1/2, -1/2) vanish for odd j (so note 179 works at
    N_j = 2p + 2 + 3j). Checked for odd j up to 41."""
    mu = 3
    return all(mu * (1 / 2) ** j + mu * (-1 / 2) ** j == 0 for j in range(1, 42, 2))


# ----------------------------------------------------------------------------
# Eccentricity: the hypothesis (2) of 178 versus the hypothesis of the first-leg test.
# ----------------------------------------------------------------------------


@theorem
def inner_eccentricity_vector_in_launch_variables():
    """m * (u x (q x u)/m - q/r) = (A - m) q/r - C0 with A = r (u.u + 1)/2, C0 = (1-u.u) q/2 + D u,
    D = q.u (note 132 section 1, lambda = 1). Componentwise, with r q-hat = q. This is an identity."""
    r, uu, D, m, qi, ui = [unknown(n) for n in ("r", "uu", "D", "m", "qi", "ui")]
    A = r * (uu + 1) / 2
    C0 = (1 - uu) * qi / 2 + D * ui
    with given(r > 0):
        lhs = uu * qi - D * ui - m * qi / r  # (u x (q x u))_i = u.u q_i - (q.u) u_i
        rhs = (A - m) * qi / r - C0
        return show(lhs == rhs)


@theorem
def norm_squared_of_C0_is_r_minus_A_squared_plus_D_squared():
    """|C0|^2 = (r - A)^2 + D^2 when q.q = r^2, D = q.u, A = r (u.u + 1)/2 (note 132 section 1).

    Hence |e_vec| >= eta/m... : on the tail A -> m, so |ecc| = |C0|/m + o(1) and (2) of note 178
    gives (r - A)^2 + D^2 >= eta^2 m^2 / 4 for large R, the form note 179 needs.
    """
    r, uu, D = [unknown(n) for n in ("r", "uu", "D")]
    A = r * (uu + 1) / 2
    # |C0|^2 = ((1-uu)/2)^2 q.q + 2 ((1-uu)/2) D (q.u) + D^2 uu, with q.q = r^2 and q.u = D
    c0sq = ((1 - uu) / 2) ** 2 * r**2 + 2 * ((1 - uu) / 2) * D * D + D**2 * uu
    return show(c0sq == (r - A) ** 2 + D**2)


@theorem
def h_plus_h_minus_is_a_quarter_of_the_eccentricity_square():
    """h_s = (r - A - s i D)/2 for s = +-1, i^2 = -1: h_+ h_- = ((r - A)^2 + D^2)/4."""
    x, D, i2 = [unknown(n) for n in ("x", "D", "i2")]
    # (x - i D)(x + i D) = x^2 - i^2 D^2; i2 stands for i^2 (the program has no complex numbers).
    with given(i2 == -1):
        return show((x**2 - i2 * D**2) / 4 == (x**2 + D**2) / 4)


# ----------------------------------------------------------------------------
# Exponent bookkeeping of the comparison step (note 132 section 3 / note 178).
# ----------------------------------------------------------------------------


@theorem
def exponent_of_the_comparison_is_consistent_for_C_above_p_plus_3():
    """The clock changes by O_p(R^(1-C)) and the drift allowance is at least c0 R^(-(p-2)/2).
    For every integer order p >= 5 and every C > p + 3: 1 - C < -(p-2)/2, so the change is
    eventually below half the allowance. Checked p = 5..400, C = p+4 .. p+40 (integers)."""
    return all(1 - C < -(p - 2) / 2 for p in range(5, 401) for C in range(p + 4, p + 41))


@theorem
def the_scaled_velocity_error_exponent():
    """Six-component error eps = R^(-C) gives O(R sqrt(eps)) = O(R^(1 - C/2)) in sqrt(R) V in
    note 178; with C > p + 4 this is below R^(-(p-2)/2) when 1 - C/2 < -(p-2)/2 i.e. C > p.
    Note 178 states O(R sqrt eps) for the scaled velocity and O(R^(1-C)) for the radicand part;
    the weaker of the two is used. Checked on the same grid."""
    return all(1 - C / 2 < -(p - 2) / 2 for p in range(5, 401) for C in range(p + 4, p + 41))


# ----------------------------------------------------------------------------
# What is NOT shown here (named sorries).
# ----------------------------------------------------------------------------


@theorem
def first_leg_interface_for_equal_inner_masses_with_algebraic_inputs():
    """FL-eq. Fix positive rationals m1 = m2 and c. Fix B, D', eta, a comparison floor d and spin
    slack. There are p and R0 such that every admissible state at normalized radius R >= R0
    (coordinates in one field of degree <= D', conjugates and denominators <= R^B, spin slack,
    velocity box, (r-A)^2 + D^2 >= eta, exact normalized energy) has |F_<(p+1)| > 2 error_p."""
    return sorry(
        "Note 179 sections 1 to 4 (equal masses, space) joined to notes 125, 126 (section 4 with fixed eta), "
        "128 and 177; sibling leaf r2-g6-r-note179-sec1-2-two-residues covers sections 1 and 2 only. "
        "Sections 3 and 4 not audited. Extension from rational to bounded-degree algebraic inputs: md section 5, by hand."
    )


@theorem
def clock_gap_bounds_the_turn_radius():
    """Note 131 section 1: a strictly positive gap g gives a permanent fast escape or a turn at
    normalized radius at most 6K/g, via |J_p| <= 6K/R on the ascent."""
    return sorry("Note 131 section 1, read, hand argument; relies on the safety result of note 122.")


@theorem
def spin_slack_and_margins_persist_on_a_zero_speed_departure():
    """Note 132 section 1 (compactness), r2-hypotheses-at-later-crossings S1."""
    return sorry("Note 132 section 1 compactness argument for a one-sided infinite leg; r2 sub-lemma S1.")


@theorem
def transfer_of_note_179_to_note_178_for_equal_inner_masses_on_a_zero_speed_departure():
    """Theorem T of the md. Given FL-eq, spin-slack persistence, and the read joins, for every
    H, D there are C, R0 with X(R) at distance > R^(-C) from every real algebraic six-tuple of
    degree <= D and height <= R^H, at every integer R >= R0 of a zero-speed departure with e_inf > 0
    and equal tail masses. Proof: md section 3. It is the composition of the three sorries above and
    the identities proved in this file."""
    return (
        first_leg_interface_for_equal_inner_masses_with_algebraic_inputs()
        and clock_gap_bounds_the_turn_radius()
        and spin_slack_and_margins_persist_on_a_zero_speed_departure()
    )
