"""Exact algebra of the Jacobi change (i,j;k) -> (i,k;j), node S2 of LEAF_B.md.

The vector and matrix obligations are mechanized with chemlean's fixed-size vectors and small
matrices, not left as scalar components. The change map, the block action A (x) I_d for d = 2 and
d = 3, the determinant, the inverse, the third gap, the weighted quadratic form (the polarisation
step), the matrix identity A^T W' A = W, the angular momentum, and the moment of inertia are each
stated as one claim about vectors or matrices. Each compiles to the scalar formulas it stands for
(ADR 42) and is checked as such.

Joins by reading, not checked by this program:
- A vector or matrix operation is read as the scalar formula it stands for. `dot`, `cross`, `det`,
  `@`, and `transpose` are compiled in chemlean's vectors.py, and the checker reads only the scalar
  claim. ADR 42 records the tests that pin those compilations down; that reading is not proved here.
- The physical reading of each vector quantity (q, Y, L, the positions) is not proved; only the
  exact algebra relating them is.
- The norm identifications (r_ij = |q| and so on) need a square root; the vector differences they
  use are checked, the passage to a length is analytic and stays in the md file.
- The operator-norm and singular-value statements, the monotonicity of sigma_1, and the extraction
  of phi are not polynomial claims. They stay with the analytic reading named in the md file; the
  polynomial and order facts behind them are checked here.
- COM at rest is used only for the moment of inertia identity. The position formulas are supplied
  and the identity is checked; the physical premise is not proved.
No source was used; Whittaker and Szebehely were not read.
"""

from chemlean import *

mi, mj, mk, q, Y = [unknown(s) for s in ("mi", "mj", "mk", "q", "Y")]
xi, xj, xk = [unknown(s) for s in ("xi", "xj", "xk")]

kap = mi + mj  # kappa
kapp = mi + mk  # kappa'
M = mi + mj + mk


@theorem
def the_two_products_agree():
    return show(mi * M + mj * mk == kap * kapp)


@theorem
def q_prime_is_Y_plus_q_part():
    # kappa * (x_k - x_i) == kappa * (Y + (m_j/kappa) q), with Y*kappa cleared.
    Yk = kap * xk - (mi * xi + mj * xj)  # kappa * Y
    qq = xj - xi
    return show(kap * (xk - xi) == Yk + mj * qq)


@theorem
def Y_prime_is_the_stated_combination():
    # kappa kappa' Y' == m_i M q - m_k kappa Y, cleared; here Ypk = kappa' Y', Yk = kappa Y
    Yk = kap * xk - (mi * xi + mj * xj)  # kappa * Y
    Ypk = kapp * xj - (mi * xi + mk * xk)  # kappa' * Y'
    qq = xj - xi
    return show(kap * Ypk == mi * M * qq - mk * Yk)


@theorem
def the_determinant_is_minus_one():
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a * (-c) - 1 * b == -1)


@theorem
def the_metric_is_carried():
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        q2 = Y + mj / kap * q
        Y2 = mi * M / (kap * kapp) * q - mk / kapp * Y
        return show(n * q**2 + f * Y**2 == n2 * q2**2 + f2 * Y2**2)


@theorem
def the_third_gap_formula():
    # x_k - x_j == Y - (m_i/kappa) q, cleared by kappa
    Yk = kap * xk - (mi * xi + mj * xj)
    return show(kap * (xk - xj) == Yk - mi * (xj - xi))


@theorem
def inertia_is_the_weighted_square():
    # COM at rest: x_k = kappa Y / M, c = -m_k Y / M, x_i = c - m_j q/kappa, x_j = c + m_i q/kappa
    with given(mi > 0, mj > 0, mk > 0):
        c = -mk * Y / M
        xk_ = kap * Y / M
        xi_ = c - mj * q / kap
        xj_ = c + mi * q / kap
        n, f = mi * mj / kap, kap * mk / M
        return show(mi * xi_**2 + mj * xj_**2 + mk * xk_**2 == n * q**2 + f * Y**2)


@theorem
def the_weights_satisfy_the_matrix_identity():
    # A^T W' A == W entry by entry, with A = [[a, 1], [b, -c]], W = diag(n, f), W' = diag(n2, f2).
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        e11 = n2 * a * a + f2 * b * b
        e12 = n2 * a * 1 + f2 * b * (-c)
        e22 = n2 * 1 * 1 + f2 * c * c
        return show(e11 == n) and show(e12 == 0) and show(e22 == f)


@theorem
def the_entries_lie_in_the_unit_interval():
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a < 1) and show(c < 1) and show(b < 1) and show(b > 0)


@theorem
def the_characteristic_polynomial_of_the_gram_matrix():
    # A^T A has trace F^2 and determinant (det A)^2 = 1, so its eigenvalues solve l^2 - F^2 l + 1.
    # Check det(A^T A - l I) == l^2 - F^2 l + (det A)^2 for a general 2x2 A, then use det A = -1.
    a, b, c, d, lam = [unknown(s) for s in ("a", "b", "c", "d", "lam")]  # A = [[a, b], [c, d]]
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    F2 = a * a + b * b + c * c + d * d
    det = a * d - b * c
    return show((g11 - lam) * (g22 - lam) - g12 * g12 == lam**2 - F2 * lam + det**2)


