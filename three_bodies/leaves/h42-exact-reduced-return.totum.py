"""Scalar checks for leaf h42-exact-reduced-return (note 184, section 4).

Joins by reading, not checked here (the markdown lists them as J1 to J7; there is no J3):
  - J1: the physical flow is the Hamiltonian flow of H for d(u.dq + rho V.dY) (note 95);
  - J2: the averaging map of note 183 is symplectic and commutes with rotation;
  - J4: L is fixed and nonzero;
  - J5: the return time is smooth and transverse (note 184 section 3);
  - J6: on the band |c| < 1 along each orbit segment of one circuit (note 183 section 2);
  - J7: orbit segments of one circuit stay in the domain of the averaging map (note 184 section 3).
And, since 2026-12-17, the reading of the three textbook facts, now checked (markdown section 9):
  - K1: ((phi^s)*alpha)(v) at x is alpha at phi^s(x) applied to w = D phi^s(x) v, that is
    u.wq + rho V.wY there. Its rate in s comes from Hamilton's equations (J1) for the point and
    from the variational equation w' = DX(phi^s x) w for w (the flow is smooth, so its mixed
    partials commute), whose q and Y parts are D(H_u) w and D(H_V) w / rho;
  - K2: (phi^s)*(i_X d alpha + d(alpha(X))) applied to v is i_X d alpha + d(alpha(X)) at
    phi^s(x) applied to w; i_X d alpha (w) = d alpha(X, w) with d alpha = du ^ dq + rho dV ^ dY,
    and d(alpha(X))(w) is the change of alpha(X) = u.H_u + V.H_V when the point moves at w;
  - L1: in a fixed frame of the plane across n = l/|l| (n is kept, as L = l is kept: J4),
    theta_g(y) is the angle a, mod 2 pi, with g_perp(y) = |g_perp(y)| (cos a, sin a); gx and gz
    are the parts of g_perp at phi^r x in that frame;
  - L2: along the segment, 0 <= r <= tau(x), (gx, gz) is C^1 in r and stays off 0 (J6);
  - L3: f = d theta_g(X_H) is the rate (gx gz' - gz gx')/(gx^2 + gz^2) of the angle of the point,
    so the angle with that rate and 0 at r = 0 is r -> integral_0^r f, which is psi^(x) at
    r = tau(x);
  - L4: x is on N, so theta_g(x) = 0 and (gx, gz) = (e, 0) = e (cos 0, sin 0) at r = 0;
  - H1: h_r(x) = R_{-psi^_r(x)} phi^{r tau(x)}(x) (markdown section 5) is smooth in (r, x),
    h_0 = id, h_1 = Phi, and it stays in the domain V of Psi for 0 <= r <= 1 (J7);
  - H2: along r the point h_r(x) moves at a = dh_r/dr and w = D h_r v at b; along v the point
    moves at w and a at the same b (mixed partials commute); the parts of c change at S a and
    S w (the chain rule), S_ij = d_j c_i; c is closed exactly when S is symmetric;
  - H3: so d/dr ((h_r)*c)(v) = d_v K_r, K_r = c(dh_r/dr) at h_r(x), and over 0 <= r <= 1 (the
    fundamental theorem of calculus; all is smooth on [0, 1] x U, so d_v passes under the
    integral) Phi*c - c = dK with K the integral of K_r;
  - H4: for constant vectors v, w of R^12, d beta(v, w) = v[beta(w)] - w[beta(v)]; for
    beta = Psi*alpha' the parts of DPsi w change along v at D^2 Psi(v, w), which is symmetric
    in v and w; J2 says omega'(DPsi v, DPsi w) = omega(v, w);
  - H5: Phi*(Psi*alpha') - Psi*alpha' = (Phi*alpha - alpha) + (Phi*c - c) = d(F + K), and back.
The exactness proof itself is a hand proof in h42-exact-reduced-return.md. totum has
no differential forms, so the three textbook facts it uses are written in components and
checked: Cartan's formula for the flow of H and the primitive alpha (K1, K2), the lift of a
path in the circle (`lift_angle`, L1 to L4), and the homotopy invariance of the periods of a
closed form (H1 to H5). Checked below: every piece of algebra the proof uses,
written in components along one tangent vector.
"""

from totum import *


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


def _three(name):
    """Three unknowns: the parts of one vector of R^3."""
    return [unknown(f"{name}{i}") for i in (1, 2, 3)]


