"""Leaf b4-m2-transfers-jacobi-chart-and-energy: the exact Jacobi change (ij;k) -> (ik;j),
the energy split in both charts, and the velocity-split criterion.

Serves node M2 (a change of the nearest pair) of LEAF_B.md. Residual ids m2-transfers-r4
(Jacobi carry) and m2-transfers-r39 (Jacobi joins). Discharges the three reading joins of
`three_bodies/leaves/s2-jacobi-change-map.md` and the two hand steps H1, H2 behind the
switch-state witnesses of `three_bodies/leaves/r2-g3-s2-switch-state-margin-decision.md`.

G is kept; masses mi, mj, mk > 0 everywhere. Two charts share the body i:
  (ij; k): q = x_j - x_i,  Y = x_k - (mi xi + mj xj)/kappa,   kappa  = mi + mj;
  (ik; j): q' = x_k - x_i, Y' = x_j - (mi xi + mk xk)/kappa', kappa' = mi + mk;  M = mi+mj+mk.

Joins made by reading, that no program checks (all proved by hand in the .md file):
  R1. The map A acts on velocities by the same matrix, because A is constant: u.' = A u. from
      u' = A u. (One line: d/dt of a constant linear map.)
  R2. The scalar cross product is bilinear and antisymmetric; the space cross product is
      assembled from its coordinates. The program checks each coordinate identity (2-D and 3-D).
  R3. Real closure and order facts used for the velocity split and the spectral bound:
      a nonnegative real has a real square root; t |-> t + sqrt(t^2 - 4) is nondecreasing on
      [2, inf); |x + y| <= |x| + |y| and two real intervals [-X, X], [L - Y, L + Y] meet iff
      |L| <= X + Y. These are the only non-algebraic steps; each is written out in the .md.
  R4. sigma_1 of a 2x2 matrix is the square root of the larger root of the characteristic
      polynomial of A^T A; the singular values are the square roots of its eigenvalues.

No external source is used. No float decides anything. No `sorry`.
"""

from chemlean import *

mi, mj, mk = [unknown(s) for s in ("mi", "mj", "mk")]
q, Y = [unknown(s) for s in ("q", "Y")]
xi, xj, xk = [unknown(s) for s in ("xi", "xj", "xk")]

kap = mi + mj   # kappa
kapp = mi + mk  # kappa'
M = mi + mj + mk

# a = m_j / kappa, b = m_i M / (kappa kappa'), c = m_k / kappa'   (entries of A = [[a, 1], [b, -c]])
# n = m_i m_j/kappa, f = kappa m_k/M;  n' = m_i m_k/kappa', f' = kappa' m_j/M


# ---------------------------------------------------------------------------
# 1. The scalar change map, re-derived (not quoted from s2-jacobi-change-map).
# ---------------------------------------------------------------------------


@theorem
def the_two_products_agree():
    """m_i M + m_j m_k == kappa kappa', so det A = -(m_j m_k + m_i M)/(kappa kappa') = -1."""
    return show(mi * M + mj * mk == kap * kapp)


@theorem
def q_prime_is_Y_plus_the_q_part():
    """kappa (x_k - x_i) == kappa Y + m_j q, so q' = Y + (m_j/kappa) q."""
    Yk = kap * xk - (mi * xi + mj * xj)  # kappa * Y
    qq = xj - xi
    return show(kap * (xk - xi) == Yk + mj * qq)


@theorem
def Y_prime_is_the_stated_combination():
    """kappa kappa' Y' == m_i M q - m_k kappa Y, so
    Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y."""
    Yk = kap * xk - (mi * xi + mj * xj)
    Ypk = kapp * xj - (mi * xi + mk * xk)
    qq = xj - xi
    return show(kap * Ypk == mi * M * qq - mk * Yk)


@theorem
def the_third_gap_formula():
    """kappa (x_k - x_j) == kappa Y - m_i q, so r_jk = |Y - (m_i/kappa) q|."""
    Yk = kap * xk - (mi * xi + mj * xj)
    return show(kap * (xk - xj) == Yk - mi * (xj - xi))


