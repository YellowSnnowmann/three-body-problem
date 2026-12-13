"""Lemma s2-validated-segment-floor: exact algebra of the Levi-Civita regularised planar system.

Joins by reading, not checked by this program:
- The Jacobi split q = x2 - x1, Y = x3 - (m1 x1 + m2 x2)/kappa is used as in note 41 and
  `s2-jacobi-change-map.chem.py`. One component is checked (scalars). The planar vector case
  follows because each identity is bilinear in the components.
- Complex arithmetic is written out in real components (w = w1 + i w2, and so on).
- The convergence of the validated step (Gronwall with a mean value form) is NOT shown here.
  It is the named sorry `validated_enclosure_width_tends_to_zero`.
- No source was read. Levi-Civita, KS and Taylor models are textbook, not read here.
"""

from chemlean import *

m1, m2, m3 = [unknown(s) for s in ("m1", "m2", "m3")]
x1, x2, x3 = [unknown(s) for s in ("x1", "x2", "x3")]
s12, s13, s23 = [unknown(s) for s in ("s12", "s13", "s23")]  # s_ij = 1 / r_ij^3
kap = m1 + m2
M = m1 + m2 + m3


@theorem
def pair_acceleration_has_the_third_body_tide():
    """q'' = -kappa s12 q + m3 (s23 (x3-x2) - s13 (x3-x1)), with q = x2 - x1 (one component)."""
    a1 = m2 * s12 * (x2 - x1) + m3 * s13 * (x3 - x1)
    a2 = m1 * s12 * (x1 - x2) + m3 * s23 * (x3 - x2)
    return show(a2 - a1 == -kap * s12 * (x2 - x1) + m3 * (s23 * (x3 - x2) - s13 * (x3 - x1)))


@theorem
def far_body_acceleration_in_jacobi_form():
    """Y'' = -(M/kappa)(m1 s13 (x3-x1) + m2 s23 (x3-x2)); kappa Y'' cleared."""
    a1 = m2 * s12 * (x2 - x1) + m3 * s13 * (x3 - x1)
    a2 = m1 * s12 * (x1 - x2) + m3 * s23 * (x3 - x2)
    a3 = m1 * s13 * (x1 - x3) + m2 * s23 * (x2 - x3)
    kYdd = kap * a3 - (m1 * a1 + m2 * a2)
    return show(kYdd == -M * (m1 * s13 * (x3 - x1) + m2 * s23 * (x3 - x2)))


@theorem
def the_two_arm_coefficients_are_the_reduced_mass():
    """m1 * (m2/kappa) = m2 * (m1/kappa): both arms of the tide carry the same factor."""
    with given(m1 > 0, m2 > 0):
        return show(m1 * (m2 / kap) == m2 * (m1 / kap))


# --- Levi-Civita, planar: q = w^2, dt = |w|^2 dtau, omega = dw/dtau -----------------------------
w1, w2, o1, o2, ep, P1, P2, k = [unknown(s) for s in ("w1", "w2", "o1", "o2", "ep", "P1", "P2", "k")]
N = w1**2 + w2**2


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


W, O, P = (w1, w2), (o1, o2), (P1, P2)
# omega' = (ep/2) w + (1/2) w conj(w)^2 P   (P is the perturbing acceleration of q)
wb2 = cmul(conj(W), conj(W))
pert = cmul(cmul(W, wb2), P)
Op = (ep / 2 * w1 + pert[0] / 2, ep / 2 * w2 + pert[1] / 2)
# ep' = 2 Re(conj(w omega) P)
wo = cmul(W, O)
epp = 2 * cmul(conj(wo), P)[0]


@theorem
def the_energy_constraint_is_conserved():
    """c0 = ep |w|^2 - 2 |omega|^2 + kappa has c0' = 0 identically, not only on c0 = 0."""
    c0p = epp * N + ep * 2 * (w1 * o1 + w2 * o2) - 4 * (o1 * Op[0] + o2 * Op[1])
    return show(c0p == 0)


@theorem
def regularised_equation_gives_the_original_second_derivative():
    """N (q''_reg) - [ (q.qdot) qdot N^2/... ] cleared: N*(2 omega^2 + ep w^2) - 4 Re(conj(w) omega) w omega
    + k w^2 == c0 * w^2, componentwise. With c0 = 0 this is q'' = (q.qdot) qdot - kappa q/|q| + |q|^2 P."""
    om2 = cmul(O, O)
    w2c = cmul(W, W)
    wo_ = cmul(W, O)
    re_wbo = w1 * o1 + w2 * o2  # Re(conj(w) omega)
    c0 = ep * N - 2 * (o1**2 + o2**2) + k
    lhs0 = N * (2 * om2[0] + ep * w2c[0]) - 4 * re_wbo * wo_[0] + k * w2c[0]
    lhs1 = N * (2 * om2[1] + ep * w2c[1]) - 4 * re_wbo * wo_[1] + k * w2c[1]
    return show(lhs0 == c0 * w2c[0]) and show(lhs1 == c0 * w2c[1])


@theorem
def q_second_derivative_with_the_perturbation():
    """q'' = 2 omega^2 + 2 w omega' = 2 omega^2 + ep w^2 + |w|^4 P (componentwise)."""
    om2 = cmul(O, O)
    w2c = cmul(W, W)
    wOp = cmul(W, Op)
    r0 = 2 * om2[0] + 2 * wOp[0]
    r1 = 2 * om2[1] + 2 * wOp[1]
    return show(r0 == 2 * om2[0] + ep * w2c[0] + N**2 * P1) and show(
        r1 == 2 * om2[1] + ep * w2c[1] + N**2 * P2
    )


# --- the auxiliary inverse distance sigma = 1/rho keeps the field polynomial -------------------
sg, d1, d2, e1, e2 = [unknown(s) for s in ("sg", "d1", "d2", "e1", "e2")]


@theorem
def the_inverse_distance_constraint_is_invariant():
    """With c1 = sg^2 |d|^2 - 1 and sg' = -sg^3 (d.e): c1' = -2 sg^2 (d.e) c1. So c1(0)=0 gives c1=0."""
    de = d1 * e1 + d2 * e2
    sgp = -(sg**3) * de
    Np = 2 * de
    c1p = 2 * sg * sgp * (d1**2 + d2**2) + sg**2 * Np
    c1 = sg**2 * (d1**2 + d2**2) - 1
    return show(c1p == -2 * sg**2 * de * c1)


@theorem
def validated_enclosure_width_tends_to_zero():
    """Mean value form plus Gronwall: width_N <= exp(L T) (delta + C h^p T) -> 0. Hand proof in the md."""
    return sorry("validated_enclosure_width_tends_to_zero")


@theorem
def exit_time_enclosure_by_interval_newton():
    """Transversal crossing f' > 0: interval Newton isolates T* and the exit box shrinks. Hand proof."""
    return sorry("exit_time_enclosure_by_interval_newton")


@theorem
def spatial_ks_equations_with_third_body():
    """KS-regularised spatial system with the third body: not written. Form 1 (Cartesian) covers 3D."""
    return sorry("spatial_ks_equations_with_third_body")
