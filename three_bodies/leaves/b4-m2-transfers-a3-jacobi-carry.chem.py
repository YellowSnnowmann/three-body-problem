"""Leaf b4-m2-transfers-a3-jacobi-carry: complete the s2-jacobi-change-map joins and join the
Jacobi change to the B_min/B_max margin bounds in BOTH charts. Node M2, group m2-transfers,
strategy mechanical-sandwich.

Serves node M2 (a change of the nearest pair) of LEAF_B.md. Residual ids m2-transfers-r4 (Jacobi
carry) and m2-transfers-r39 (Jacobi joins). This leaf SUPERSEDES, explicitly:

  * the three reading joins of `three_bodies/leaves/s2-jacobi-change-map.md` (polarisation, L' = L,
    the sigma_1 bound), for the parts recorded here;
  * the hand joins R1-R4 of `three_bodies/leaves/b4-m2-transfers-jacobi-chart-and-energy.md`, for
    the parts recorded here.

It does not repeat that leaf's velocity-split criterion H2, which this carry does not need. Nothing
here proves bounded diameter; it never calls H proved. The all-time orbit-level carry stays open.

Charts. Masses mi, mj, mk > 0. G = 1 below (multiply every B by G to restore it; the min/max pair
and the sandwich ratios are unchanged). M = mi + mj + mk. Two charts share the body i:

  (ij; k):  q  = x_j - x_i,  Y  = x_k - (mi xi + mj xj)/kappa,  kappa  = mi + mj;
  (ik; j):  q' = x_k - x_i,  Y' = x_j - (mi xi + mk xk)/kappa', kappa' = mi + mk.

WHAT IS CHECKED HERE (chemlean, exact arithmetic, no sorry):

  A. the change map q' = Y + (mj/kappa) q, Y' = (mi M/(kappa kappa')) q - (mk/kappa') Y, det A = -1,
     and the metric A^T W' A = W entrywise;
  B. the metric in VECTOR form, two and three components: the scalar-to-vector polarisation join;
  C. L' = L, in the plane and in all three space components (the angular-momentum join).  The
     primed velocities come from `change`, so the velocity transform u.' = A u. is CHECKED here
     and not read (old join R1, now a computation);
  D. the gram characteristic polynomial, the adjugate invariants, F^2 <= 3, the reciprocal
     quadratic x^2 - 3x + 1 <= 0, and -- NEW -- the operator-norm bound sigma_1(A) <= phi itself:
     the real root-order step that was the old `sorry` S_sigma is now mechanised, using the exact
     root ROOT5 = sqrt(5) so the prover decides the order of the reals.  No sorry here.
  E. the Jacobi energy split E = E_pair + T_far - U_far in BOTH charts, and the exact margin
     identity u = E_pair - E = U_far - T_far;
  F. B_f = m_f (M - m_f) is the far-body constant in EITHER chart, so the same three numbers
     {B_i, B_j, B_k} serve both charts;
  G. the B_min/B_max bracket in BOTH charts: one sandwich at a turn of either chart gives the SAME
     number pair (c B_min, C B_max) bounding u R; and the H-free upper margin bound u <= B_k/(R-r);
     the arithmetic for BOTH sandwich constant pairs -- the spin-route (0.74, 1.01) and the
     apocentre-route (275/686, 345/343) that the bracket uses -- is checked here;
  H. the sandwich arithmetic (0.74 and 1.01) from the two calculus bounds (motion and tide);
  I. the crossing identity u_A - u_B on r_ij = r_ik, with NO sign asserted.

NAMED `sorry` (one, a precise input proved in a sibling leaf):

  S_sand.  The pointwise turn sandwich c B_far / R <= u <= C B_far / R at a turn beyond S1, with the
           uniform-turn-sandwich constants (c = 275/686, C = 345/343).  The uniform leaf proves
           this only conditionally, on its two named calculus sorries (the Taylor remainder and
           the vector mean-value inequality).  The sibling a1-turn-sandwich proves the SAME form
           with NO sorry (it mechanises the Taylor remainder as a sum-of-squares inequality); the
           bracket of section G needs only c > 0 and C finite, so that proved form would also
           serve.  The OLD sorry S_sigma (sigma_1 <= phi) is REMOVED -- it is now theorem
           `the_singular_value_is_at_most_phi`.

JOINS MADE BY READING (hand, and listed in the .md; not checked by this program):

  R2. The space cross product is assembled from its coordinates; each of the three components is
      checked here, but chemlean has no vector type, so "L is the vector with these components" is
      stated and not checked.
  R4. sigma_1 is the square root of the larger eigenvalue of A^T A (equivalently the operator norm
      of A (x) I_d).  This is the definition of the singular value; the program works with the
      larger gram root x directly.

No external source was read for this leaf. No float decides anything.
"""