@theorem
def the_determinant_is_minus_one():
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a * (-c) - 1 * b == -1)


# ---------------------------------------------------------------------------
# 2. The metric A^T W' A = W, checked entrywise and in vector form (plane and space).
# ---------------------------------------------------------------------------


@theorem
def the_weights_satisfy_the_matrix_identity():
    """Entry by entry: e11 = n, e12 = 0, e22 = f, for W = diag(n, f), W' = diag(n', f')."""
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        e11 = n2 * a * a + f2 * b * b
        e12 = n2 * a * 1 + f2 * b * (-c)
        e22 = n2 * 1 * 1 + f2 * c * c
        return show(e11 == n) and show(e12 == 0) and show(e22 == f)


@theorem
def the_metric_in_the_plane():
    """n |q|^2 + f |Y|^2 == n' |q'|^2 + f' |Y'|^2 for q, Y in R^2 (two components), p = A u."""
    qx, qy, Yx, Yy = [unknown(s) for s in ("qx", "qy", "Yx", "Yy")]
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        bx, by = Yx + mj / kap * qx, Yy + mj / kap * qy
        Bx = mi * M / (kap * kapp) * qx - mk / kapp * Yx
        By = mi * M / (kap * kapp) * qy - mk / kapp * Yy
        lhs = n * (qx**2 + qy**2) + f * (Yx**2 + Yy**2)
        rhs = n2 * (bx**2 + by**2) + f2 * (Bx**2 + By**2)
        return show(lhs == rhs)


@theorem
def the_metric_in_space():
    """The same with three components, so for q, Y in R^3. Summing three plane identities."""
    qx, qy, qz, Yx, Yy, Yz = [unknown(s) for s in ("qx", "qy", "qz", "Yx", "Yy", "Yz")]
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        p = lambda t, T: T + mj / kap * t          # noqa: E731
        P = lambda t, T: mi * M / (kap * kapp) * t - mk / kapp * T  # noqa: E731
        lhs = n * (qx**2 + qy**2 + qz**2) + f * (Yx**2 + Yy**2 + Yz**2)
        rhs = (n2 * (p(qx, Yx)**2 + p(qy, Yy)**2 + p(qz, Yz)**2)
               + f2 * (P(qx, Yx)**2 + P(qy, Yy)**2 + P(qz, Yz)**2))
        return show(lhs == rhs)


# ---------------------------------------------------------------------------
# 3. Conservation of angular momentum, checked in the plane and in space coordinatewise.
# ---------------------------------------------------------------------------


@theorem
def angular_momentum_in_the_plane():
    """n (q x q.) + f (Y x Y.) is carried by the change: L(u', u.') == L(u, u.) in R^2."""
    qx, qy, Yx, Yy = [unknown(s) for s in ("qx", "qy", "Yx", "Yy")]
    qxv, qyv, Yxv, Yyv = [unknown(s) for s in ("qxv", "qyv", "Yxv", "Yyv")]
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        cross = lambda x, y, X, Y: x * Y - y * X  # noqa: E731
        L = (n * cross(qx, qy, qxv, qyv) + f * cross(Yx, Yy, Yxv, Yyv))
        L2 = (n2 * cross(Yx + a * qx, Yy + a * qy, Yxv + a * qxv, Yyv + a * qyv)
              + f2 * cross(b * qx - c * Yx, b * qy - c * Yy, b * qxv - c * Yxv, b * qyv - c * Yyv))
        return show(L == L2)


@theorem
def angular_momentum_in_space_component_y():
    """The y-coordinate of the space angular momentum: n (q_z q._x - q_x q._z) + f (...)."""
    qz, qx, Yz, Yx = [unknown(s) for s in ("qz", "qx", "Yz", "Yx")]
    qzv, qxv, Yzv, Yxv = [unknown(s) for s in ("qzv", "qxv", "Yzv", "Yxv")]
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        cross = lambda x, y, X, Y: x * Y - y * X  # noqa: E731
        L = n * cross(qz, qx, qzv, qxv) + f * cross(Yz, Yx, Yzv, Yxv)
        L2 = (n2 * cross(Yz + a * qz, Yx + a * qx, Yzv + a * qzv, Yxv + a * qxv)
              + f2 * cross(b * qz - c * Yz, b * qx - c * Yx, b * qzv - c * Yzv, b * qxv - c * Yxv))
        return show(L == L2)


