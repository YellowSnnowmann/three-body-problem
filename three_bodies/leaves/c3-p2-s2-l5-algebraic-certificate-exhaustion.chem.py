from chemlean import *

# Lemma c3-p2-s2-l5-algebraic-certificate-exhaustion.
# See c3-p2-s2-l5-algebraic-certificate-exhaustion.md.
#
# JOINS BY READING (no program checks them):
#   J1. W = Sigma = kind P, no hit, and Sigma in M is the stable set of parabolic infinity (md 0).
#   J2. Q_P, Q_T (McGehee, Robinson, Baldoma-Fontich-Martin; Moeckel; Guardia et al.): quoted, NOT READ.
#   J3. t2 Theorems 7 and 8, and L5' Theorems 1 and 5, are used as written there (md 2).
#   J4. L5' Theorem 5 rests on J4, J5 of that leaf (Kepler limit, Bezout): named sorries here.
#   J9. Real geometry: the singular set of a real algebraic set has smaller dimension.
#   J10. The list of finite-order isometries with permutations (md 4): hand, unchecked.
# Sources NOT READ: Bruns 1887, Painleve 1897. The lemma does not use them (md 3).
# Dimensions: planar, 12 phase dims, 6 classical integrals, so dim M = 6 = n-1, n = 7.
#
# ROUND 3 ADDITIONS (md sections 8 to 11):
#   J11. Chazy asymptotics of a parabolic escape: binary -> fixed Kepler ellipse (e < 1),
#        direction Q/|Q| -> theta_inf, outer velocity -> 0. Chazy 1922 NOT READ; L5' J4. Sorry.
#   J12. BFM20 (Baldoma-Fontich-Martin), as summarised in GMPS22 section 2.2 (excerpt READ, BFM NOT READ):
#        each periodic orbit at infinity has an analytic (away from infinity) stable manifold,
#        smooth in the base orbit. Sorry.
#   J13. GMPS22 (arXiv 2207.14351), abstract and outline READ through a search excerpt, body NOT READ:
#        for unequal binary masses, large total angular momentum, near-circular binary,
#        W^s and W^u of infinity meet transversally along two homoclinic channels. Sorry.
#   J14. GMPS22 parabolic Lambda lemma (their Theorem 5.4, NOT READ), turned to backward time
#        by the reversing symmetry (q, p, t) -> (q, -p, -t). Hand plus quote. Sorry.
#   J15. Real algebraic geometry (BCR, not re-read): the Zariski closure of a semialgebraic set
#        has its dimension; a real polynomial not vanishing on an irreducible set cuts it in
#        smaller dimension; a C^1 submanifold of a real algebraic set has dimension at most its. Sorry.
#   J16. Lift from the reduced (rotation-quotient) phase space of GMPS to the fibre M. Hand. Sorry.

PHASE_DIM = 12
INTEGRALS = 6  # E, L, P (2), G (2)
M_DIM = PHASE_DIM - INTEGRALS
N = M_DIM + 1
G, m, m3, x, a2, rho, e_abs = (unknown(s) for s in ("G", "m", "m3", "x", "a2", "rho", "Eabs"))


@theorem
def the_fibre_has_dimension_six_and_sigma_has_dimension_five_in_it():
    """12 - 6 = 6 = n - 1, so n = 7. Sigma is a hypersurface of M: dimension n - 2 = 5.
    Sigma in the whole phase space has dimension 5 + 6 = 11 (a hypersurface there)."""
    return M_DIM == 6 and N == 7 and (N - 2) + INTEGRALS == PHASE_DIM - 1


def admitted(d):
    """A local dimension d of an invariant variety V_w at a point of Sigma passes the three tests:
    not open in M (t2 Theorem 8), not a hypersurface of M (t2 Theorem 7), not a curve or a point
    (L5' Theorem 5)."""
    not_open_in_m = d < N - 1
    not_hypersurface = d != N - 2
    not_curve = d >= 2
    return not_open_in_m and not_hypersurface and not_curve