@theorem
def cartan_formula_for_the_primitive_along_a_hamiltonian_flow():
    """d/ds (phi^s)*alpha = (phi^s)*(i_X d alpha + d(alpha(X))), applied to one vector (K1, K2).

    Cartan's formula in the case that section 2 of the markdown uses: alpha = u.dq + rho V.dY on
    R^12 and X = X_H, so q' = H_u, u' = -H_q, Y' = H_V / rho, V' = -H_Y / rho. The vector
    w = (wq, wu, wY, wV) is carried by the flow: its q and Y parts move at A = D(H_u) w and
    B / rho = D(H_V) w / rho. The rate of alpha(w) = u.wq + rho V.wY is then
    d alpha(X, w) + d(alpha(X))(w), where alpha(X) = u.H_u + V.H_V changes along w as u at wu,
    H_u at A, V at wV and H_V at B. Every part is a free unknown, so this holds for every H,
    point, vector and rho > 0, at every s; in the primed chart of section 5 too, as alpha' and
    omega' have the same form.
    """
    rho = unknown("rho")
    u, V = _three("u"), _three("V")
    wq, wu, wY, wV = _three("wq"), _three("wu"), _three("wY"), _three("wV")
    Hq, Hu, HY, HV = _three("Hq"), _three("Hu"), _three("HY"), _three("HV")
    A, B = _three("A"), _three("B")
    with given(rho > 0):
        Xq, Xu = Hu, [-h for h in Hq]
        XY, XV = [h / rho for h in HV], [-h / rho for h in HY]
        alpha_w = sum(u[i] * wq[i] for i in range(3)) + rho * sum(V[i] * wY[i] for i in range(3))
        flow = [(u[i], Xu[i]) for i in range(3)] + [(wq[i], A[i]) for i in range(3)]
        flow += [(V[i], XV[i]) for i in range(3)] + [(wY[i], B[i] / rho) for i in range(3)]
        i_x_d_alpha = sum(Xu[i] * wq[i] - Xq[i] * wu[i] for i in range(3)) + rho * sum(
            XV[i] * wY[i] - XY[i] * wV[i] for i in range(3)
        )
        alpha_x = sum(u[i] * Hu[i] + V[i] * HV[i] for i in range(3))
        along_w = [(u[i], wu[i]) for i in range(3)] + [(Hu[i], A[i]) for i in range(3)]
        along_w += [(V[i], wV[i]) for i in range(3)] + [(HV[i], B[i]) for i in range(3)]
        return show(change(alpha_w, flow) == i_x_d_alpha + change(alpha_x, along_w))


@theorem
def cartan_step():
    """Claim A: Phi~*alpha - alpha = dW on the section, W the action integral along the segment.

    Cartan's formula is the theorem above (since 2026-12-17; K1 and K2). The rest of Claim A is
    the hand proof of section 2 of the markdown.
    """
    return (
        hamiltonian_field_is_null_on_the_energy_level()
        and variable_time_chain_rule_leaves_an_exact_term()
        and cartan_formula_for_the_primitive_along_a_hamiltonian_flow()
    )


_gx, _gz = unknown("gx"), unknown("gz")  # the part of g across n, in a fixed frame (L1)
_vx, _vz = unknown("vx"), unknown("vz")  # their rates along the orbit: any number at each moment
_turn = angle("turn")  # the angle that turns at the rate f of section 3 (L3)
_along = [(_gx, _vx), (_gz, _vz)]


@theorem
def the_turning_angle_is_a_lift():
    """A point (gx, gz) that moves at any rate and stays off 0 has an angle that does not jump.

    The angle turns at (gx vz - gz vx) / (gx^2 + gz^2), and a match gx = e cos(turn),
    gz = e sin(turn) at the start lasts (`lift_angle`, totum's ADR 49).
    """
    return lift_angle(_gx, _gz, _along, _turn, throughout=[_gx**2 + _gz**2 > 0])


@theorem
def a_start_on_the_slice_stays_matched():
    """With e = |(gx, gz)|, the match gx = e cos(turn), gz = e sin(turn) at the start lasts."""
    with given(_gx**2 + _gz**2 > 0):
        e = sqrt(_gx**2 + _gz**2)
        lifted = [*_along, (_turn, (_gx * _vz - _gz * _vx) / (_gx**2 + _gz**2))]
        return joined(
            [the_turning_angle_is_a_lift],
            lifted,
            start=[_gx == e * cos(_turn), _gz == e * sin(_turn)],
            always=[_gx == e * cos(_turn), _gz == e * sin(_turn), e > 0],
            throughout=[_gx**2 + _gz**2 > 0],
        )