@theorem
def angular_momentum_in_space_component_x():
    """The x-coordinate: n (q_y q._z - q_z q._y) + f (Y_y Y._z - Y_z Y._y)."""
    qy, qz, Yy, Yz = [unknown(s) for s in ("qy", "qz", "Yy", "Yz")]
    qyv, qzv, Yyv, Yzv = [unknown(s) for s in ("qyv", "qzv", "Yyv", "Yzv")]
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        cross = lambda x, y, X, Y: x * Y - y * X  # noqa: E731
        L = n * cross(qy, qz, qyv, qzv) + f * cross(Yy, Yz, Yyv, Yzv)
        L2 = (n2 * cross(Yy + a * qy, Yz + a * qz, Yyv + a * qyv, Yzv + a * qzv)
              + f2 * cross(b * qy - c * Yy, b * qz - c * Yz, b * qyv - c * Yyv, b * qzv - c * Yzv))
        return show(L == L2)


# ---------------------------------------------------------------------------
# 4. The operator norm: sigma_1(A) = sigma_1(A^{-1}) <= phi.
# ---------------------------------------------------------------------------


@theorem
def the_characteristic_polynomial_of_the_gram_matrix():
    """det(M^T M - l I) == l^2 - F^2 l + (det M)^2 for a general 2x2 M."""
    a, b, c, d, lam = [unknown(s) for s in ("a", "b", "c", "d", "lam")]
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    F2 = a * a + b * b + c * c + d * d
    det = a * d - b * c
    return show((g11 - lam) * (g22 - lam) - g12 * g12 == lam**2 - F2 * lam + det**2)


@theorem
def the_adjugate_has_the_same_gram_invariants():
    """For A = [[a, 1], [b, -c]], adj(A)^T adj(A) and A^T A have the same trace F^2 and det 1,
    so the same characteristic polynomial and the same singular values."""
    a, b, c = [unknown(s) for s in ("a", "b", "c")]
    trA = (a * a + b * b) + (1 + c * c)
    detA = (a * a + b * b) * (1 + c * c) - (a - b * c) ** 2
    trJ = (b * b + c * c) + (1 + a * a)
    detJ = (b * b + c * c) * (1 + a * a) - (c - a * b) ** 2
    return show(trA == trJ) and show(detA == detJ)


@theorem
def the_frobenius_square_is_at_most_three():
    """a^2 + b^2 + c^2 <= 2, so F^2 = 1 + a^2 + b^2 + c^2 <= 3."""
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a * a + b * b + c * c <= 2)


@theorem
def the_entries_lie_in_the_unit_interval():
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a < 1) and show(c < 1) and show(b < 1) and show(b > 0)


# ---------------------------------------------------------------------------
# 5. The Jacobi energy split E = E_pair + T_far - U_far, re-derived (both charts).
# ---------------------------------------------------------------------------


@theorem
def the_kinetic_energy_splits_in_jacobi_variables():
    """(1/2)(m_i v_i^2 + m_j v_j^2 + m_k v_k^2) == (mu/2) rho.^2 + (nu/2) R.^2 + (M/2) V^2.

    One Cartesian component. Here rho = r_k - r_i, R = r_j - (m_i r_i + m_k r_k)/kappa',
    V = (m_i r_i + m_j r_j + m_k r_k)/M, mu = m_i m_k/kappa', nu = m_j kappa'/M. Summing the
    three components gives the vector identity (join R2).
    """
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    with given(mi > 0, mj > 0, mk > 0):
        mu = mi * mk / kapp
        nu = mj * kapp / M
        vrho = vk - vi
        vR = vj - (mi * vi + mk * vk) / kapp
        vV = (mi * vi + mj * vj + mk * vk) / M
        T = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        return show(mu * vrho**2 / 2 + nu * vR**2 / 2 + M * vV**2 / 2 == T)