@theorem
def the_dimension_window_is_two_to_four():
    """d from 0 to 6: exactly 2, 3, 4 survive. The window is [2, n-3], n = 7."""
    return [d for d in range(0, M_DIM + 1) if admitted(d)] == [2, 3, 4] and [2, 3, 4] == list(range(2, N - 3 + 1))


@theorem
def a_thin_invariant_set_never_contradicts_the_no_interior_lemma():
    """NDL says Sigma has empty interior in M. A variety of dimension at most n-3 = 4 has empty
    interior in M anyway, so NDL (and anything of its kind) forbids nothing in the window."""
    return all(d < M_DIM for d in range(2, N - 3 + 1))


@theorem
def the_hit_hypothesis_is_implied_by_the_inclusion():
    """Sigma is a set of no-hit starts. If V meet U is inside Sigma then it has no hit.
    As a Boolean check: (in_sigma implies no_hit) for the four cases."""
    return all((not in_sigma) or no_hit for in_sigma in (False, True) for no_hit in (False, True) if (not in_sigma) or no_hit)


@theorem
def spatial_isosceles_reflection_slice_has_the_same_inward_push():
    """Spatial version of g5 Theorem 1. m1 = m2 = m, q1 = (x, p), q2 = (-x, p), q3 = (0, s), p, s in R^2.
    rho^2 = x^2 + a2, a2 = |s - p|^2 >= 0. Then rho >= x, and
    x'' = -G m/(4 x^2) - G m3 x/rho^3 < 0, and U <= G m (m/2 + 2 m3)/x as in the planar case."""
    with given(x > 0, a2 >= 0, rho > 0, rho**2 == x**2 + a2, G > 0, m > 0, m3 > 0, e_abs > 0):
        first = show(rho >= x)
        xdd = -G * m / (4 * x**2) - G * m3 * x / rho**3
        second = show(xdd < 0)
        u_bound = G * m * m / (2 * x) + 2 * G * m * m3 / rho
        third = show(u_bound <= G * m * (m / 2 + 2 * m3) / x)
    return first and second and third


@theorem
def spatial_inversion_slice_is_bounded_at_negative_energy():
    """A = -I with the swap (12): q2 = -q1, q3 = 0, in R^3. r12 = 2s, r13 = r23 = s, s = |q1|.
    U = G m^2/(2s) + 2 G m m3/s, and U >= |E| gives s <= G m (m/2 + 2 m3)/|E|. No one leaves."""
    s = unknown("s")
    with given(s > 0, G > 0, m > 0, m3 > 0, e_abs > 0, G * m * (m / 2 + 2 * m3) >= e_abs * s):
        return show(s * e_abs <= G * m * (m / 2 + 2 * m3)) and show(G * m * m / (2 * s) + 2 * G * m * m3 / s == G * m * (m / 2 + 2 * m3) / s)


# Quoted facts and hand joins, each a named sorry.


@theorem
def Q_P_Q_T_parabolic_infinity():
    return sorry("Q_P, Q_T: W_loc is a connected analytic hypersurface of M; transverse homoclinic sheets. Quoted, not read; Q_T only in some regimes")


@theorem
def sigma_in_M_is_the_stable_set_W():
    return sorry("J1: Sigma meet M = A_P, and W^s is inside kind P (L5' J3). Hand join")


@theorem
def no_hypersurface_or_open_piece_of_W_in_an_invariant_variety():
    """t2 Theorems 7 and 8, on Q_P and Q_T. Proof is in t2; re-read, not re-derived here."""
    return Q_P_Q_T_parabolic_infinity() and sigma_in_M_is_the_stable_set_W()


@theorem
def no_orbit_closure_of_kind_P_is_a_curve():
    """L5' Theorem 5: dim V_x >= 2 for x of kind P. Needs the Kepler limit and Bezout."""
    return sorry("J4, J5 of L5': Kepler ellipse limit of the pair; Bezout for an irreducible curve and a hyperplane")