from chemlean import *

mi, mj, mk = [unknown(s) for s in ("mi", "mj", "mk")]
q, Y = [unknown(s) for s in ("q", "Y")]
xi, xj, xk = [unknown(s) for s in ("xi", "xj", "xk")]

kap = mi + mj  # kappa
kapp = mi + mk  # kappa'
M = mi + mj + mk

# Turn-sandwich constants of b4-m2-transfers-uniform-turn-sandwich (E1, E2); 0 < c < 1 < C.
# Their arithmetic (the apocentre-route motion/push/tide bounds giving 275/686 and 345/343) is
# re-derived in section G (the_uniform_sandwich_constants_from_the_apocentre_bounds).
C_LO = 275 / 686
C_HI = 345 / 343

# The exact golden-ratio square as a symbolic real:  ROOT5 = sqrt(5),  phi^2 = (3 + ROOT5)/2.
# A constant root is built by squaring nothing: (z - z) is the polynomial 0, so the argument is the
# constant 5.  chemlean's prover decides the order of exact reals, so this makes the root-order
# step of section D a computation rather than a `sorry`.
_r5_anchor = unknown("_r5")
ROOT5 = sqrt((_r5_anchor - _r5_anchor) + 5)


# =============================================================================================
# A. The change map and its determinant, re-derived (not quoted from s2-jacobi-change-map).
# =============================================================================================


@theorem
def the_two_products_agree():
    """mi M + mj mk == kappa kappa', so det A = -(mj mk + mi M)/(kappa kappa') = -1."""
    return show(mi * M + mj * mk == kap * kapp)


@theorem
def q_prime_is_Y_plus_the_q_part():
    """kappa (x_k - x_i) == kappa Y + mj q, so q' = Y + (mj/kappa) q."""
    Yk = kap * xk - (mi * xi + mj * xj)  # kappa * Y
    qq = xj - xi
    return show(kap * (xk - xi) == Yk + mj * qq)


@theorem
def Y_prime_is_the_stated_combination():
    """kappa kappa' Y' == mi M q - mk kappa Y, so Y' = (mi M/(kappa kappa')) q - (mk/kappa') Y."""
    Yk = kap * xk - (mi * xi + mj * xj)
    Ypk = kapp * xj - (mi * xi + mk * xk)
    qq = xj - xi
    return show(kap * Ypk == mi * M * qq - mk * Yk)


@theorem
def the_third_gap_formula():
    """kappa (x_k - x_j) == kappa Y - mi q, so r_jk = |Y - (mi/kappa) q|."""
    Yk = kap * xk - (mi * xi + mj * xj)
    return show(kap * (xk - xj) == Yk - mi * (xj - xi))


@theorem
def the_determinant_is_minus_one():
    """det A = a(-c) - 1 b = -1 for A = [[a,1],[b,-c]], a = mj/kappa, b = mi M/(kappa kappa'),
    c = mk/kappa'."""
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a * (-c) - 1 * b == -1)