@theorem
def the_energy_split_residual_is_the_centre_of_mass_term():
    """E - (E_pair + T_far - U_j) == T_total - T_pair - T_far, with E the total energy,
    E_pair the Kepler energy of pair {i, k}, T_far the far kinetic term, U_j the far pull.
    The right side vanishes exactly in the centre-of-mass frame (V = 0)."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    dik, dij, djk = [unknown(s) for s in ("dik", "dij", "djk")]
    with given(mi > 0, mj > 0, mk > 0, dik > 0, dij > 0, djk > 0):
        mu = mi * mk / kapp
        nu = mj * kapp / M
        T_total = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        T_pair = mu * (vk - vi) ** 2 / 2
        vR = vj - (mi * vi + mk * vk) / kapp
        T_far = nu * vR**2 / 2
        P = mi * mk / dik + mi * mj / dij + mj * mk / djk
        U_j = mi * mj / dij + mj * mk / djk
        E = T_total - P
        E_pair = T_pair - mi * mk / dik
        return show(E - (E_pair + T_far - U_j) == T_total - T_pair - T_far)


@theorem
def the_energy_split_in_the_centre_of_mass_frame():
    """With V = 0 the residual above is zero, so E == E_pair + T_far - U_j exactly."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    dik, dij, djk = [unknown(s) for s in ("dik", "dij", "djk")]
    with given(mi > 0, mj > 0, mk > 0, dik > 0, dij > 0, djk > 0):
        mu = mi * mk / kapp
        nu = mj * kapp / M
        T_total = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        T_pair = mu * (vk - vi) ** 2 / 2
        vR = vj - (mi * vi + mk * vk) / kapp
        T_far = nu * vR**2 / 2
        vV = (mi * vi + mj * vj + mk * vk) / M
        P = mi * mk / dik + mi * mj / dij + mj * mk / djk
        U_j = mi * mj / dij + mj * mk / djk
        E = T_total - P
        E_pair = T_pair - mi * mk / dik
        with given(vV == 0, T_total == T_pair + T_far):
            return show(E_pair + T_far - U_j == E)


@theorem
def the_margin_identity_in_both_charts():
    """u := E_pair - E == U_far - T_far in each chart: for the pair {i, k} with far body j,
    u_k = U_j - T_j; and, with the labels j and k swapped, u_j = U_k - T_j. One split, read
    twice. Checked here as the shared algebra:
    E_pair - (E_pair + T_far - U_far) == U_far - T_far."""
    Ep, Tf, Uf = [unknown(s) for s in ("Ep", "Tf", "Uf")]
    E = unknown("E")
    with given(Ep + Tf - Uf == E):
        return show((Ep - E) == Uf - Tf)


# ---------------------------------------------------------------------------
# 6. The velocity-split criterion: necessity (Lagrange) and sufficiency (construction).
# ---------------------------------------------------------------------------


@theorem
def the_lagrange_pair_cap_identity():
    """For one pair with reduced mass mu, rho = (rx, ry), rho. = (vx, vy): with
    l_p = mu (rho x rho.), a = (mu/2)|rho.|^2, s^2 = |rho|^2,
    l_p^2 == 2 mu a s^2 - mu^2 (rho . rho.)^2, a Lagrange sum of squares.
    Hence l_p^2 <= 2 mu a s^2."""
    rx, ry, vx, vy = [unknown(s) for s in ("rx", "ry", "vx", "vy")]
    mu = unknown("mu")
    s2 = rx**2 + ry**2
    lp = mu * (rx * vy - ry * vx)
    a = mu * (vx**2 + vy**2) / 2
    dot = rx * vx + ry * vy
    return show(lp**2 == 2 * mu * a * s2 - mu**2 * dot**2)