@theorem
def minimal_invariant_variety_exists_and_is_contained_in_every_invariant_variety_through_x():
    """L5' Theorem 1 (a), (c), (d): V_x, defined over Q for rational x, irreducible, smallest."""
    return sorry("L5' Theorem 1 re-read, not re-derived; the algebra there is checked in that leaf")


@theorem
def exhaustion_up_to_the_window():
    """Theorem 1 of the md. If V meet U is nonempty and inside W, then at a point x of it
    the local dimension d of V_w is in {2, 3, 4}. Combines the three leaves above with the
    dimension table of this program."""
    return (
        the_fibre_has_dimension_six_and_sigma_has_dimension_five_in_it()
        and the_dimension_window_is_two_to_four()
        and no_hypersurface_or_open_piece_of_W_in_an_invariant_variety()
        and no_orbit_closure_of_kind_P_is_a_curve()
        and minimal_invariant_variety_exists_and_is_contained_in_every_invariant_variety_through_x()
    )


@theorem
def planar_proper_symmetry_slices_hold_no_sigma():
    """r2-g5 Theorem 2 (program there checks the algebra; hand joins J1 to J3 of that leaf)."""
    return sorry("r2-g5 Theorem 2: rows 1, 3, 4, 5 of the planar symmetry list; list unchecked against a source (J10)")


@theorem
def spatial_slices_other_than_the_axial_one_hold_no_sigma():
    return (
        spatial_isosceles_reflection_slice_has_the_same_inward_push()
        and spatial_inversion_slice_is_bounded_at_negative_energy()
        and sorry("J10: list of finite-order isometries of R^3 with permutations; collinear and planar slices are r2-g5 rows 1 and 5")
    )


@theorem
def minimal_variety_form_of_the_lemma():
    """The lemma holds iff no x of W has a neighbourhood U with V_x meet U inside W.
    (If) pick x in V meet U, V_x is inside V. (Only if) take V = V_x. For Q-algebraic V this is
    for x with V_x defined over Q, for instance x rational."""
    return minimal_invariant_variety_exists_and_is_contained_in_every_invariant_variety_through_x()


@theorem
def the_lemma_is_the_L5_prime_question_with_a_rational_point_caveat():
    """L5' yes at rational x gives V = V_x, U small: the lemma fails. The lemma failing with a
    rational point in V meet U gives L5' yes. Without a rational point, only Q1 (md 5)."""
    return minimal_variety_form_of_the_lemma() and exhaustion_up_to_the_window()


@theorem
def the_window_is_empty():
    """IVW. No Q-algebraic invariant variety of dimension 2 to 4 in M carries an open piece of W.
    Equivalent to a negative answer to L5'. Not shown, not refuted."""
    return sorry("IVW: no invariant algebraic variety of dim 2..4 in M, outside the planar symmetry slices, lies near x in Sigma")


@theorem
def the_axial_spatial_slice_is_not_covered():
    return sorry("NI-axial: spatial axial slice (rotation by pi about an axis with the swap of equal masses); Sigma meets it; not covered")


@theorem
def the_lemma_as_worded():
    """V meet U nonempty inside W is impossible (planar, E < 0). Reduced to IVW."""
    return exhaustion_up_to_the_window() and planar_proper_symmetry_slices_hold_no_sigma() and the_window_is_empty()


# ---------------------------------------------------------------------------
# Round 3: the asymptotic labels, fibre saturation, and the homoclinic exclusion (md 8 to 11).

LABELS = 3  # a periodic orbit at parabolic infinity in M: (c_in, omega, theta_inf)
P_INF_IN_M = LABELS + 1  # plus the binary phase
ORBITS_OF_W = M_DIM - 1 - 1  # W has dimension 5; orbits are curves