# =============================================================================================
# B. The metric A^T W' A = W, entrywise and in vector form (the polarisation join).
# =============================================================================================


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
    """n |q|^2 + f |Y|^2 == n' |q'|^2 + f' |Y'|^2 for q, Y in R^2, q' = Y + a q, Y' = b q - c Y.
    The scalar identity of section B summed over the two components: the polarisation join, done
    as a direct polynomial identity in the components (no reading)."""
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
    """The same with three components: n |q|^2 + f |Y|^2 == n' |q'|^2 + f' |Y'|^2 for q, Y in R^3.
    Summing three plane identities, checked directly as one polynomial identity."""
    qx, qy, qz, Yx, Yy, Yz = [unknown(s) for s in ("qx", "qy", "qz", "Yx", "Yy", "Yz")]
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        p = lambda t, T: T + mj / kap * t  # noqa: E731
        P = lambda t, T: mi * M / (kap * kapp) * t - mk / kapp * T  # noqa: E731
        lhs = n * (qx**2 + qy**2 + qz**2) + f * (Yx**2 + Yy**2 + Yz**2)
        rhs = n2 * (p(qx, Yx) ** 2 + p(qy, Yy) ** 2 + p(qz, Yz) ** 2) + f2 * (
            P(qx, Yx) ** 2 + P(qy, Yy) ** 2 + P(qz, Yz) ** 2
        )
        return show(lhs == rhs)


# =============================================================================================
# C. Conservation of angular momentum, plane and space (the L' = L join).  The primed velocities
#    are produced by `change`, so the velocity transform u.' = A u. is checked, not read.
# =============================================================================================


@theorem
def angular_momentum_in_the_plane():
    """n (q x q.) + f (Y x Y.) is carried: L(u', u.') == L(u, u.) in R^2. This is the z-component of
    the space angular momentum. The primed velocities are `change(q')` and `change(Y')` along the
    motion, so the velocity transform (old join R1) is checked here."""
    qx, qy, Yx, Yy = [unknown(s) for s in ("qx", "qy", "Yx", "Yy")]
    qxv, qyv, Yxv, Yyv = [unknown(s) for s in ("qxv", "qyv", "Yxv", "Yyv")]
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        rates = [(qx, qxv), (qy, qyv), (Yx, Yxv), (Yy, Yyv)]
        qpx, qpy = Yx + a * qx, Yy + a * qy
        Ypx, Ypy = b * qx - c * Yx, b * qy - c * Yy
        dqpx, dqpy = change(qpx, rates), change(qpy, rates)
        dYpx, dYpy = change(Ypx, rates), change(Ypy, rates)
        L = n * (qx * qyv - qy * qxv) + f * (Yx * Yyv - Yy * Yxv)
        L2 = n2 * (qpx * dqpy - qpy * dqpx) + f2 * (Ypx * dYpy - Ypy * dYpx)
        return show(L == L2)


@theorem
def angular_momentum_in_space_component_x():
    """The x-component: n (q_y q._z - q_z q._y) + f (Y_y Y._z - Y_z Y._y) is carried."""
    qy, qz, Yy, Yz = [unknown(s) for s in ("qy", "qz", "Yy", "Yz")]
    qyv, qzv, Yyv, Yzv = [unknown(s) for s in ("qyv", "qzv", "Yyv", "Yzv")]
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        rates = [(qy, qyv), (qz, qzv), (Yy, Yyv), (Yz, Yzv)]
        qpy, qpz = Yy + a * qy, Yz + a * qz
        Ypy, Ypz = b * qy - c * Yy, b * qz - c * Yz
        dqpy, dqpz = change(qpy, rates), change(qpz, rates)
        dYpy, dYpz = change(Ypy, rates), change(Ypz, rates)
        L = n * (qy * qzv - qz * qyv) + f * (Yy * Yzv - Yz * Yyv)
        L2 = n2 * (qpy * dqpz - qpz * dqpy) + f2 * (Ypy * dYpz - Ypz * dYpy)
        return show(L == L2)