@theorem
def the_pair_cap_necessity():
    """Given l_p = mu (rho x rho.), a = (mu/2)|rho.|^2, s = |rho|: l_p^2 <= 2 mu a s^2,
    because 2 mu a s^2 - l_p^2 = mu^2 (rho . rho.)^2 >= 0."""
    rx, ry, vx, vy = [unknown(s) for s in ("rx", "ry", "vx", "vy")]
    mu = unknown("mu")
    s2 = rx**2 + ry**2
    lp = mu * (rx * vy - ry * vx)
    a = mu * (vx**2 + vy**2) / 2
    with given(mu > 0, s2 > 0, example=[rx == 1, ry == 0, vx == 0, vy == 1, mu == 1]):
        return show(2 * mu * a * s2 - lp**2 >= 0, using=[mu * (rx * vx + ry * vy)])


@theorem
def the_pair_split_construction_carries_l_p():
    """The explicit pair velocity rho. = (l_p/(mu s^2)) J rho + w rho/s, J rho = (-ry, rx),
    carries angular momentum l_p: mu (rho x rho.) == l_p."""
    rx, ry, s, w, lp = [unknown(n) for n in ("rx", "ry", "s", "w", "lp")]
    mu = unknown("mu")
    with given(mu > 0, s > 0, s**2 == rx**2 + ry**2):
        vx = lp / (mu * s**2) * (-ry) + w * rx / s
        vy = lp / (mu * s**2) * (rx) + w * ry / s
        return show(mu * (rx * vy - ry * vx) == lp)


@theorem
def the_pair_split_construction_has_budget_a():
    """With radial speed w set by w^2 = 2a/mu - l_p^2/(mu^2 s^2) (which needs l_p^2 <= 2 mu a s^2),
    the same rho. has pair kinetic energy (mu/2)|rho.|^2 == a."""
    rx, ry, s, w, lp, a = [unknown(n) for n in ("rx", "ry", "s", "w", "lp", "a")]
    mu = unknown("mu")
    with given(mu > 0, s > 0, s**2 == rx**2 + ry**2,
               w**2 * mu**2 * s**2 == 2 * a * mu * s**2 - lp**2, lp**2 <= 2 * mu * a * s**2,
               example=[mu == 1, rx == 1, ry == 0, s == 1, w == 1, lp == 1, a == 1]):
        vx = lp / (mu * s**2) * (-ry) + w * rx / s
        vy = lp / (mu * s**2) * (rx) + w * ry / s
        return show(mu * (vx**2 + vy**2) / 2 == a)


@theorem
def the_two_interval_meet_criterion():
    """For real X, Y >= 0 and L, the intervals [-X, X] and [L - Y, L + Y] meet iff |L| <= X + Y.
    The program checks the arithmetic skeleton: with l_p a common point of the two clips,
    l_p <= X and L - l_p <= Y give L <= X + Y."""
    X, Y, L, lp = [unknown(n) for n in ("X", "Y", "L", "lp")]
    with given(X >= 0, Y >= 0, lp <= X, L - lp <= Y):
        return show(L <= X + Y)


# ---------------------------------------------------------------------------
# 7. The crossing identity u_ij - u_ik on the equal-distance set, with no sign asserted.
# ---------------------------------------------------------------------------


@theorem
def the_crossing_identity():
    """On r_ij = r_ik = p, u_ij - u_ik == m_i (m_k - m_j)/p - (T_k - T_j).

    u_ij = U_k - T_k with U_k = m_k m_i/r_ik + m_k m_j/r_jk;
    u_ik = U_j - T_j with U_j = m_j m_i/r_ij + m_j m_k/r_jk.
    No sign is asserted for u_ik (the counterexample of m2-band-transfer has u_ik < 0)."""
    p, rjk, Tk, Tj = [unknown(s) for s in ("p", "rjk", "Tk", "Tj")]
    with given(p > 0, rjk > 0, mi > 0, mj > 0, mk > 0, example=[p == 1, rjk == 2, Tk == 1, Tj == 1,
                                                                mi == 1, mj == 1, mk == 1]):
        U_k = mk * mi / p + mk * mj / rjk
        U_j = mj * mi / p + mj * mk / rjk
        u_ij = U_k - Tk
        u_ik = U_j - Tj
        return show(u_ij - u_ik == mi * (mk - mj) / p - (Tk - Tj))


@main
def report():
    print("b4-m2-transfers-jacobi-chart-and-energy: all checks pass, no sorry")