@theorem
def the_frobenius_square_is_at_most_three():
    # a^2 + b^2 + c^2 <= 2, so F^2 = 1 + a^2 + b^2 + c^2 <= 3, so sigma_1^2 <= phi^2.
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a * a + b * b + c * c <= 2)


# =============================================================================================
# Vector and matrix mechanization (ADR 42). Each claim is written with `vector`, `matrix`, `dot`,
# `cross`, `det`, `@`, and `transpose`, and is checked as the scalar formulas it compiles to.
# Unknowns have plain identifier names only.
# =============================================================================================

# Position vectors in R^3 and their Jacobi differences, kept neutral to the scalar names above.
XI = vector(unknown("XIx"), unknown("XIy"), unknown("XIz"))
XJ = vector(unknown("XJx"), unknown("XJy"), unknown("XJz"))
XK = vector(unknown("XKx"), unknown("XKy"), unknown("XKz"))

QX, QY, QZ = [unknown(s) for s in ("QX", "QY", "QZ")]
YX, YY, YZ = [unknown(s) for s in ("YX", "YY", "YZ")]
QDX, QDY, QDZ = [unknown(s) for s in ("QDX", "QDY", "QDZ")]
YDX, YDY, YDZ = [unknown(s) for s in ("YDX", "YDY", "YDZ")]


@theorem
def the_change_map_on_vectors():
    """q' = Y + (m_j/kappa) q and Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y, as vector
    identities in R^3 with q = x_j - x_i, Y = x_k - (m_i x_i + m_j x_j)/kappa, q' = x_k - x_i,
    Y' = x_j - (m_i x_i + m_k x_k)/kappa'. This is the vector form of the change map, with every
    Cartesian component checked at once."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        qq = XJ - XI
        Yv = XK - (XI * mi + XJ * mj) / kap
        qp = XK - XI
        Yp = XJ - (XI * mi + XK * mk) / kapp
        a = mj / kap
        b = mi * M / (kap * kapp)
        c = mk / kapp
        return show(qp == Yv + qq * a) and show(Yp == qq * b - Yv * c)


@theorem
def the_third_gap_on_vectors():
    """x_k - x_j = Y - (m_i/kappa) q as a vector identity in R^3, the vector form of the third
    gap difference (the norm passage r_jk = |x_k - x_j| stays a joining by reading)."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        qq = XJ - XI
        Yv = XK - (XI * mi + XJ * mj) / kap
        return show(Yv - qq * (mi / kap) == XK - XJ)


@theorem
def the_map_is_A_tensor_I2():
    """The same A acts on each of the two Cartesian components: A (x) I_2 on R^2 x R^2, with
    A = [[a, 1], [b, -c]], sends (q, Y) to (q', Y'). This checks the tensor reading for d = 2."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        A2 = matrix([a, 1, 0, 0], [b, -c, 0, 0], [0, 0, a, 1], [0, 0, b, -c])
        u = vector(QX, YX, QY, YY)
        qpx, qpy = YX + a * QX, YY + a * QY
        Ypx, Ypy = b * QX - c * YX, b * QY - c * YY
        return show(A2 @ u == vector(qpx, Ypx, qpy, Ypy))


@theorem
def the_map_is_A_tensor_I3():
    """The same A acts on each of the three Cartesian components: A (x) I_3 on R^3 x R^3 sends
    (q, Y) to (q', Y'). This checks the tensor reading for d = 3."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        A3 = matrix(
            [a, 1, 0, 0, 0, 0],
            [b, -c, 0, 0, 0, 0],
            [0, 0, a, 1, 0, 0],
            [0, 0, b, -c, 0, 0],
            [0, 0, 0, 0, a, 1],
            [0, 0, 0, 0, b, -c],
        )
        u = vector(QX, YX, QY, YY, QZ, YZ)
        qpx, qpy, qpz = YX + a * QX, YY + a * QY, YZ + a * QZ
        Ypx, Ypy, Ypz = b * QX - c * YX, b * QY - c * YY, b * QZ - c * YZ
        return show(A3 @ u == vector(qpx, Ypx, qpy, Ypy, qpz, Ypz))


@theorem
def the_determinant_is_minus_one_by_matrix():
    """det A = -1 with A built as a matrix: the vector/matrix form of the scalar determinant."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        A = matrix([a, 1], [b, -c])
        return show(det(A) == -1)


@theorem
def the_inverse_map_is_the_swap():
    """A is invertible with A^{-1} = B = [[c, 1], [b, -a]], checked by A @ B = I and B @ A = I as
    matrix identities. This is the rational inverse of the change map."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        A = matrix([a, 1], [b, -c])
        B = matrix([c, 1], [b, -a])

        return show(matrix([1, 0], [0, 1]) == A @ B) and show(matrix([1, 0], [0, 1]) == B @ A)


