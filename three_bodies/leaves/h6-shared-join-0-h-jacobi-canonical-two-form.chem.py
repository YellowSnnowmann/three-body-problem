"""Exact finite checks for the shared join h6-shared-join-0-h-jacobi-canonical-two-form
(see the .md beside this file).

The shared join is the linear-algebra identity behind JAC: for an invertible matrix S the
position change y -> Q = S y, with the inverse-transpose momentum change p -> P = S^{-T} p,
leaves the canonical two-form sum_i dy_i ^ dp_i unchanged.  Hence the Jacobi coordinates
(q, u) and (Y, Pi) are canonical pairs with zero cross bracket.

The hand proof (the .md) is the general coefficient identity

    sum_i d(S y)_i ^ d(S^{-T} p)_i = sum_i dy_i ^ dp_i,

which is one line for every dimension and every invertible S.  This program checks only
finite exact algebra:

  * the coefficient identity for the non-shear matrix [[1,1],[1,2]] (determinant one);
  * the determinant of the Jacobi position matrix, with the centre-of-mass row, equals one;
  * the inverse-transpose momenta reproduce the inertial momenta, S^T P = p, for the
    Jacobi matrix with the physical mass fractions alpha = m1/(m1+m2), beta = 1 - alpha;
  * the physical identification: the first two inverse-transpose components are the
    Jacobi relative momenta mu12 qdot and mu3 Ydot.

It checks no exterior derivative, wedge product or infinite-dimensional statement; those are
the hand proof.  No float is used, and there is no sorry.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_non_shear_change_preserves_the_canonical_two_form():
    """For S = [[1,1],[1,2]] (determinant one, not a shear), S^{-T} = S^{-1} =
    [[2,-1],[-1,1]].  With Q = S y and P = S^{-T} p, the coefficients of the transformed
    two-form sum_i dQ_i ^ dP_i are

      dy1 ^ dp1: 1*2 + 1*(-1) = 1,      dy1 ^ dp2: 1*(-1) + 1*1 = 0,
      dy2 ^ dp1: 1*2 + 2*(-1) = 0,      dy2 ^ dp2: 1*(-1) + 2*1 = 1.

    So the form is sum_j dy_j ^ dp_j, unchanged.  This is a general invertible S, not the
    consumer's Jacobi matrix; the hand proof covers every S."""
    return (
        show(1 * 2 + 1 * (-1) == 1)
        and show(1 * (-1) + 1 * 1 == 0)
        and show(1 * 2 + 2 * (-1) == 0)
        and show(1 * (-1) + 2 * 1 == 1)
    )


@theorem
def a_shear_change_preserves_the_canonical_two_form():
    """For the shear S = [[1,t],[0,1]], S^{-T} = [[1,0],[-t,1]].  The cross coefficients
    cancel: t dy2 ^ dp1 from the first term and -t dy2 ^ dp1 from the second.  The diagonal
    coefficients are one, so the canonical form is unchanged for every t."""
    t = unknown("t")
    return (
        show(1 * 1 == 1)
        and show(1 * 0 == 0)
        and show(t * 1 + 1 * (-t) == 0)
        and show(t * 0 + 1 * 1 == 1)
    )


