"""Lemma s2-validated-segment-floor: exact algebra of the Levi-Civita regularised planar system.

Joins by reading, not checked by this program:
- J-KS (2026-12-17), for Part G, the spatial KS system with the third body. (1) A rate in
  physical time t is the KS rate over r, as dt/ds = r > 0 (the chain rule). (2) ell, c0 have rate
  0 and c1, c2 have a rate that is a multiple of themselves, so all four stay 0 from a start where
  they are 0, and sg1, sg2 > 0 by continuity: sg_i = 1/rho_i. Then d1 = Y + a x = x3 - x1 and
  d2 = Y - b x = x3 - x2, A = d1/rho1^3, B = d2/rho2^3, so P = m3 (B - A) is the tide and
  -(M/kappa)(m1 A + m2 B) is Y'' (the Jacobi theorems below, one component, the same in each of
  the three). (3) L(u) here is the KS matrix of p1-certified-prefix, row by row, so its lift of a
  start (every pair vector off 0, every velocity with ell = 0) applies. (4) As in Part F: no fixed
  point and a monotone time where r = |u|^2 >= m > d. The field has no division but by kappa.
- The Jacobi split q = x2 - x1, Y = x3 - (m1 x1 + m2 x2)/kappa is used as in note 41 and
  `s2-jacobi-change-map.totum.py`. One component is checked (scalars). The planar vector case
  follows because each identity is bilinear in the components.
- Complex arithmetic is written out in real components (w = w1 + i w2, and so on).
- J-a7 (2026-12-17). The two steps of Parts D and E are a7-section-propagation's general ones:
  (1) `validated_enclosure_width_tends_to_zero` is a7's `validated_enclosure_converges` with
  f the polynomial field of Part A (analytic), the compact tube K of Part E (all gaps above
  d + eta/2 on it, so no collision), the start box of Part B and the horizon T0. (2)
  `exit_time_enclosure_by_interval_newton` is a7's `transversal_first_crossing_enclosure` with
  g = f - S^2, f the crossing function of Part D (a polynomial over Q on the active label
  branch), t* = T*, the first crossing, f'(T*) > 0 and gaps above d on [0, T*] (HYP): its
  bracket is Part D's choice of the last step, and its section box is Part D's exit box. a7's
  own joins J5 to J7 are relied on.
- No source was read. Levi-Civita, KS and Taylor models are textbook, not read here.
"""

from totum import *

# The spatial KS identities of the pair, with any tide (Part G reuses them, J-KS).
_p1 = use("p1-certified-prefix")
# The general validated enclosure and transversal crossing steps (J-a7).
_a7 = use("a7-section-propagation")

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
    """Mean value form plus Gronwall: width_N <= exp(L T) (delta + C h^p T) -> 0. Hand proof in the md.

    A sorry until 2026-12-17. It is a7's `validated_enclosure_converges` for the field of Part A
    on the tube K of Part E (J-a7), and that calls the (E) half of
    b4-f-foundations-validated-tracking: the guarded mean value recursion, checked there, with
    its J1, J2 and J3 (named sorries there)."""
    return _a7.validated_enclosure_converges()


@theorem
def exit_time_enclosure_by_interval_newton():
    """Transversal crossing f' > 0: interval Newton isolates T* and the exit box shrinks. Hand proof.

    A sorry until 2026-12-17. It is a7's `transversal_first_crossing_enclosure` for the crossing
    function of Part D (J-a7). That is now three steps: the bracket (the choice of the last step,
    a7's narrower sorry); interval Newton on it, section 3 of b4-f-foundations-validated-tracking
    (a root by its J5, only one by p1's checked uniqueness, contained in every Newton box and
    halving, checked); and the exit box, w + 2 M d <= eps (checked)."""
    return _a7.transversal_first_crossing_enclosure()


# --- Part G: Kustaanheimo-Stiefel, spatial, with the third body ---------------------------------
# State: u, w in R^4; h; Y, V in R^3; t; sg1, sg2. KS time s, dt/ds = r = |u|^2, x = L(u) u. The
# rates: u' = w, w' = (h/2) u + (r/2) L(u)^T P, h' = 2 (L(u) w).P, Y' = r V,
# V' = -(M/kappa) r (m1 A + m2 B), t' = r, sg_i' = -sg_i^3 d_i.d_i', with d1 = Y + a x,
# d2 = Y - b x, a = m2/kappa, b = m1/kappa, A = d1 sg1^3, B = d2 sg2^3, P = m3 (B - A).
_g1, _g2, _g3 = [unknown(s, above=0) for s in ("m_1", "m_2", "m_3")]
_gk = _g1 + _g2
_gM = _g1 + _g2 + _g3
_u = vector(*(unknown(f"u{n}") for n in (1, 2, 3, 4)))
_w = vector(*(unknown(f"w{n}") for n in (1, 2, 3, 4)))
_Y = vector(*(unknown(f"Y{n}") for n in (1, 2, 3)))
_V = vector(*(unknown(f"V{n}") for n in (1, 2, 3)))
_h, _t, _sg1, _sg2 = unknown("h"), unknown("t"), unknown("sg1"), unknown("sg2")


def _ks_matrix(a):
    """L(u) of p1-certified-prefix, row by row."""
    a1, a2, a3, a4 = a[0], a[1], a[2], a[3]
    return matrix([a1, -a2, -a3, a4], [a2, a1, -a4, -a3], [a3, a4, a1, a2], [a4, -a3, a2, -a1])


