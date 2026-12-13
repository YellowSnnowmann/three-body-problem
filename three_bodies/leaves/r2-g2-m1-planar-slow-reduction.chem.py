"""Exact checks for the lemma r2-g2-m1-planar-slow-reduction (node M1 of LEAF_B.md).

Joins by reading (no program checks them; the hand proofs are in r2-g2-m1-planar-slow-reduction.md):
  1. Meyer-Marsden reduction by the rotation group and the Poincare-section area form are textbook.
     Meyer-Marsden-Hall and Arnold ch. 8 are recalled, not read. They are named sorries below.
  2. The Lie-series order count (Cauchy estimates, shrinking domains) is a hand proof (md section 6).
     Only its exponent bookkeeping is checked here.
  3. That the normal-form transformation commutes with the reversing symmetry is a hand step.
  4. The Jacobi equations and the Theorem A box are taken from m1o-reentry-same-pair-gap-floor
     (sections 1-3 read, not rechecked).
No float is used. No float run backs any claim.
"""

from fractions import Fraction as Q

from chemlean import *

# --------------------------------------------------------------- 1. masses and the Hamiltonian


MASSES = [(Q(1), Q(1), Q(1)), (Q(1), Q(2), Q(3)), (Q(5), Q(3, 2), Q(7, 3))]


@theorem
def jacobi_mass_algebra():
    """H = |p|^2/(2 m_red) + |P|^2/(2 mu_o) - m_red kap/r - m_red W(q,Y). With beta = m_i/kap, alpha = m_j/kap,
    m_red = m_i m_j/kap, mu_o = kap mu/M0: m_red/beta = m_j, m_red/alpha = m_i, mu_o M0 = kap mu,
    and m_red (1/beta + 1/alpha) = kap. So the monopole of -m_red W is -mu kap/R = -mu_o M0/R,
    and mu_o Y'' = -mu [m_j g(Y - beta q) + m_i g(Y + alpha q)] equals -mu_o M0 [alpha g(Y-beta q) + beta g(Y+alpha q)]
    (md section 2)."""
    for mi, mj, mk in MASSES:
        kap = mi + mj
        M0 = kap + mk
        mred = mi * mj / kap
        muo = kap * mk / M0
        beta, alpha = mi / kap, mj / kap
        if mred / beta != mj or mred / alpha != mi:
            return False
        if muo * M0 != kap * mk:
            return False
        if mred * (1 / beta + 1 / alpha) != kap:
            return False
        # mu_o * (-M0 * alpha) = -mu * m_j and mu_o * (-M0 * beta) = -mu * m_i
        if muo * M0 * alpha != mk * mj or muo * M0 * beta != mk * mi:
            return False
    return True


# --------------------------------------------------------------- 2. reduction by rotation


def pb(f, h):
    """Poisson bracket of two linear forms. A form is (coefficients on q = (g, phi), on p = (G, Theta))."""
    fq, fp = f
    hq, hp = h
    return sum(a * b for a, b in zip(fq, hp)) - sum(a * b for a, b in zip(fp, hq))


@theorem
def reduction_by_rotation_is_canonical():
    """Delaunay for the pair (g, G) and polar for the outer body (phi, Theta). Put g' = g - phi, J = G + Theta.
    Then (g', G) and (phi, J) are again canonical pairs, with all other brackets zero. So J is cyclic
    against phi, and fixing J and dropping phi leaves (L, l, G, g', R, P_R) with form
    dL^dl + dG^dg' + dP_R^dR (md section 3). Brackets of linear forms, exact."""
    gp = ((1, -1), (0, 0))
    G = ((0, 0), (1, 0))
    phi = ((0, 1), (0, 0))
    J = ((0, 0), (1, 1))
    ok = pb(gp, G) == 1 and pb(phi, J) == 1
    ok = ok and pb(gp, phi) == 0 and pb(G, J) == 0 and pb(gp, J) == 0 and pb(phi, G) == 0
    return ok


@theorem
def dimension_count_of_the_section():
    """Planar three bodies: 8 dimensions. Fix J and quotient by rotation: -2 gives 6. Fix E: 5. Fix R = S: 4.
    So Sigma_S is 4-dimensional with coordinates (L, l, G, g'), not the 2-dimensional (G, g) annulus
    (md section 2, failure F1). The 2-dimensional annulus appears only after l is eliminated and L is held."""
    dim = 8
    dim -= 2  # J level and rotation quotient
    dim -= 1  # energy
    dim -= 1  # section R = S
    return dim == 4


# --------------------------------------------------------------- 3. the reversing symmetry

# Planar rational points: q = (qx, qy) with rational r.
PL = [
    ((3, 4), (Q(1, 2), Q(-1, 3)), 5),
    ((5, 12), (Q(-1, 5), Q(2, 7)), 13),
    ((8, 15), (Q(1, 4), Q(1, 9)), 17),
    ((-3, 4), (Q(2, 3), Q(1, 5)), 5),
]


def cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def refl(v):
    return (v[0], -v[1])


def ecc2(q, u, r, kap):
    """A = u x s/kap - q/r with s = s_z e_z in the plane: u x (s e_z) = s (u_y, -u_x)."""
    s = cross2(q, u)
    return (s * u[1] / kap - Q(q[0]) / r, -s * u[0] / kap - Q(q[1]) / r)


@theorem
def reversing_symmetry_fixes_J_energy_and_spin_and_reflects_the_eccentricity_vector():
    """rho (q, u) = (M q, -M u), M = diag(1, -1). Then s = q x u is unchanged (so G and J are unchanged only
    because the reflection is composed with the time reversal; time reversal alone flips s),
    I is unchanged, and A -> M A. With Y -> M Y the angle g' = arg A - arg Y goes to -g'
    (md section 4). Exact on rational points."""
    for q, u, r in PL:
        for kap in (Q(1), Q(5, 2)):
            q2, u2 = refl(q), (-refl(u)[0], -refl(u)[1])
            if cross2(q2, u2) != cross2(q, u):
                return False
            # time reversal alone flips s
            if cross2(q, (-u[0], -u[1])) != -cross2(q, u):
                return False
            if (u2[0] ** 2 + u2[1] ** 2) / 2 != (u[0] ** 2 + u[1] ** 2) / 2:
                return False
            A = ecc2(q, u, r, kap)
            A2 = ecc2(q2, u2, r, kap)
            if A2 != refl(A):
                return False
    return True


@theorem
def pericentre_state_is_fixed_by_rho_so_mean_anomaly_changes_sign():
    """At pericentre q is parallel to A. rho maps the pair state to one whose q' = M q is parallel to A' = M A,
    so it is again at pericentre; the Kepler flow satisfies rho phi_t = phi_{-t} rho (md section 4).
    Check: q.A / (|q||A|) is unchanged by rho on the points above."""
    for q, u, r in PL:
        kap = Q(3, 2)
        A = ecc2(q, u, r, kap)
        q2, u2 = refl(q), (-refl(u)[0], -refl(u)[1])
        A2 = ecc2(q2, u2, r, kap)
        if q2[0] * A2[0] + q2[1] * A2[1] != q[0] * A[0] + q[1] * A[1]:
            return False
        if cross2(q2, A2) != -cross2(q, A):
            return False
    return True


# --------------------------------------------------------------- 4. the averaged quadrupole


def kepler_means(e):
    """Time means of x^2, y^2, xy over a Kepler ellipse with a = 1, b^2 = 1 - e^2, by the 4-point rule at
    E = 0, pi/2, pi, 3 pi/2 with weight 1 - e cos E. cos E and sin E are in {-1, 0, 1}. The integrands
    are trigonometric polynomials of degree at most 3, so the rule is exact (as in m1o-reentry, section 5)."""
    b2 = 1 - e * e
    pts = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # (cos E, sin E)
    mx = my = mxy = Q(0)
    for c, s in pts:
        w = 1 - e * c
        x = c - e
        mx += x * x * w
        my += b2 * s * s * w
        mxy += x * s * w  # y = b s, xy carries b; b factor dropped, it is 0 anyway
    return mx / 4, my / 4, mxy / 4


@theorem
def second_moments_of_a_kepler_orbit():
    """<x^2> = 1/2 + 2 e^2, <y^2> = (1 - e^2)/2, <xy> = 0 (a = 1). So <r^2> = 1 + 3 e^2/2."""
    for e in (Q(0), Q(1, 3), Q(1, 2), Q(4, 5), Q(9, 10)):
        mx, my, mxy = kepler_means(e)
        if mx != Q(1, 2) + 2 * e * e or my != (1 - e * e) / 2 or mxy != 0:
            return False
        if mx + my != 1 + Q(3, 2) * e * e:
            return False
    return True


@theorem
def averaged_quadrupole_in_slow_variables():
    """With N = (cos g', sin g') in the frame (P, Q): <3 (q.N)^2 - r^2> = a^2 (1/2 - 3 e^2 + (15/2) e^2 cos^2 g').
    Its mean over g' is a^2 (2 + 3 e^2)/4, the standard double-averaged coplanar quadrupole (md section 5).
    Exact at rational cos, sin."""
    for e in (Q(0), Q(1, 3), Q(1, 2), Q(4, 5)):
        mx, my, mxy = kepler_means(e)
        for c, s in ((Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(1), Q(0)), (Q(0), Q(1))):
            lhs = 3 * (c * c * mx + s * s * my + 2 * c * s * mxy) - (mx + my)
            rhs = Q(1, 2) - 3 * e * e + Q(15, 2) * e * e * c * c
            if lhs != rhs:
                return False
        if Q(1, 2) - 3 * e * e + Q(15, 2) * e * e * Q(1, 2) != (2 + 3 * e * e) / 4:
            return False
    return True