@theorem
def angular_momentum_in_space_component_y():
    """The y-component: n (q_z q._x - q_x q._z) + f (Y_z Y._x - Y_x Y._z) is carried."""
    qz, qx, Yz, Yx = [unknown(s) for s in ("qz", "qx", "Yz", "Yx")]
    qzv, qxv, Yzv, Yxv = [unknown(s) for s in ("qzv", "qxv", "Yzv", "Yxv")]
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        rates = [(qz, qzv), (qx, qxv), (Yz, Yzv), (Yx, Yxv)]
        qpz, qpx = Yz + a * qz, Yx + a * qx
        Ypz, Ypx = b * qz - c * Yz, b * qx - c * Yx
        dqpz, dqpx = change(qpz, rates), change(qpx, rates)
        dYpz, dYpx = change(Ypz, rates), change(Ypx, rates)
        L = n * (qz * qxv - qx * qzv) + f * (Yz * Yxv - Yx * Yzv)
        L2 = n2 * (qpz * dqpx - qpx * dqpz) + f2 * (Ypz * dYpx - Ypx * dYpz)
        return show(L == L2)


# =============================================================================================
# D. The operator norm: sigma_1 <= phi, now mechanised (the old sorry S_sigma is removed).
# =============================================================================================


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
    """For A = [[a,1],[b,-c]], adj(A)^T adj(A) and A^T A have the same trace F^2 and determinant 1,
    so the same characteristic polynomial and the same singular values."""
    a, b, c = [unknown(s) for s in ("a", "b", "c")]
    trA = (a * a + b * b) + (1 + c * c)
    detA = (a * a + b * b) * (1 + c * c) - (a - b * c) ** 2
    trJ = (b * b + c * c) + (1 + a * a)
    detJ = (b * b + c * c) * (1 + a * a) - (c - a * b) ** 2
    return show(trA == trJ) and show(detA == detJ)


@theorem
def the_frobenius_square_is_at_most_three():
    """a^2 + b^2 + c^2 <= 2, so F^2 = 1 + a^2 + b^2 + c^2 <= 3, for all positive masses."""
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a * a + b * b + c * c <= 2)


@theorem
def the_gram_roots_satisfy_the_reciprocal_quadratic():
    """Let x = sigma_1^2 and y = sigma_2^2 be the two eigenvalues of A^T A. Then
    x y = det(A^T A) = 1 and x + y = trace(A^T A) = F^2 <= 3. With x >= 1 this gives
    x^2 - 3x + 1 <= 0.

    This is the polynomial threshold sigma_1^2 <= phi^2 = (3+sqrt5)/2, since the quadratic
    t^2 - 3t + 1 has roots (3 -+ sqrt5)/2. The root-order completion is the next theorem."""
    x, y, F2 = [unknown(s) for s in ("x", "y", "F2")]
    with given(
        x > 0, y > 0, x * y == 1, x + y == F2, F2 <= 3, example=[x == 2, y == 1 / 2, F2 == 5 / 2]
    ):
        return show(x * x - 3 * x + 1 <= 0)


@theorem
def the_larger_gram_root_is_at_least_one():
    """x = sigma_1^2 is the LARGER eigenvalue of A^T A, so x >= y > 0 and x y = 1; hence x >= 1.
    The x >= 1 used by the root-order step is therefore not a separate input."""
    x, y = [unknown(s) for s in ("x", "y")]
    with given(x >= y, y > 0, x * y == 1, example=[x == 2, y == 1 / 2]):
        return show(x >= 1)