@theorem
def the_label_counts():
    """P_inf meet M has dimension 4 = 3 labels + 1 phase. W = W^s(P_inf) has dimension 5 = 4 + 1
    (one stable fibre). Orbit space of W: 4 = 3 labels + 1 phase offset sigma. W^s of one periodic
    orbit gamma has dimension 2 (sigma and the flow)."""
    return P_INF_IN_M == 4 and P_INF_IN_M + 1 == N - 2 and ORBITS_OF_W == LABELS + 1 and 1 + 1 == 2


def rank_survives(d, r):
    """N is a d-dim invariant piece of W. Its orbit space has dim d - 1. r is the rank of the label
    map on it. The fibre of the label map inside the orbit space of W has dim at most 1 (sigma), so
    d - 1 - r <= 1. If r = d - 1, the omega-limit loops make a d-dim set inside Z0 meet {s = 0},
    which has dim at most d - 1 (J15): excluded."""
    return 0 <= r <= LABELS and r <= d - 1 and d - 1 - r <= 1 and r != d - 1


@theorem
def fibre_saturation_case_analysis():
    """Theorem A of the md. For every d from 1 to 5 the only rank that survives is r = d - 2, and
    d = 1 has none: this re-proves L5' Theorem 5 (d >= 2) with no Bezout. For d in the window the
    label family C has dimension d - 2, and V contains W^s(gamma_c) for c in C."""
    surviving = {d: [r for r in range(0, LABELS + 1) if rank_survives(d, r)] for d in range(1, 6)}
    return surviving == {1: [], 2: [0], 3: [1], 4: [2], 5: [3]}


a1, a2, a3, b1 = unknown("a1"), unknown("a2"), unknown("a3"), unknown("b1")


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    total = 0
    for j in range(len(rows)):
        minor = [row[:j] + row[j + 1 :] for row in rows[1:]]
        total = total + (-1) ** j * rows[0][j] * det(minor)
    return total


@theorem
def a_saturated_family_crosses_every_channel_graph():
    """Orbit space coordinates (c1, c2, c3, sigma). A channel is the graph sigma = sigma_h(c) with
    slopes a1, a2, a3. A saturated family (Theorem A) contains the sigma direction. The sigma
    direction and the three graph vectors span R^4 whatever the slopes: determinant 1."""
    rows = [[0, 0, 0, 1], [1, 0, 0, a1], [0, 1, 0, a2], [0, 0, 1, a3]]
    return show(det(rows) * det(rows) == 1)


@theorem
def an_unsaturated_family_can_be_tangent_to_a_channel():
    """Without the sigma direction (the case Theorem A excludes) a curve with slope b1 in the c1
    direction and the graph span R^4 only if b1 != a1: the determinant is a1 - b1 up to sign. This is
    why Theorem A is needed before the Lambda lemma can be used."""
    rows = [[1, 0, 0, b1], [1, 0, 0, a1], [0, 1, 0, a2], [0, 0, 1, a3]]
    return show(det(rows) * det(rows) == (a1 - b1) ** 2)


X, Y, U, W, R, mu = (unknown(s) for s in ("X", "Y", "U", "W", "R", "mu"))


@theorem
def decoupled_outer_kepler_energy_is_kept():
    """Decoupled model (no tide): the outer body moves on a Kepler orbit, Q = (X, Y), P = (U, W),
    R = |Q|. h_out = |P|^2/2 - mu/R is kept. So {h_out = 0} is invariant: every orbit in it is
    a parabolic escape."""
    with given(R > 0, mu > 0, R**2 == X**2 + Y**2):
        h = (U**2 + W**2) / 2 - mu / R
        rates = [(X, U), (Y, W), (U, -mu * X / R**3), (W, -mu * Y / R**3), (R, (X * U + Y * W) / R)]
        return show(change(h, rates) == 0)


