"""Scalar checks for leaf h42-exact-reduced-return (note 184, section 4).

Joins by reading, not checked here (the markdown lists them as J1 to J7; there is no J3):
  - J1: the physical flow is the Hamiltonian flow of H for d(u.dq + rho V.dY) (note 95);
  - J2: the averaging map of note 183 is symplectic and commutes with rotation;
  - J4: L is fixed and nonzero;
  - J5: the return time is smooth and transverse (note 184 section 3);
  - J6: on the band |c| < 1 along each orbit segment of one circuit (note 183 section 2);
  - J7: orbit segments of one circuit stay in the domain of the averaging map (note 184 section 3).
The exactness proof itself is a hand proof in h42-exact-reduced-return.md. chemlean has
no differential forms, so the three textbook facts it uses are named `sorry`: Cartan's
formula for a flow, the lift of a path in the circle, and the homotopy invariance of the
periods of a closed form. Checked below: every piece of algebra the proof uses,
written in components along one tangent vector.
"""

from chemlean import *


@theorem
def rotation_generator_pairs_to_angular_momentum():
    """Rotation about z moves q to z x q. Then u.(z x q) + rho V.(z x Y) = (q x u + rho Y x V)_z."""
    q1, q2, u1, u2, Y1, Y2, V1, V2, rho = (
        unknown(n) for n in ("q1", "q2", "u1", "u2", "Y1", "Y2", "V1", "V2", "rho")
    )
    pair = u1 * (-q2) + u2 * q1 + rho * (V1 * (-Y2) + V2 * Y1)
    spin_z = (q1 * u2 - q2 * u1) + rho * (Y1 * V2 - Y2 * V1)
    return show(pair == spin_z)