def _space(v):
    return vector(v[0], v[1], v[2])


_L = _ks_matrix(_u)
_x = _space(_L @ _u)
_r = norm_squared(_u)
_Lw = _space(_L @ _w)
_ell = _u[3] * _w[0] - _u[2] * _w[1] + _u[1] * _w[2] - _u[0] * _w[3]
_J = matrix([0, 0, 0, -1], [0, 0, 1, 0], [0, -1, 0, 0], [1, 0, 0, 0])
_d1 = _Y + _x * (_g2 / _gk)
_d2 = _Y - _x * (_g1 / _gk)
_d1dot = _V * _r + _Lw * (2 * _g2 / _gk)
_d2dot = _V * _r - _Lw * (2 * _g1 / _gk)
_A = _d1 * _sg1**3
_B = _d2 * _sg2**3
_tide = (_B - _A) * _g3
_tide4 = vector(_tide[0], _tide[1], _tide[2], 0)
_ks_rates = (
    [(_u[n], _w[n]) for n in range(4)]
    + [(_w[n], (_u * (_h / 2) + (transpose(_L) @ _tide4) * (_r / 2))[n]) for n in range(4)]
    + [(_h, 2 * dot(_Lw, _tide))]
    + [(_Y[n], _r * _V[n]) for n in range(3)]
    + [(_V[n], ((_A * _g1 + _B * _g2) * (-_gM * _r / _gk))[n]) for n in range(3)]
    + [(_t, _r)]
    + [(_sg1, -(_sg1**3) * dot(_d1, _d1dot)), (_sg2, -(_sg2**3) * dot(_d2, _d2dot))]
)
_c0 = _h * _r - 2 * norm_squared(_w) + _gk
_c1 = _sg1**2 * norm_squared(_d1) - 1
_c2 = _sg2**2 * norm_squared(_d2) - 1


@theorem
def the_spatial_ks_pair_lands_in_space_and_the_far_gaps_move_as_written():
    """L(u) u has fourth entry 0, so x is its first three. Along the rates, d1 = Y + a x moves at
    r V + 2 a L(u) w and d2 = Y - b x at r V - 2 b L(u) w (x moves at 2 L(u) w in KS time)."""
    lands = show((_L @ _u)[3] == 0)
    moves = all(
        show(change(_d1[m], _ks_rates) == _d1dot[m])
        and show(change(_d2[m], _ks_rates) == _d2dot[m])
        for m in range(3)
    )
    return lands and moves


@theorem
def the_four_constraints_are_kept_with_the_third_body():
    """Along the spatial rates with the tide of the third body: ell' = 0, c0' = 0, and
    c_i' = -2 sg_i^2 (d_i.d_i') c_i for c_i = sg_i^2 |d_i|^2 - 1, for every state, not only where
    they are 0."""
    return (
        show(change(_ell, _ks_rates) == 0)
        and show(change(_c0, _ks_rates) == 0)
        and show(change(_c1, _ks_rates) == -2 * _sg1**2 * dot(_d1, _d1dot) * _c1)
        and show(change(_c2, _ks_rates) == -2 * _sg2**2 * dot(_d2, _d2dot) * _c2)
    )


@theorem
def the_spatial_ks_system_is_newton_for_the_pair_and_the_far_body():
    """Off a collision (r > 0), in physical time (each rate over r): the pair has
    x'' = -kappa x/r^3 + P + (c0 x + 4 ell L(u) J w)/r^3, so x'' = -kappa x/|x|^3 + P where
    ell = c0 = 0; the far body has Y' = V and Y'' = -(M/kappa)(m1 A + m2 B); and t' = r."""
    LJw = _space(_L @ (_J @ _w))
    with given(_r > 0):
        pair = True
        for m in range(3):
            v = change(_x[m], _ks_rates) / _r
            a = change(v, _ks_rates) / _r
            rest = (_c0 * _x[m] + 4 * _ell * LJw[m]) / _r**3
            pair = pair and show(a == -_gk * _x[m] / _r**3 + _tide[m] + rest)
        far = all(
            show(change(_Y[m], _ks_rates) / _r == _V[m])
            and show(change(_V[m], _ks_rates) / _r == -(_gM / _gk) * (_g1 * _A[m] + _g2 * _B[m]))
            for m in range(3)
        )
        return pair and far and show(change(_t, _ks_rates) == _r)


@theorem
def spatial_ks_equations_with_third_body():
    """The KS-regularised spatial system with the third body (Part G of the md): written above,
    with no division but by kappa. Checked: the pair lands in space, the far gaps move as
    written, the four constraints ell, c0, c1, c2 are kept, and the system is Newton for the
    pair with the tide and for the far body, with t' = r; the pair identities and the lift of a
    start are p1-certified-prefix's; the tide and Y'' in Jacobi form are the two theorems at the
    top. Joined by reading: J-KS. A sorry until 2026-12-17. Form 1 (Cartesian) covers 3D too."""
    return (
        the_spatial_ks_pair_lands_in_space_and_the_far_gaps_move_as_written()
        and the_four_constraints_are_kept_with_the_third_body()
        and the_spatial_ks_system_is_newton_for_the_pair_and_the_far_body()
        and _p1.spatial_kustaanheimo_stiefel_identities()
        and pair_acceleration_has_the_third_body_tide()
        and far_body_acceleration_in_jacobi_form()
    )