@theorem
def the_singular_value_is_at_most_phi():
    """sigma_1(A) <= phi = (1 + sqrt5)/2.  This is the real root-order step that was the `sorry`
    S_sigma, now mechanised.

    Let x = sigma_1^2, y = sigma_2^2 be the eigenvalues of A^T A: x y = 1, x + y = F^2 <= 3, and
    x >= y > 0 (so x >= 1).  Then x^2 - 3x + 1 <= 0, i.e. (2x - 3)^2 <= 5, and 2x - 3 <= sqrt5, so
    x <= (3 + sqrt5)/2 = phi^2 and sqrt(x) <= phi.  The exact root ROOT5 = sqrt(5) is a symbolic
    real, and the prover decides the order with it -- no real-closed-field decision is left as a
    `sorry`.  (The `given` here is the hypothesis: the gram invariants are the checked theorems
    above, and the singular-value identification is join R4.)"""
    x, y, F2 = [unknown(s) for s in ("x", "y", "F2")]
    with given(
        x >= y, y > 0, x * y == 1, x + y == F2, F2 <= 3, example=[x == 2, y == 1 / 2, F2 == 5 / 2]
    ):
        return show(sqrt(x) <= (1 + ROOT5) / 2)


# =============================================================================================
# E. The Jacobi energy split in BOTH charts, and the exact margin identity u = U_far - T_far.
# =============================================================================================


@theorem
def the_kinetic_energy_splits_chart_ik_j():
    """(1/2)(mi vi^2 + mj vj^2 + mk vk^2) == (mu/2) rho.^2 + (nu/2) R.^2 + (M/2) V^2, chart (ik;j):
    rho = x_k - x_i, R = x_j - (mi xi + mk xk)/kappa', V = (mi xi + mj xj + mk xk)/M,
    mu = mi mk/kappa', nu = mj kappa'/M. One Cartesian component (join R2 sums the components)."""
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
def the_kinetic_energy_splits_chart_ij_k():
    """The same split for chart (ij;k): rho = x_k - x_i is now an outer distance; R = x_k - (mi xi +
    mj xj)/kappa, mu = mi mj/kappa, nu = mk kappa/M. The pair is {i,j}, the far body k."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    with given(mi > 0, mj > 0, mk > 0):
        mu = mi * mj / kap
        nu = mk * kap / M
        vrho = vj - vi
        vR = vk - (mi * vi + mj * vj) / kap
        vV = (mi * vi + mj * vj + mk * vk) / M
        T = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        return show(mu * vrho**2 / 2 + nu * vR**2 / 2 + M * vV**2 / 2 == T)


@theorem
def the_energy_split_residual_chart_ik_j():
    """E - (E_pair + T_far - U_j) == T_total - T_pair - T_far, chart (ik;j), E_pair the Kepler
    energy of pair {i,k}, T_far the far kinetic term of j, U_j = mi mj/r_ij + mj mk/r_jk."""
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
def the_energy_split_residual_chart_ij_k():
    """The same residual for chart (ij;k): E_pair the Kepler energy of pair {i,j}, T_far the far
    kinetic term of k, U_k = mk mi/r_ik + mk mj/r_jk the far pull of k."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    dij, dik, djk = [unknown(s) for s in ("dij", "dik", "djk")]
    with given(mi > 0, mj > 0, mk > 0, dij > 0, dik > 0, djk > 0):
        mu = mi * mj / kap
        nu = mk * kap / M
        T_total = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        T_pair = mu * (vj - vi) ** 2 / 2
        vR = vk - (mi * vi + mj * vj) / kap
        T_far = nu * vR**2 / 2
        P = mi * mj / dij + mi * mk / dik + mj * mk / djk
        U_k = mk * mi / dik + mk * mj / djk
        E = T_total - P
        E_pair = T_pair - mi * mj / dij
        return show(E - (E_pair + T_far - U_k) == T_total - T_pair - T_far)


@theorem
def the_energy_split_in_com_frame_chart_ik_j():
    """With V = 0 (centre of mass at rest) the residual vanishes: E == E_pair + T_far - U_j exactly.
    This is the exact transfer-state identity E_ik = E - T_j + U_j, rearranged.  The kinetic split
    T_total == T_pair + T_far is DERIVED here from vV == 0 (it is not a separate given): the
    residual is (M/2) vV^2, which is zero when vV == 0."""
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
        with given(vV == 0):
            return show(E_pair + T_far - U_j == E)