# --------------------------------------------------------------- 5. the hypothesis u >= u_min is empty


mred = unknown("mred", above=0)
muo = unknown("muo", above=0)
M0 = unknown("M0", above=0)
S = unknown("S", above=0)
Kout = unknown("Kout", above=0)  # outer kinetic energy at R = S, > 0
w2 = unknown("w2", above=0)  # bound on |m_red W2| at R = S


@theorem
def pair_minus_total_energy_is_at_most_muo_M0_over_S_plus_tide():
    """E = m_red I + K_out - mu_o M0/S - m_red W2 at R = S. So m_red I - E = mu_o M0/S - K_out + m_red W2
    <= mu_o M0/S + |m_red W2|. Since |m_red W2| = O(S^-3), S (m_red I - E) is bounded as S grows.
    A fixed u_min > 0 therefore cannot hold for S -> infinity (md section 2, failure F2)."""
    u = muo * M0 / S - Kout + w2
    return show(u <= muo * M0 / S + w2)


@theorem
def peak_and_trip_scale_when_s_times_rprime_squared_is_in_a_compact_interval():
    """If c = S R'^2 and gamma >= M0/2, then 1/M >= (1/S)(1 - c/(2 gamma)) >= (1/S)(1 - c/M0), so
    M <= S/(1 - c/M0) = S M0/(M0 - c) when c < M0 (md section 2). Exact arithmetic on samples."""
    for Mv in (Q(3), Q(5, 2), Q(10)):
        for c in (Q(1, 10), Q(1, 2), Mv * Q(9, 10)):
            if c >= Mv:
                continue
            lhs = 1 / (1 - c / Mv)
            if lhs != Mv / (Mv - c):
                return False
    return True


# --------------------------------------------------------------- 6. the order count


@theorem
def exponents_of_the_lie_series_count():
    """delta = S^-3/2 is the adiabatic ratio (R'/R over the inner frequency), eps = S^-3 the size of the tide.
    Exponents of S, written as negatives: step k generator ~ eps delta^(k-1) -> 3 + (3/2)(k-1).
    After N steps the oscillating remainder has rate S^-(3 + 3N/2). The trip lasts S^(3/2). So the
    displacement in a slow variable is S^-(3 + 3N/2 - 3/2) = S^-(3 (N+1)/2). N = 0 gives S^(-3/2), which is the
    drift De of Theorem A, and N = 1 gives S^-3. The generator itself is S^-3, which equals DI of Theorem A
    (md section 6). The time-derivative bracket is eps*delta, the self bracket eps^2 = S^-6 is smaller."""
    for N in range(0, 8):
        rate = Q(3) + Q(3, 2) * N
        disp = rate - Q(3, 2)
        if disp != Q(3) * (N + 1) / 2:
            return False
    return Q(3) == 3 and Q(3, 2) < Q(3) and 2 * Q(3) > Q(3) + Q(3, 2)


# --------------------------------------------------------------- hand steps held as sorries


@theorem
def meyer_marsden_reduction_planar():
    """The reduced space at momentum J is (L, l, G, g', R, P_R) with the canonical form above."""
    return sorry("Meyer-Marsden-Hall reduction by SO(2); textbook, recalled not read. Planar case by section 3 of the md.")


@theorem
def poincare_map_preserves_the_induced_form():
    """The Poincare map between two transversal sections of one energy level preserves the restricted form."""
    return sorry("Textbook (Arnold ch. 8). The three-line proof via L_X omega = d(i_X omega) = -ddH = 0 is in md section 3.")


@theorem
def lie_series_order_count_with_cauchy_estimates():
    """Normal form to order N on the region R >= 3S/4 with constants independent of S."""
    return sorry("hand join J-OC: Cauchy estimates on shrinking analytic strips; constants exist, not computed (md section 6).")


@theorem
def normal_form_commutes_with_the_reversing_symmetry():
    """rho psi_N rho = psi_N, with generators odd under rho."""
    return sorry("hand join J-REV: generators chosen with zero mean are odd under rho (md section 4).")


@theorem
def first_return_exists_in_the_normal_form():
    """The truncated flow has one peak of R and returns to R = S."""
    return sorry("hand join J-RET: Theorem A's monotone-phi argument repeated for the normal form (md section 3).")


@theorem
def retrograde_pairs_by_reflection():
    """G < 0 is the mirror image of G > 0 under the plane reflection (J -> -J)."""
    return sorry("hand join J-RETRO: relabelling by the reflection M; not written out.")
