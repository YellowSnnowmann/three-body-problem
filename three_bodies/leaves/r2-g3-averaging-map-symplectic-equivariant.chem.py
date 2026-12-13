"""Scalar checks for leaf r2-g3-averaging-map-symplectic-equivariant (join J2/J7 of h42).

Joins by reading, not checked here (the markdown lists them as K1 to K5):
  - K1: the averaging map of note 183 section 1 is a finite composition of time-one maps of
        Hamiltonian flows of rotation-invariant smooth generators (quoted from note 183);
  - K2: the generators have bounded Hamiltonian vector fields, with the displacement sum
        smaller than the circuit excursion (sizes O(p^6), O(p^7) quoted from note 183);
  - K3: the swept set of orbit segments of one circuit has margin to the edge of V'
        (note 184 section 3, quoted);
  - K4: the rotation group acting is all of SO(3) and V' is invariant under it;
  - K5: the primed return data (section, slice, J5 and J6 of h42) are hypotheses in the primed chart.
chemlean has no differential forms. The textbook facts below are named `sorry`: Cartan's
formula, and smooth dependence plus the escape lemma for flows. Checked: every piece of
algebra the proof uses, in components.
"""

from chemlean import *


@theorem
def rotation_field_is_the_hamiltonian_field_of_angular_momentum():
    """dL(X_chi) = -dchi(xi) for the planar pairs (the z part of L), with weight rho.

    X_chi = (chi_u, -chi_q) on (q, u) and (chi_V / rho, -chi_Y / rho) on (Y, V).
    xi is the rotation field v -> z x v on all four vectors. So L generates rotation.
    """
    q1, q2, u1, u2, Y1, Y2, V1, V2, rho = (
        unknown(n) for n in ("q1", "q2", "u1", "u2", "Y1", "Y2", "V1", "V2", "rho")
    )
    cq1, cq2, cu1, cu2, cY1, cY2, cV1, cV2 = (
        unknown(n) for n in ("cq1", "cq2", "cu1", "cu2", "cY1", "cY2", "cV1", "cV2")
    )
    with given(rho > 0):
        # L_z = q1 u2 - q2 u1 + rho (Y1 V2 - Y2 V1); partial derivatives of L
        Lq1, Lq2, Lu1, Lu2 = u2, -u1, -q2, q1
        LY1, LY2, LV1, LV2 = rho * V2, -rho * V1, -rho * Y2, rho * Y1
        # X_chi components
        Xq1, Xq2, Xu1, Xu2 = cu1, cu2, -cq1, -cq2
        XY1, XY2, XV1, XV2 = cV1 / rho, cV2 / rho, -cY1 / rho, -cY2 / rho
        dL_X = (
            Lq1 * Xq1 + Lq2 * Xq2 + Lu1 * Xu1 + Lu2 * Xu2
            + LY1 * XY1 + LY2 * XY2 + LV1 * XV1 + LV2 * XV2
        )
        # xi: q -> (-q2, q1), same for u, Y, V
        dchi_xi = (
            cq1 * (-q2) + cq2 * q1 + cu1 * (-u2) + cu2 * u1
            + cY1 * (-Y2) + cY2 * Y1 + cV1 * (-V2) + cV2 * V1
        )
        return show(dL_X == -dchi_xi)


@theorem
def an_invariant_generator_conserves_angular_momentum():
    """If dchi(xi) = 0 (chi is rotation invariant) then dL(X_chi) = 0, so L o phi_chi = L."""
    return rotation_field_is_the_hamiltonian_field_of_angular_momentum() and sorry(
        "L o phi^t is constant in t because d/dt L(phi^t x) = dL(X_chi) = -dchi(xi) = 0 at every "
        "point of the orbit; an ODE fact, textbook, shown in section 2 of the markdown"
    )


@theorem
def rotation_leaves_the_angular_momentum_equivariant():
    """L_z is unchanged and (Lx, Ly) turn by the same angle when all vectors turn by R_z.

    Checked for the z part: (R q) x (R u) has the same z part as q x u when c^2 + s^2 = 1.
    """
    q1, q2, u1, u2, c, s = (unknown(n) for n in ("q1", "q2", "u1", "u2", "c", "s"))
    with given(c * c + s * s == 1):
        a1, a2 = c * q1 - s * q2, s * q1 + c * q2
        b1, b2 = c * u1 - s * u2, s * u1 + c * u2
        return show(a1 * b2 - a2 * b1 == q1 * u2 - q2 * u1)