@theorem
def outer_weight_is_the_mass_ratio_of_the_jacobi_momenta():
    """The outer momentum mu2 V over the inner mass mu1 is rho = gamma/(K nu) of note 95.

    mu1 = m1 m2/(m1+m2), mu2 = m3 (m1+m2)/(m1+m2+m3), nu = alpha beta,
    gamma = m3/(m1+m2), K = 1+gamma.
    """
    m1, m2, m3 = (unknown(n) for n in ("m1", "m2", "m3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        mu1 = m1 * m2 / (m1 + m2)
        mu2 = m3 * (m1 + m2) / (m1 + m2 + m3)
        nu = (m1 / (m1 + m2)) * (m2 / (m1 + m2))
        gamma = m3 / (m1 + m2)
        K = 1 + gamma
        return show(mu2 / mu1 == gamma / (K * nu))


@theorem
def rotating_a_point_keeps_the_primitive():
    """With c^2 + s^2 = 1, the rotated pair has u'.(d q'/ds) = u2 q1 - u1 q2.

    Scalar form: q' = (c q1 - s q2, s q1 + c q2), the same rotation on u. The
    fixed-angle part, u'.(R dq) = u.dq, is the identity R^T R = 1, which is the
    same c^2 + s^2 = 1 (next theorem).
    """
    q1, q2, u1, u2, c, s = (unknown(n) for n in ("q1", "q2", "u1", "u2", "c", "s"))
    with given(c * c + s * s == 1):
        up1 = c * u1 - s * u2
        up2 = s * u1 + c * u2
        dq1 = -s * q1 - c * q2
        dq2 = c * q1 - s * q2
        along_ds = up1 * dq1 + up2 * dq2
        return show(along_ds == u2 * q1 - u1 * q2)


@theorem
def a_fixed_rotation_keeps_the_primitive():
    """(R u).(R w) = u.w for a rotation R of the plane, so R* alpha = alpha."""
    u1, u2, w1, w2, c, s = (unknown(n) for n in ("u1", "u2", "w1", "w2", "c", "s"))
    with given(c * c + s * s == 1):
        Ru1, Ru2 = c * u1 - s * u2, s * u1 + c * u2
        Rw1, Rw2 = c * w1 - s * w2, s * w1 + c * w2
        return show(Ru1 * Rw1 + Ru2 * Rw2 == u1 * w1 + u2 * w2)


@theorem
def hamiltonian_field_is_null_on_the_energy_level():
    """omega(X_H, w) = -dH(w) for omega = du ^ dq, one degree of freedom per pair.

    X_H = (dH/du, -dH/dq) in (q, u). Two pairs, the second with weight rho:
    omega = du ^ dq + rho dV ^ dY, X_Y = (1/rho) dH/dV, X_V = -(1/rho) dH/dY.
    If w is tangent to {H = E}, the right side is zero. This is why the swept
    cylinder of section 6 of the markdown carries no area.
    """
    Hq, Hu, HY, HV, wq, wu, wY, wV, rho = (
        unknown(n) for n in ("Hq", "Hu", "HY", "HV", "wq", "wu", "wY", "wV", "rho")
    )
    with given(rho > 0):
        Xq, Xu = Hu, -Hq
        XY, XV = HV / rho, -HY / rho
        # omega(X, w) = (du ^ dq)(X, w) + rho (dV ^ dY)(X, w)
        pairing = (Xu * wq - Xq * wu) + rho * (XV * wY - XY * wV)
        dH_w = Hq * wq + Hu * wu + HY * wY + HV * wV
        return show(pairing == -dH_w)


@theorem
def variable_time_chain_rule_leaves_an_exact_term():
    """Components along one tangent vector v of Claim A.

    The pullback by x -> phi^{tau(x)}(x) is A + a_x + beta tau_v, where A + a_x is the
    pullback at fixed time and beta = alpha(X_H) at the end point. W = a(x, tau(x))
    has W_v = a_x + a_s tau_v, and a_s = beta by the fundamental theorem of calculus.
    So the pullback minus alpha (= A) is W_v.
    """
    A, a_x, a_s, beta, tau_v = (unknown(n) for n in ("A", "a_x", "a_s", "beta", "tau_v"))
    with given(a_s == beta):
        pullback = A + a_x + beta * tau_v
        W_v = a_x + a_s * tau_v
        return show(pullback - A == W_v)


@theorem
def rotation_back_subtracts_spin_times_the_lifted_angle():
    """Components along v of Phi*alpha = Phi~*alpha - |l| d(lifted angle).

    Phi(x) = R_{s(x)} Phi~(x) with s = -lift. Its derivative along v is
    R_s (dPhi~ v) + X_J s_v. alpha of the first is (Phi~*alpha)(v) by the fixed
    rotation theorem; alpha of the second is J s_v, and J = |l| on the level.
    """
    P, J, l, lift_v = (unknown(n) for n in ("P", "J", "l", "lift_v"))
    with given(J == l):
        s_v = -lift_v
        phi_pullback = P + J * s_v
        return show(phi_pullback == P - l * lift_v)


@theorem
def spin_leaves_the_axis_only_with_the_outer_orbit():
    """|s x L|^2 = rho^2 (|s|^2 |h|^2 - (s.h)^2) for L = s + rho h.

    So the spin s has a nonzero part perpendicular to L exactly when s and h are
    not parallel, that is |c| < 1 with c = k.m, given s and h nonzero.
    """
    s1, s2, s3, h1, h2, h3, rho = (unknown(n) for n in ("s1", "s2", "s3", "h1", "h2", "h3", "rho"))
    L1, L2, L3 = s1 + rho * h1, s2 + rho * h2, s3 + rho * h3
    x1, x2, x3 = s2 * L3 - s3 * L2, s3 * L1 - s1 * L3, s1 * L2 - s2 * L1
    ss = s1 * s1 + s2 * s2 + s3 * s3
    hh = h1 * h1 + h2 * h2 + h3 * h3
    sh = s1 * h1 + s2 * h2 + s3 * h3
    return show(x1 * x1 + x2 * x2 + x3 * x3 == rho * rho * (ss * hh - sh * sh))


@theorem
def cartan_step():
    """Claim A: Phi~*alpha - alpha = dW on the section, W the action integral along the segment."""
    return (
        hamiltonian_field_is_null_on_the_energy_level()
        and variable_time_chain_rule_leaves_an_exact_term()
        and sorry(
            "Cartan's formula d/ds (phi^s)*alpha = (phi^s)*(i_X d alpha + d(alpha(X))) for a smooth flow; "
            "textbook (L_X = d i_X + i_X d), cited and not re-proved; section 2 of the markdown uses it"
        )
    )


@theorem
def lifted_angle_lands_on_the_slice():
    """The real lift of theta_g along the segment differs from theta_g(Phi~ x) by a multiple of 2 pi."""
    return spin_leaves_the_axis_only_with_the_outer_orbit() and sorry(
        "a continuous path in R/2piZ from 0 has a unique continuous real lift from 0, "
        "here the integral of d theta_g(X_H) along a segment inside {g_perp != 0}; covering spaces, textbook"
    )


@theorem
def reduced_return_is_exact():
    """Phi*theta - theta = d(W - |l| lift) on U: the corrected statement of the leaf."""
    return (
        cartan_step()
        and rotation_generator_pairs_to_angular_momentum()
        and rotating_a_point_keeps_the_primitive()
        and a_fixed_rotation_keeps_the_primitive()
        and rotation_back_subtracts_spin_times_the_lifted_angle()
        and lifted_angle_lands_on_the_slice()
    )


@theorem
def averaged_primitive_gives_the_same_periods():
    """Exactness for alpha implies exactness for the averaged primitive alpha', and back."""
    return reduced_return_is_exact() and sorry(
        "for a closed form c on a domain containing the homotopy from the inclusion of U to Phi, "
        "Phi*c - c is exact; c = Psi*alpha' - alpha is closed because Psi is symplectic (J2)"
    )
