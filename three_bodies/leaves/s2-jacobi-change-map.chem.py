"""Exact algebra of the Jacobi change (i,j;k) -> (i,k;j), node S2 of LEAF_B.md.

Joins by reading, not checked by this program:
- Each identity below is on one Cartesian component (scalars). The vector case, plane or space,
  follows because each quantity is a polynomial identity of degree <= 2 in the components, and a
  quadratic form identity in scalars q, Y gives the same identity for dot products.
- Angular momentum L = sum_a w_a u_a x u_a' is preserved because A^T W' A = W as matrices, which is
  the metric identity read as matrix entries (see the md file).
- COM at rest is used only for the moment of inertia identity.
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
        return show(a < 1) and show(c < 1) and show(b < 1) and show(0 < b)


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