@theorem
def lifted_angle_lands_on_the_slice():
    """The real lift of theta_g on the segment differs from theta_g(Phi~ x) by a multiple of 2 pi.

    Claim C of section 3, shown since 2026-12-17 with `lift_angle`, read with L1 to L4: the
    angle that turns at f and is 0 at r = 0 is psi^ at r = tau, and there g_perp at Phi~ x is
    e (cos psi^, sin psi^), so psi^ is theta_g(Phi~ x) mod 2 pi. That the lift is unique is not
    used.
    """
    return spin_leaves_the_axis_only_with_the_outer_orbit() and a_start_on_the_slice_stays_matched()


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
def the_difference_of_the_two_primitives_is_closed():
    """c = Psi*alpha' - alpha is closed, because Psi is symplectic (J2, H4).

    v and w are two constant vectors of R^12, by their q, u, Y, V parts. P = DPsi v and
    Q = DPsi w, by their q', u', Y', V' parts, and M = D^2 Psi (v, w), the same both ways. up and
    Vp are u' and V' at Psi(x). Then d(Psi*alpha')(v, w) = omega'(P, Q) and
    d alpha(v, w) = omega(v, w), with omega' = du' ^ dq' + rho dV' ^ dY' and
    omega = du ^ dq + rho dV ^ dY. J2 says omega'(P, Q) = omega(v, w); so dc(v, w) = 0.
    """
    rho = unknown("rho")
    vq, vu, vY, vV = _three("vq"), _three("vu"), _three("vY"), _three("vV")
    wq, wu, wY, wV = _three("wq"), _three("wu"), _three("wY"), _three("wV")
    Pq, Pu, PY, PV = _three("Pq"), _three("Pu"), _three("PY"), _three("PV")
    Qq, Qu, QY, QV = _three("Qq"), _three("Qu"), _three("QY"), _three("QV")
    Mq, MY = _three("Mq"), _three("MY")
    up, Vp, u, V = _three("up"), _three("Vp"), _three("u"), _three("V")
    with given(rho > 0):
        pulled_w = sum(up[i] * Qq[i] + rho * Vp[i] * QY[i] for i in range(3))
        pulled_v = sum(up[i] * Pq[i] + rho * Vp[i] * PY[i] for i in range(3))
        along_v = [(up[i], Pu[i]) for i in range(3)] + [(Vp[i], PV[i]) for i in range(3)]
        along_v += [(Qq[i], Mq[i]) for i in range(3)] + [(QY[i], MY[i]) for i in range(3)]
        along_w = [(up[i], Qu[i]) for i in range(3)] + [(Vp[i], QV[i]) for i in range(3)]
        along_w += [(Pq[i], Mq[i]) for i in range(3)] + [(PY[i], MY[i]) for i in range(3)]
        d_pulled = change(pulled_w, along_v) - change(pulled_v, along_w)
        omega_pq = sum(Pu[i] * Qq[i] - Qu[i] * Pq[i] for i in range(3)) + rho * sum(
            PV[i] * QY[i] - QV[i] * PY[i] for i in range(3)
        )
        alpha_w = sum(u[i] * wq[i] + rho * V[i] * wY[i] for i in range(3))
        alpha_v = sum(u[i] * vq[i] + rho * V[i] * vY[i] for i in range(3))
        u_v = [(u[i], vu[i]) for i in range(3)] + [(V[i], vV[i]) for i in range(3)]
        u_w = [(u[i], wu[i]) for i in range(3)] + [(V[i], wV[i]) for i in range(3)]
        d_alpha = change(alpha_w, u_v) - change(alpha_v, u_w)
        omega_vw = sum(vu[i] * wq[i] - wu[i] * vq[i] for i in range(3)) + rho * sum(
            vV[i] * wY[i] - wV[i] * vY[i] for i in range(3)
        )
        pulls_back = show(d_pulled == omega_pq) and show(d_alpha == omega_vw)
        with given(omega_pq == omega_vw):
            return pulls_back and show(d_pulled - d_alpha == 0)


@theorem
def a_closed_form_changes_along_a_homotopy_by_a_differential():
    """d/dr ((h_r)*c)(v) = d_v (c(dh_r/dr) at h_r), for a closed one-form c on R^12 (H2).

    c are the parts of c at the point h_r(x), a its speed in r, w = D h_r v, and b the rate of w
    in r, which is also the change of a along v. S_ij = d_j c_i is symmetric as c is closed.
    """
    n = 12
    c, a = [unknown(f"c{i}") for i in range(n)], [unknown(f"a{i}") for i in range(n)]
    w, b = [unknown(f"w{i}") for i in range(n)], [unknown(f"b{i}") for i in range(n)]
    named = {(i, j): unknown(f"S{i}_{j}") for i in range(n) for j in range(i, n)}
    S = [[named[min(i, j), max(i, j)] for j in range(n)] for i in range(n)]
    in_r = [(c[i], sum(S[i][j] * a[j] for j in range(n))) for i in range(n)]
    in_r += [(w[i], b[i]) for i in range(n)]
    in_v = [(c[i], sum(S[i][j] * w[j] for j in range(n))) for i in range(n)]
    in_v += [(a[i], b[i]) for i in range(n)]
    c_w, c_a = sum(c[i] * w[i] for i in range(n)), sum(c[i] * a[i] for i in range(n))
    return show(change(c_w, in_r) == change(c_a, in_v))


@theorem
def averaged_primitive_gives_the_same_periods():
    """Exactness for alpha implies exactness for the averaged primitive alpha', and back.

    Section 5, second way, shown since 2026-12-17 in components (H1 to H5 of the module
    docstring): c = Psi*alpha' - alpha is closed, and along the homotopy h_r from the inclusion of
    U to Phi, Phi*c - c = dK with K = integral over 0 <= r <= 1 of c(dh_r/dr) at h_r.
    """
    return (
        reduced_return_is_exact()
        and the_difference_of_the_two_primitives_is_closed()
        and a_closed_form_changes_along_a_homotopy_by_a_differential()
    )