@theorem
def the_energy_split_in_com_frame_chart_ij_k():
    """With V = 0, chart (ij;k): E == E_pair + T_far - U_k exactly. This is E_ij = E - T_k + U_k.
    The kinetic split T_total == T_pair + T_far is DERIVED here from vV == 0, not a separate
    given."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    dij, dik, djk = [unknown(s) for s in ("dij", "dik", "djk")]
    with given(mi > 0, mj > 0, mk > 0, dij > 0, dik > 0, djk > 0):
        mu = mi * mj / kap
        nu = mk * kap / M
        T_total = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        T_pair = mu * (vj - vi) ** 2 / 2
        vR = vk - (mi * vi + mj * vj) / kap
        T_far = nu * vR**2 / 2
        vV = (mi * vi + mj * vj + mk * vk) / M
        P = mi * mj / dij + mi * mk / dik + mj * mk / djk
        U_k = mk * mi / dik + mk * mj / djk
        E = T_total - P
        E_pair = T_pair - mi * mj / dij
        with given(vV == 0):
            return show(E_pair + T_far - U_k == E)


@theorem
def the_margin_identity_in_both_charts():
    """In either chart, with E = E_pair + T_far - U_far the margin u := E_pair - E is exactly
    u = U_far - T_far. Chart (ik;j): u_ik = U_j - T_j. Chart (ij;k): u_ij = U_k - T_k. One split,
    read twice; the algebra is shared and checked once."""
    Ep, Tf, Uf = [unknown(s) for s in ("Ep", "Tf", "Uf")]
    E = unknown("E")
    with given(Ep + Tf - Uf == E):
        return show((Ep - E) == Uf - Tf)


# =============================================================================================
# F. The far-body constant B_f = m_f (M - m_f) is the same in either chart.
# =============================================================================================


@theorem
def the_far_body_constant_is_the_far_mass_times_the_pair_mass():
    """Chart (ij;k): far body k, pair mass mi+mj, so B_k = mk (mi+mj) = mk (M-mk).
    Chart (ik;j): far body j, pair mass mi+mk, so B_j = mj (mi+mk) = mj (M-mj).
    Chart (jk;i): far body i, pair mass mj+mk, so B_i = mi (mj+mk) = mi (M-mi).
    So the same three numbers {B_i,B_j,B_k} serve every chart (G=1; put G in each for G != 1)."""
    return (
        show(mk * (mi + mj) == mk * (M - mk))
        and show(mj * (mi + mk) == mj * (M - mj))
        and show(mi * (mj + mk) == mi * (M - mi))
    )


# =============================================================================================
# G. The B_min/B_max bracket in BOTH charts, and the H-free upper margin bound.
# =============================================================================================


@theorem
def the_B_min_B_max_pair_bounds_both_charts():
    """At a turn of chart (ij;k) the sandwich gives c B_k <= u_A R_A <= C B_k; at a turn of chart
    (ik;j) it gives c B_j <= u_B R_B <= C B_j. With B_min <= B_i,B_j,B_k <= B_max (the same three
    numbers), the SAME pair (c B_min, C B_max) bounds both u_A R_A and u_B R_B. This is the common
    margin bound carried across the change: one number pair for the incoming and outgoing pair."""
    Bmin, Bmax = unknown("Bmin"), unknown("Bmax")
    Bi, Bj, Bk = [unknown(s) for s in ("Bi", "Bj", "Bk")]
    uA, RA, uB, RB = [unknown(s) for s in ("uA", "RA", "uB", "RB")]
    with given(
        C_LO * Bk <= uA * RA,
        uA * RA <= C_HI * Bk,
        C_LO * Bj <= uB * RB,
        uB * RB <= C_HI * Bj,
        Bmin <= Bi,
        Bi <= Bmax,
        Bmin <= Bj,
        Bj <= Bmax,
        Bmin <= Bk,
        Bk <= Bmax,
        example=[
            Bk == 2,
            Bj == 3,
            Bi == 1,
            Bmin == 1,
            Bmax == 4,
            uA == 1,
            RA == 2,
            uB == 1,
            RB == 3,
        ],
    ):
        return (
            show(C_LO * Bmin <= uA * RA)
            and show(uA * RA <= C_HI * Bmax)
            and show(C_LO * Bmin <= uB * RB)
            and show(uB * RB <= C_HI * Bmax)
        )


@theorem
def the_upper_margin_bound_without_calculus():
    """u = mk mi/d_i + mk mj/d_j - T with T >= 0, d_i,d_j >= R - r > 0. Then u <= B_k/(R - r),
    H-free: drop the kinetic term, and 1/d_i, 1/d_j <= 1/(R - r). This is the F5 upper side."""
    R, r, di, dj, T, u = [unknown(s) for s in ("R", "r", "di", "dj", "T", "u")]
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        di > 0,
        dj > 0,
        r < R,
        r > 0,
        T >= 0,
        di >= R - r,
        dj >= R - r,
        u * di * dj == mk * mi * dj + mk * mj * di - T * di * dj,
        example=[
            R == 4,
            r == 1,
            di == 3,
            dj == 3,
            T == 1,
            mi == 1,
            mj == 1,
            mk == 1,
            u == 1 * 1 / 3 + 1 * 1 / 3 - 1,
        ],
    ):
        Bk = mk * (mi + mj)
        return show(u <= Bk / (R - r))


@theorem
def the_sandwich_constants_from_the_motion_and_tide_bounds():
    """The exact turn formula u = B_k/R - M + tau (M the far kinetic term in the form f h^2/2R^2),
    with the two calculus bounds 0 <= M <= B_k/(4R) and |tau| <= B_k/(100R), gives
    0.74 B_k/R <= u <= 1.01 B_k/R. The two bounds are S_sand; the arithmetic is checked here."""
    u, Bk, R, Mv, tau = [unknown(s) for s in ("u", "Bk", "R", "Mv", "tau")]
    with given(
        Bk > 0,
        R > 0,
        Mv >= 0,
        Mv * 4 * R <= Bk,
        tau * 100 * R <= Bk,
        tau * 100 * R >= -Bk,
        u * R == Bk - Mv * R + tau * R,
        example=[Bk == 100, R == 10, Mv == 1, tau == 0, u == 9],
    ):
        return show(u >= 74 * Bk / (100 * R)) and show(u <= 101 * Bk / (100 * R))


@theorem
def the_uniform_sandwich_constants_from_the_apocentre_bounds():
    """The arithmetic of the uniform-turn-sandwich's apocentre route, re-derived here: the exact
    turn formula u = w - motion + tide (w = B_f/R) with motion <= w/2 + push, push <= 32 w/343,
    tide >= -2 w/343 gives u >= (275/686) w; with motion >= 0 and tide <= 2 w/343 gives
    u <= (345/343) w.  This is the arithmetic that produces the bracket constants C_LO = 275/686
    and C_HI = 345/343 used in section G.  The four inputs (the motion/push/tide bounds) are part
    of the sibling's calculus and are not proved here; this theorem only checks that they imply
    the pair."""
    u, w, motion, push, tide = [unknown(s) for s in ("u", "w", "motion", "push", "tide")]
    with given(
        w > 0,
        u == w - motion + tide,
        motion <= w / 2 + push,
        push <= 32 * w / 343,
        tide >= -2 * w / 343,
        motion >= 0,
        tide <= 2 * w / 343,
        example=[w == 1, motion == 1 / 2, push == 32 / 343, tide == 0, u == 1 / 2],
    ):
        return show(u >= 275 * w / 686) and show(u <= 345 * w / 343)


# =============================================================================================
# H. The crossing identity u_A - u_B on r_ij = r_ik, with no sign asserted.
# =============================================================================================


@theorem
def the_crossing_identity():
    """On r_ij = r_ik = p: u_ij - u_ik == mi (mk - mj)/p - (T_k - T_j), with
    u_ij = U_k - T_k, U_k = mk mi/r_ik + mk mj/r_jk, and u_ik = U_j - T_j, U_j = mj mi/r_ij +
    mj mk/r_jk. No sign is asserted: m2-band-transfer has u_ij > 0 and u_ik < 0 at one state."""
    p, rjk, Tk, Tj = [unknown(s) for s in ("p", "rjk", "Tk", "Tj")]
    with given(
        p > 0,
        rjk > 0,
        mi > 0,
        mj > 0,
        mk > 0,
        example=[p == 1, rjk == 2, Tk == 1, Tj == 1, mi == 1, mj == 1, mk == 1],
    ):
        U_k = mk * mi / p + mk * mj / rjk
        U_j = mj * mi / p + mj * mk / rjk
        u_ij = U_k - Tk
        u_ik = U_j - Tj
        return show(u_ij - u_ik == mi * (mk - mj) / p - (Tk - Tj))


# =============================================================================================
# Named `sorry`: the single input, proved in a sibling leaf. Listed by --sorries.
# =============================================================================================


@theorem
def S_pointwise_turn_sandwich_both_charts():
    """At every turn beyond S1, in the chart of the far body f: (275/686) B_f/R <= u <= (345/343)
    B_f/R, with B_f = G m_f (M - m_f) (section F). This is the apocentre-route sandwich of
    b4-m2-transfers-uniform-turn-sandwich, which proves it only conditionally, on its two named
    calculus sorries (the Taylor remainder and the vector mean-value inequality). The sibling
    b4-m2-transfers-a1-turn-sandwich proves the SAME sandwich in the (0.74, 1.01) spin-route form
    with NO sorry (its Taylor remainder is mechanised); the bracket below needs only c > 0 and C
    finite, so that proved form would also serve. Quoted here as the one named input; the
    arithmetic that turns it into the B_min/B_max pair is checked in section G.  (This is the ONLY
    named sorry of this leaf; the old sigma_1 sorry S_sigma is now a theorem.)"""
    return sorry(
        "pointwise turn sandwich c B_f/R <= u <= C B_f/R "
        "(b4-m2-transfers-a1-turn-sandwich / -uniform-turn-sandwich)"
    )


# =============================================================================================
# I. Assembly: the common margin pair carries across the change, conditional on S_sand.
# =============================================================================================


@theorem
def the_common_margin_pair_carries_across_the_change():
    """Assembly. Given (i) S_sand, the pointwise turn sandwich at a turn of each chart, and (ii)
    the B_min/B_max bracket of section G, the incoming margin u_A R_A and the outgoing margin
    u_B R_B are both bounded by the same pair (c B_min, C B_max). So a single number pair, fixed
    by the masses and independent of the chart, controls the margin through the change. The
    identity u = U_far - T_far (section E) is what makes the margin the sandwich bounds the same
    object in both charts. This is the Jacobi carry interface; it does NOT prove the carry along
    an orbit (that is H's / r2-g3-s2's question, and the sign across a change is not forced)."""
    return (
        S_pointwise_turn_sandwich_both_charts()
        and the_B_min_B_max_pair_bounds_both_charts()
        and the_margin_identity_in_both_charts()
    )


# Prints:
#
#     b4-m2-transfers-a3-jacobi-carry: the s2-jacobi-change joins are mechanised (polarisation,
#     L' = L with the velocity transform, and sigma_1 <= phi by exact real order), and the margin is
#     joined to the same B_min/B_max pair in both charts; 1 named sorry (the pointwise turn
#     sandwich, quoted from the uniform leaf; the a1 leaf proves the same form with no sorry).
@main
def run():
    print(
        "b4-m2-transfers-a3-jacobi-carry: the s2-jacobi-change joins are mechanised "
        "(polarisation, L' = L with the velocity transform, and sigma_1 <= phi by exact "
        "real order), and the margin is joined to the same B_min/B_max pair in both charts; "
        "1 named sorry (the pointwise turn sandwich, quoted from the uniform leaf; the a1 leaf "
        "proves the same form with no sorry)."
    )