@theorem
def the_jacobi_centre_of_mass_matrix_has_determinant_one():
    """The position matrix of the full Jacobi change, including the centre-of-mass row, is

        S = [[-1, 1, 0], [-alpha, -beta, 1], [m1/M, m2/M, m3/M]],

    with alpha = m1/(m1+m2), beta = m2/(m1+m2), M = m1+m2+m3.  Its determinant is
    one.  Expanding along the first row (S13 = 0) gives

        det S = (beta m3 + m2 + alpha m3 + m1) / M = ((alpha+beta) m3 + m1 + m2) / M = 1.

    Hence S is invertible for every positive choice of masses, and the change is a genuine
    linear coordinate change."""
    m1, m2, m3 = (unknown(v) for v in ("m1", "m2", "m3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2 + m3
        kap = m1 + m2
        alpha = m1 / kap
        beta = m2 / kap
        s11, s12, s13 = -1, 1, 0
        s21, s22, s23 = -alpha, -beta, 1
        s31, s32, s33 = m1 / M, m2 / M, m3 / M
        det = (
            s11 * (s22 * s33 - s23 * s32)
            - s12 * (s21 * s33 - s23 * s31)
            + s13 * (s21 * s32 - s22 * s31)
        )
        return show(det == 1) and show(alpha + beta == 1)


@theorem
def the_inverse_transpose_momenta_reproduce_the_inertial_momenta():
    """The physical Jacobi momenta are the inverse-transpose components of the inertial
    momenta p_i = m_i v_i.  Write

        P1 = -beta p1 + alpha p2,
        P2 = ((m1+m2) p3 - m3 (p1+p2)) / M,
        P3 = p1 + p2 + p3,

    with alpha = m1/(m1+m2), beta = m2/(m1+m2), M = m1+m2+m3.  Then S^T P = p, that is

        -P1 - alpha P2 + (m1/M) P3 = p1,
         P1 - beta  P2 + (m2/M) P3 = p2,
                    P2 + (m3/M) P3 = p3.

    A matrix T with S^T T = I is S^{-T}, so P = S^{-T} p: this is the inverse-transpose
    momentum change, checked exactly for the Jacobi S."""
    m1, m2, m3, p1, p2, p3 = (unknown(v) for v in ("m1", "m2", "m3", "p1", "p2", "p3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2 + m3
        kap = m1 + m2
        alpha = m1 / kap
        beta = m2 / kap
        P1 = -beta * p1 + alpha * p2
        P2 = (kap * p3 - m3 * (p1 + p2)) / M
        P3 = p1 + p2 + p3
        return (
            show(-P1 - alpha * P2 + (m1 / M) * P3 == p1)
            and show(P1 - beta * P2 + (m2 / M) * P3 == p2)
            and show(P2 + (m3 / M) * P3 == p3)
        )


@theorem
def the_jacobi_momenta_are_the_relative_velocities_times_the_reduced_masses():
    """With p_i = m_i v_i and qdot = v2-v1, Ydot = v3 - (alpha v1 + beta v2), the first two
    inverse-transpose components are the Jacobi relative momenta:

        P1 = mu12 qdot,   mu12 = m1 m2/(m1+m2),
        P2 = mu3  Ydot,   mu3  = m3 (m1+m2)/M.

    So P1 and P2 are the inner and outer canonical momenta u and Pi = rho V of the consumer,
    and the canonical-pair conclusion applies to them."""
    m1, m2, m3, v1, v2, v3 = (unknown(v) for v in ("m1", "m2", "m3", "v1", "v2", "v3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2 + m3
        kap = m1 + m2
        alpha = m1 / kap
        beta = m2 / kap
        p1, p2, p3 = m1 * v1, m2 * v2, m3 * v3
        P1 = -beta * p1 + alpha * p2
        P2 = (kap * p3 - m3 * (p1 + p2)) / M
        mu12 = m1 * m2 / kap
        mu3 = m3 * kap / M
        qdot = v2 - v1
        Ydot = v3 - (alpha * v1 + beta * v2)
        return show(mu12 * qdot == P1) and show(mu3 * Ydot == P2)


@theorem
def the_outer_kinetic_scale_is_rho():
    """In note 95's units (length d, time sqrt(d^3/(G(m1+m2))), energy G m1 m2/d) the outer
    velocity unit squared is G(m1+m2)/d.  The reduced mass mu3 = m3(m1+m2)/M times that,
    divided by the energy unit, is

        mu3 (m1+m2)/(m1 m2) = m3 (m1+m2)^2 / (M m1 m2) = gamma/(K nu) = rho,

    with gamma = m3/(m1+m2), K = M/(m1+m2), nu = m1 m2/(m1+m2)^2.  So the outer kinetic term
    is rho |V|^2/2 and the conjugate momentum to Y is rho V, the consumer's Pi."""
    m1, m2, m3 = (unknown(v) for v in ("m1", "m2", "m3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2 + m3
        kap = m1 + m2
        gamma = m3 / kap
        K = M / kap
        nu = m1 * m2 / kap**2
        rho = gamma / (K * nu)
        mu3 = m3 * kap / M
        coefficient = mu3 * kap / (m1 * m2)
        return show(coefficient == rho)


@theorem
def a_singular_change_has_no_inverse_transpose_momenta():
    """Invertibility is not decoration: S = diag(1,0) has determinant zero, so S^{-T} does
    not exist.  The position change (y1,y2) -> (y1,0) loses y2 and cannot be completed by
    any momentum change to a canonical map.  The hand proof uses S^{-1}, so the hypothesis is
    necessary."""
    return show(Fraction(1) * Fraction(0) - Fraction(0) * Fraction(0) == 0)