@theorem
def a_vector_fixed_by_two_half_turns_is_zero():
    """kappa = R kappa for R = half turn about z and about x forces kappa = 0.

    Half turn about z: (k1, k2, k3) -> (-k1, -k2, k3). About x: (k1, k2, k3) -> (k1, -k2, -k3).
    """
    k1, k2, k3 = (unknown(n) for n in ("k1", "k2", "k3"))
    with given(k1 == -k1, k2 == -k2, k3 == -k3):
        return show(k1 == 0) and show(k2 == 0) and show(k3 == 0)


@theorem
def composition_pulls_back_by_a_telescoping_sum():
    """Psi = phi_3 o phi_2 o phi_1: the pullback of alpha minus alpha is the sum of stage differences.

    A_k is alpha pulled back through the first k stages, evaluated on one tangent vector.
    The stage differences are d_k = A_k - A_{k-1}; the total is A_3 - A_0.
    """
    A0, A1, A2, A3 = (unknown(n) for n in ("A0", "A1", "A2", "A3"))
    return show((A1 - A0) + (A2 - A1) + (A3 - A2) == A3 - A0)


@theorem
def margin_beats_total_displacement_at_every_stage():
    """If the margin m exceeds d1 + d2 + d3, each stage starts and stays inside the margin.

    Stage j+1 moves a point at most d_{j+1} (speed at most d, time at most 1). The point after
    j stages is within r_j = d1 + ... + d_j of the start. Its orbit stays within r_j + d_{j+1}
    of the start, which is below m. So the orbit stays in V' (the escape lemma then gives
    existence for the whole time one).
    """
    d1, d2, d3, m = (unknown(n) for n in ("d1", "d2", "d3", "m"))
    with given(d1 >= 0, d2 >= 0, d3 >= 0, m > d1 + d2 + d3):
        return show(d1 < m) and show(d1 + d2 < m) and show(d1 + d2 + d3 < m)


@theorem
def two_excursions_of_margin_cover_the_displacement():
    """Margin 2e around the saturated band, segments within e of it: distance to the edge is 2e - e = e.

    If the displacement sum D is below e then D is below the remaining margin.
    """
    e, D, margin_total, segment_excursion = (
        unknown(n) for n in ("e", "D", "margin_total", "segment_excursion")
    )
    with given(e > 0, D < e, margin_total == 2 * e, segment_excursion <= e):
        return show(margin_total - segment_excursion > D)


@theorem
def cartan_for_a_flow_of_a_closed_generator_form():
    """d/dt phi_t* alpha = phi_t*(-eta + d alpha(X)), with i_X omega = -eta.

    One pair, omega = du ^ dq. X = (eta_u, -eta_q) for eta = (eta_q, eta_u). Then
    i_X omega = -eta, and L_X alpha = i_X d alpha + d (i_X alpha) with i_X alpha = u X_q.
    Checked: (i_X omega)(w) = -eta(w) for a vector w = (wq, wu).
    """
    eq, eu, wq, wu = (unknown(n) for n in ("eq", "eu", "wq", "wu"))
    Xq, Xu = eu, -eq
    ix_omega_w = Xu * wq - Xq * wu
    return show(ix_omega_w == -(eq * wq + eu * wu)) and sorry(
        "Cartan's formula L_X = d i_X + i_X d on forms and d/dt phi_t* = phi_t* L_X; textbook "
        "(Arnold ch. 9, not re-read), cited and not re-proved"
    )


@theorem
def time_one_map_of_an_invariant_generator_is_symplectic_and_equivariant_and_exact():
    """phi* omega = omega, R phi = phi R, L o phi = L, and phi* alpha - alpha = dG for a function G."""
    return (
        cartan_for_a_flow_of_a_closed_generator_form()
        and an_invariant_generator_conserves_angular_momentum()
        and margin_beats_total_displacement_at_every_stage()
        and sorry(
            "domain of phi_t: the set of x whose orbit stays in V' for t in [0, 1] is open, and phi_1 "
            "is a diffeomorphism of it onto the set where the backward orbit stays in V'; smooth "
            "dependence on initial data and the escape lemma, textbook ODE"
        )
    )


@theorem
def averaging_map_gives_the_same_exactness_in_the_primed_chart():
    """The conclusion of the leaf: h42's theorem holds for alpha', H' = H o Psi^-1, L' = L o Psi^-1."""
    return (
        time_one_map_of_an_invariant_generator_is_symplectic_and_equivariant_and_exact()
        and composition_pulls_back_by_a_telescoping_sum()
        and rotation_leaves_the_angular_momentum_equivariant()
        and a_vector_fixed_by_two_half_turns_is_zero()
        and two_excursions_of_margin_cover_the_displacement()
    )