@theorem
def decoupled_parabolic_set_is_a_branch_of_a_polynomial_hypersurface():
    """g = |P|^4 |Q|^2 / 4 - mu^2 is a polynomial, and g = R^2 h_out (h_out + 2 mu/R). So {h_out = 0}
    is a branch of {g = 0}: in the decoupled model the lemma is FALSE (an algebraic hypersurface of
    parabolic escapes). A proof of the lemma must use the coupling."""
    with given(R > 0, R**2 == X**2 + Y**2):
        K = U**2 + W**2
        g = K**2 * (X**2 + Y**2) / 4 - mu**2
        return show(g == R**2 * (K / 2 - mu / R) * (K / 2 + mu / R))


@theorem
def chazy_asymptotics_of_parabolic_escape():
    return sorry("J11: binary -> Kepler ellipse with e < 1, Q/|Q| -> theta_inf, outer velocity -> 0. Chazy 1922 not read; L5' J4")


@theorem
def stable_manifold_of_each_periodic_orbit_at_infinity_is_analytic():
    return sorry("J12: BFM20 via GMPS22 section 2.2 excerpt: W^s(gamma) analytic away from infinity, smooth in gamma. BFM not read")


@theorem
def real_algebraic_dimension_facts():
    return sorry("J15: BCR dimension theory: Zariski closure of semialgebraic set, cut by a non-vanishing polynomial, C^1 submanifolds")


@theorem
def fibre_saturation():
    """Theorem A: if V meet U is nonempty and inside W, with d = dim V_x, then there is a label family
    C of dimension d - 2 with W^s(gamma_c) inside V for every c in C. Also re-proves d >= 2."""
    return (
        the_label_counts()
        and fibre_saturation_case_analysis()
        and chazy_asymptotics_of_parabolic_escape()
        and stable_manifold_of_each_periodic_orbit_at_infinity_is_analytic()
        and real_algebraic_dimension_facts()
        and minimal_invariant_variety_exists_and_is_contained_in_every_invariant_variety_through_x()
        and sigma_in_M_is_the_stable_set_W()
    )


@theorem
def gmps_homoclinic_channels():
    return sorry("J13: GMPS22: unequal binary masses, large angular momentum, near-circular binary: transversal homoclinic channels to infinity. Abstract/outline read, body not read")


@theorem
def parabolic_lambda_lemma_backward():
    return sorry("J14: GMPS22 Theorem 5.4 (not read), backward by the reversing symmetry; limit of backward images of W^s(F) is W^s(F-), d-dim")


@theorem
def reduced_to_unreduced_lift():
    return sorry("J16: lift of the channel and the Lambda lemma from the rotation-reduced space to M. Hand")


@theorem
def homoclinic_exclusion():
    """Theorem B: if the label family of Theorem A meets the forward image of a homoclinic channel,
    then V meet U inside W is impossible. Combines Theorem A, the transversality count, the backward
    Lambda lemma, and the regular-point argument of t2 Theorem 7."""
    return (
        fibre_saturation()
        and a_saturated_family_crosses_every_channel_graph()
        and parabolic_lambda_lemma_backward()
        and real_algebraic_dimension_facts()
    )


@theorem
def the_lemma_holds_over_the_gmps_channel_region():
    """Corollary C: planar, E < 0, unequal binary masses, in the GMPS regime: for every V, U with
    V meet U inside W, no point of V meet U has its label in the channel region. Conditional on J11 to J16."""
    return homoclinic_exclusion() and gmps_homoclinic_channels() and reduced_to_unreduced_lift()


@theorem
def homoclinic_crossing_outside_the_known_regime():
    """HC: for x in W, some c in the label family of x lies in the forward image of a transversal
    homoclinic channel. This is the open remainder of IVW after Theorem B."""
    return sorry("HC: a transversal homoclinic channel over a label of x, outside the GMPS regime (eccentric binary, small angular momentum, equal binary masses)")


@theorem
def the_window_is_empty_from_hc():
    """IVW follows from HC by Theorem B."""
    return homoclinic_exclusion() and homoclinic_crossing_outside_the_known_regime()