@theorem
def the_metric_on_vectors_in_the_plane():
    """n |q|^2 + f |Y|^2 = n' |q'|^2 + f' |Y'|^2 for q, Y in R^2, with q' = Y + (m_j/kappa) q and
    Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y. Written with `dot`, this is the polarisation
    step for d = 2: the quadratic form is carried, not read off a scalar component."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        qv, Yv = vector(QX, QY), vector(YX, YY)
        qp, Yp = Yv + qv * a, qv * b - Yv * c
        return show(n * dot(qv, qv) + f * dot(Yv, Yv) == n2 * dot(qp, qp) + f2 * dot(Yp, Yp))


@theorem
def the_metric_on_vectors_in_space():
    """The same carried quadratic form for q, Y in R^3, with `dot`: polarisation for d = 3."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        qv, Yv = vector(QX, QY, QZ), vector(YX, YY, YZ)
        qp, Yp = Yv + qv * a, qv * b - Yv * c
        return show(n * dot(qv, qv) + f * dot(Yv, Yv) == n2 * dot(qp, qp) + f2 * dot(Yp, Yp))


@theorem
def the_metric_identity_as_matrices():
    """A^T W' A = W as one matrix identity, with W = diag(n, f) and W' = diag(n', f'), using
    `transpose`, `@`, and matrix equality. This replaces the entry-by-entry matrix reading."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        A = matrix([a, 1], [b, -c])
        W = matrix([n, 0], [0, f])
        W2 = matrix([n2, 0], [0, f2])
        return show(transpose(A) @ W2 @ A == W)


@theorem
def angular_momentum_is_carried_on_vectors():
    """L = n (q x q.) + f (Y x Y.) equals L' = n' (q' x q.') + f' (Y' x Y.') as a vector identity
    in R^3, using `cross`. The primed positions and velocities are the block map applied to
    (q, Y) and (q., Y.): q' = Y + (m_j/kappa) q, q.' = Y. + (m_j/kappa) q., and likewise. This
    mechanizes the angular-momentum join; the weighted metric identity it rests on is checked
    above."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        qv, Yv = vector(QX, QY, QZ), vector(YX, YY, YZ)
        qd, Yd = vector(QDX, QDY, QDZ), vector(YDX, YDY, YDZ)
        qp, Yp = Yv + qv * a, qv * b - Yv * c
        qdp, Ydp = Yd + qd * a, qd * b - Yd * c
        LHS = cross(qv, qd) * n + cross(Yv, Yd) * f
        RHS = cross(qp, qdp) * n2 + cross(Yp, Ydp) * f2
        return show(LHS == RHS)


@theorem
def inertia_is_the_weighted_square_on_vectors():
    """With the centre at rest, m_i |x_i|^2 + m_j |x_j|^2 + m_k |x_k|^2 = n |q|^2 + f |Y|^2, for
    position vectors in R^3, using `dot`. The position formulas x_k = kappa Y/M,
    x_i = -m_k Y/M - (m_j/kappa) q, x_j = -m_k Y/M + (m_i/kappa) q are supplied; the physical COM
    premise is a hypothesis, and the algebra is checked."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        n, f = mi * mj / kap, kap * mk / M
        qv, Yv = vector(QX, QY, QZ), vector(YX, YY, YZ)
        c0 = Yv * (-mk / M)
        Xk = Yv * (kap / M)
        Xi = c0 - qv * (mj / kap)
        Xj = c0 + qv * (mi / kap)
        LHS = mi * dot(Xi, Xi) + mj * dot(Xj, Xj) + mk * dot(Xk, Xk)
        RHS = n * dot(qv, qv) + f * dot(Yv, Yv)
        return show(LHS == RHS)


@theorem
def the_characteristic_polynomial_by_matrix():
    """det(A^T A - lam I) = lam^2 - F^2 lam + (det A)^2 for a general 2x2 matrix A, written with
    `transpose`, `@`, `det`, and matrix arithmetic. The matrix form of the Gram characteristic
    polynomial identity."""
    a, b, c, d, lam = [unknown(s) for s in ("a", "b", "c", "d", "lam")]
    A = matrix([a, b], [c, d])
    identity = matrix([1, 0], [0, 1])
    F2 = a * a + b * b + c * c + d * d
    return show(det(transpose(A) @ A - identity * lam) == lam**2 - F2 * lam + det(A) ** 2)


@theorem
def the_characteristic_polynomial_of_A_by_matrix():
    """The specialization to A = [[a, 1], [b, -c]]: det(A^T A - lam I) = lam^2 - F^2 lam + 1, since
    (det A)^2 = 1. Written with the matrix operations."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        lam = unknown("lam")
        A = matrix([a, 1], [b, -c])
        identity = matrix([1, 0], [0, 1])
        F2 = 1 + a * a + b * b + c * c
        return show(det(transpose(A) @ A - identity * lam) == lam**2 - F2 * lam + 1)
