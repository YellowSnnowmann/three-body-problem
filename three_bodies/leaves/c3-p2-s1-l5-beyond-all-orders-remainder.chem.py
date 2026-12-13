"""Exact checks for c3-p2-s1-l5-beyond-all-orders-remainder.md (lemma l5 of strategy S1, core c3-p2).

Round 2 of this leaf. Checked here, in exact algebra, no float:
  1. The Legendre weights of the averaged tide: sum_i m_i (-beta_i)^l is m, 0, mu, mu (1 - 3 m1 m2 / m^2)
     for l = 0, 1, 2, 4, and kappa_4 = 1 - 3 m1 m2 / m^2 >= 1/4 (md section 3, Prop. S).
  2. The order table of the S^(-1/2) ladder at fixed section data d (md section 2): which orders are
     purely secular, which are purely oscillatory, and that order 8 holds the secular hexadecapole AND a
     tangential (torque) boundary term of the quadrupole.
  3. On the circular magic-angle family: the zero-mean phase primitive of the quadrupole, the mean
     <P_4> = -7/48, the tangential derivative at a_7 = 0, and an exact point where a_4 = a_5 = a_6 = a_7 =
     a_8 = 0 (md section 4). This refutes "the circular magic angle dies at a_8" once h != 0.
  4. Kept from round 1: the branch points of the parabolic time law, and the direction of the lemma's
     final inequality (it bounds S/a from above).
Joins by reading (no program checks them): see the markdown file, top.
"""

from fractions import Fraction as Q

from chemlean import *


# ---------------------------------------------------------------- 1. Legendre weights (Prop. S)


@theorem
def the_legendre_weights_of_the_two_inner_bodies():
    """W = -m3 sum_i m_i (1/|Y + beta_i q| - 1/R), beta_1 = m2/m, beta_2 = -m1/m.  The l-th Legendre term
    carries w_l = sum_i m_i (-beta_i)^l.  Times m^l (to clear denominators):
    l = 0: m;  l = 1: 0 (no dipole);  l = 2: m1 m2 m (= mu m^2 with mu = m1 m2 / m);
    l = 4: m1 m2 (m^3 - 3 m1 m2 m) (= mu m^4 (1 - 3 m1 m2 / m^2))."""
    m1, m2 = unknown("m1"), unknown("m2")
    m = m1 + m2

    def w_scaled(l):  # m^l * w_l
        return m1 * (-m2) ** l + m2 * (m1) ** l

    return (
        show(w_scaled(0) == m)
        and show(w_scaled(1) == 0)
        and show(w_scaled(2) == m1 * m2 * m)
        and show(w_scaled(4) == m1 * m2 * (m**3 - 3 * m1 * m2 * m))
    )


@theorem
def kappa_4_is_at_least_a_quarter():
    """kappa_4 = 1 - 3 m1 m2 / m^2 >= 1/4  iff  4 m^2 - 12 m1 m2 >= m^2  iff  3 (m1 - m2)^2 >= 0."""
    m1, m2 = unknown("m1"), unknown("m2")
    m = m1 + m2
    identity = show((4 * (m**2 - 3 * m1 * m2) - m**2) == 3 * (m1 - m2) ** 2)
    return identity and show(3 * (m1 - m2) ** 2 >= 0)


@theorem
def the_secular_coefficients_never_all_vanish():
    """Prop. S: for every bound inner Kepler orbit, positive inner masses and direction N, some
    kappa_l <|q|^l P_l(q^.N)> (l >= 2) is non-zero.  Proof in md section 3: if all vanish, the averaged
    tide Phi(R) along the ray is 0 for large R; it is real analytic off the at most two radii where the
    ray meets the orbit curves -beta_i O; at the largest such radius Phi -> +infinity (log), and if there is
    none Phi -> -infinity as R -> 0.  The algebraic inputs are the weights above.  The analytic inputs are
    standard and not programmed."""
    return sorry(
        "H-RA: a parameter integral of a function holomorphic in R, uniformly over the compact orbit, is real analytic "
        "in R; plus the lower bound int dt / (eps + w |t - t*|) >= (2/w) log(1 + w tau / eps) near a crossing. "
        "Standard real analysis, hand proof in md section 3, not program-checked."
    )


# ---------------------------------------------------------------- 2. Order table of the ladder


def _ladder_terms(kmax):
    """Pieces that can reach F_p2 = S F(0) at order S^(-k/2), first order in the tide, monopole parabola.
    secular l-pole: k = 2 l (l >= 2).  Oscillatory l-pole: first boundary step radial (+3) or tangential (+4),
    then a further steps of +3, b of +4, i of +2 (v and h^2/R corrections).  Returned as a dict k -> set."""
    out = {k: set() for k in range(kmax + 1)}
    for l in range(2, kmax // 2 + 1):
        if 2 * l <= kmax:
            out[2 * l].add(("sec", l))
        for first, step in (("rad", 3), ("tan", 4)):
            for a in range(0, kmax):
                for b in range(0, kmax):
                    for i in range(0, kmax):
                        k = 2 * l + step + 3 * a + 4 * b + 2 * i
                        if k <= kmax:
                            nrad = a + (1 if first == "rad" else 0)
                            out[k].add(("osc", l, first, nrad % 2))
    return out


@theorem
def orders_4_5_6_are_phase_free_and_5_is_empty():
    t = _ladder_terms(14)
    return t[4] == {("sec", 2)} and t[5] == set() and t[6] == {("sec", 3)}


@theorem
def order_7_is_the_radial_quadrupole_boundary_term_only():
    t = _ladder_terms(14)
    return t[7] == {("osc", 2, "rad", 1)}


@theorem
def order_8_holds_the_hexadecapole_and_the_tangential_quadrupole_term():
    """The S^-4 coefficient of S F(0) is NOT the secular hexadecapole alone: the first boundary term of the
    quadrupole has a tangential part (h / S) . grad, of relative size h / (nu S^2), which lands at k = 8."""
    t = _ladder_terms(14)
    return t[8] == {("sec", 4), ("osc", 2, "tan", 0)}


@theorem
def odd_orders_are_purely_oscillatory_with_an_odd_number_of_radial_steps():
    t = _ladder_terms(30)
    ok = True
    for k in range(31):
        for piece in t[k]:
            if k % 2 == 1:
                ok = ok and piece[0] == "osc" and piece[3] == 1
            elif piece[0] == "osc":
                ok = ok and piece[3] == 0
    return ok


@theorem
def even_orders_from_10_on_mix_secular_and_oscillatory_terms():
    t = _ladder_terms(30)
    return all(any(p[0] == "osc" for p in t[k]) for k in range(8, 31, 2)) and all(
        any(p[0] == "sec" for p in t[k]) for k in range(4, 31, 2)
    )


# ---------------------------------------------------------------- 3. Circular magic angle


@theorem
def the_quadrupole_phase_primitive_on_a_circular_orbit():
    """q^ = c u1 + s u2 (c = cos th, s = sin th), N1 = N.u1, N2 = N.u2.  The oscillating part of
    P_2(q^.N) = (3 x^2 - 1)/2 is P2osc = 3 (N1 c + N2 s)^2 / 2 - 3 (N1^2 + N2^2) / 4 (on c^2 + s^2 = 1).
    g = Im[e^{2 i th} (N1 - i N2)^2] = sin2 (N1^2 - N2^2) - 2 N1 N2 cos2, dg/dth = 2 cos2 (N1^2 - N2^2) + 4 N1 N2 sin2,
    with cos2 = c^2 - s^2, sin2 = 2 c s.  Claim: P2osc - (3/8) dg/dth = (3/4)(N1^2 + N2^2)(c^2 + s^2 - 1)."""
    c, s, n1, n2 = (unknown(x) for x in ("c", "s", "N1", "N2"))
    cos2, sin2 = c**2 - s**2, 2 * c * s
    p2osc = 3 * (n1 * c + n2 * s) ** 2 / 2 - 3 * (n1**2 + n2**2) / 4
    dg = 2 * cos2 * (n1**2 - n2**2) + 4 * n1 * n2 * sin2
    return show(p2osc - Q(3, 8) * dg - Q(3, 4) * (n1**2 + n2**2) * (c**2 + s**2 - 1) == 0)


@theorem
def the_mean_of_P4_on_the_circular_magic_angle():
    """x = rho cos(phi) with rho^2 = 1 - cos^2 i = 2/3 over the inner circle; <cos^2> = 1/2, <cos^4> = 3/8 (Wallis).
    <P_4> = (35 <x^4> - 30 <x^2> + 3) / 8 = -7/48, as P_4(0) P_4(1/sqrt 3) = (3/8)(-7/18)."""
    rho2 = Q(2, 3)
    x2, x4 = rho2 * Q(1, 2), rho2**2 * Q(3, 8)
    p4 = (35 * x4 - 30 * x2 + 3) / 8
    return p4 == Q(-7, 48) and Q(3, 8) * Q(-7, 18) == Q(-7, 48)


@theorem
def a7_vanishing_fixes_the_phase_and_leaves_the_torque_term():
    """A = e^{i th}(N1 - i N2) = a1 + i a2, B = e^{i th}(U1 - i U2) = b1 + i b2.  Then g = Im(A^2) = 2 a1 a2 and the
    tangential derivative U.grad_N g = 2 Im(A B) = 2 (a1 b2 + a2 b1).  a_7 = 0 means g = 0.  On the branch a2 = 0
    the torque factor is 2 a1 b2 with a1^2 = rho^2 = N1^2 + N2^2 = 2/3 != 0, so it is non-zero iff b2 != 0."""
    a1, a2, b1, b2 = (unknown(x) for x in ("a1", "a2", "b1", "b2"))
    im_a2 = 2 * a1 * a2  # Im((a1 + i a2)^2)
    im_ab = a1 * b2 + a2 * b1  # Im((a1 + i a2)(b1 + i b2))
    step1 = show(im_a2 == 2 * a1 * a2) and show(2 * im_ab - 2 * (a1 * b2 + a2 * b1) == 0)
    with given(a2 == 0, b2 > 0, a1 > 0):  # a1 = rho = sqrt(2/3) > 0 on this branch
        step2 = show(2 * (a1 * b2 + a2 * b1) > 0)
    return step1 and step2


@theorem
def an_exact_point_of_the_circular_magic_angle_with_a4_to_a8_zero():
    """Model, first order.  S F(0) at S^-4 is (2 m3 mu / mu_out) [kappa_4 r^4 <P_4> + (3 r^2 h / (4 nu)) X], with
    X = (1/2) U^.grad_N g.  Take r = 1, m = 4 (so nu = 2), equal masses (kappa_4 = 1/4), the orbit in the (u1, u2)
    plane, N = (rho, 0, N3) with rho^2 = 2/3, N3^2 = 1/3 (magic angle), phase th0 = 0 (a1 = rho, a2 = 0: a_7 = 0),
    U^ = (0, -1, 0) (perpendicular to N, b2 = 1): X = rho.  The bracket vanishes iff h rho = 7/72,
    i.e. h^2 = 49/3456.  a_4 = 0 (Q_2 = 0 at the magic angle), a_5 = 0 (no term), a_6 = 0 (circular: Q_3 = 0)."""
    p = unknown("P")  # P = h * rho
    with given(p == Q(7, 72)):
        bracket = show(Q(1, 4) * Q(-7, 48) + Q(3, 4) * p / 2 == 0)
    h2 = (Q(7, 72) ** 2) / Q(2, 3)
    q2_magic = Q(1, 4) * (1 - 3 * Q(1, 3))  # Q_2 at e = 0, Z = cos^2 i = 1/3
    kappa4_equal = 1 - 3 * Q(1, 4)
    return bracket and h2 == Q(49, 3456) and q2_magic == 0 and kappa4_equal == Q(1, 4)


@theorem
def the_cancelling_h_scales_like_the_inner_angular_momentum():
    """h = (7/36) kappa_4 r^2 nu / X with X <= rho = sqrt(2/3): so h >= (7/36)(1/4) r^2 nu sqrt(3/2) for every
    mass ratio.  In squares: h^2 >= (7/144)^2 (3/2) r^4 nu^2 = 49/13824 (r^2 nu)^2."""
    return (Q(7, 144) ** 2) * Q(3, 2) == Q(49, 13824)


# ---------------------------------------------------------------- 4. Phase fibre


@theorem
def a_nonconstant_analytic_function_on_the_phase_circle_has_finitely_many_zeros():
    """Prop. F: a_k(dbar, M0) = u_k(dbar) + o_k(dbar, M0) with o_k of zero mean in M0 (every oscillatory term is
    linear in zero-mean phase primitives of the tide).  At k0 = 2 l0 (Prop. S) the mean u_k0 != 0, so
    a_k0(dbar, .) is a real-analytic, not identically zero function on the circle: finitely many zeros."""
    return sorry(
        "H-IBP: the oscillatory part of the first-order defect has the boundary-term expansion of md section 2 (finite "
        "order, remainder of the next order, every term linear in zero-mean phase primitives of the tide). This is "
        "the model case of NF_N of leaf l1; not written out. The finiteness of zeros is the identity theorem on the circle."
    )


@theorem
def v_inf_is_empty_in_the_model():
    """OPEN (V-PH): for every dbar and each of the finitely many phases M0 with a_k0(dbar, M0) = 0, some later
    a_k(dbar, M0) != 0."""
    return sorry(
        "V-PH: not shown. Real points with a_4..a_8 = 0 exist (theorem above), so no uniform order <= 8 works. "
        "Neither a counterexample (a point of V_inf) nor a uniform order is known."
    )


@theorem
def the_remainder_on_v_inf_is_zero_or_beyond_all_orders():
    """OPEN (BS-S): on V_inf (if non-empty) the defect F1(d, S) as S -> infinity is identically 0 or an e^{-z}-type
    remainder.  Not decided: the Stokes rays of the one-sided integral, in D_S, sit at arg D_S = +-pi/6, which is
    opening exactly pi in z = nu c phi(D_S), the borderline case of Watson's uniqueness theorem."""
    return sorry(
        "BS-S: Gevrey/Borel uniqueness in the S-expansion at fixed d, with the Stokes rays on the boundary of the sector. "
        "Not shown; the round-1 Laplace argument is for the 1/nu expansion at fixed S, a different series."
    )


# ---------------------------------------------------------------- 5. Kept from round 1


@theorem
def the_branch_points_of_the_parabolic_time_law_are_at_D_equals_plus_minus_i():
    """t(D) = c (D + D^3/3), R = p (1 + D^2)/2.  At D = i: 1 + D^2 = 0 and D + D^3/3 = 2i/3 (Gaussian rationals)."""
    one_plus_d2 = (Q(1) + Q(-1), Q(0))
    t_unit = (Q(0), Q(1) + Q(-1, 3))
    return one_plus_d2 == (Q(0), Q(0)) and t_unit == (Q(0), Q(2, 3))


@theorem
def the_lemma_inequality_holds_only_for_small_S_over_a():
    """a = log|A|, b = log C, lam = (S/a)^(3/2), Lh = log H, c > 0.
    a - c lam > b - beta Lh implies lam < (a - b + beta Lh)/c: an UPPER bound on S/a."""
    a, b, lam, lh, beta, c = (unknown(n) for n in ("a", "b", "lam", "Lh", "beta", "c"))
    with given(c > 0, a - c * lam > b - beta * lh):
        return show(c * lam < a - b + beta * lh)


@theorem
def the_two_sided_amplitude_has_no_zero_at_algebraic_data_off_gamma_zero():
    """Round 1, conditional: Kepler-phase model of the two-sided (Melnikov) amplitude, phase E0 - gamma with gamma
    algebraic; Lindemann-Weierstrass excludes zeros at algebraic data with gamma != 0."""
    return sorry(
        "MEL+LW: the amplitude formula is not derived and Lindemann-Weierstrass is stated from memory; "
        "the exact phase carries all-order corrections. Concerns the return defect, not Delta."
    )


# Prints:
#
#     order 8 pieces: [('osc', 2, 'tan', 0), ('sec', 4)]
#     h^2 at the exact a_4..a_8 = 0 point: 49/3456
#
@main
def report():
    t = _ladder_terms(14)
    print("order 8 pieces:", sorted(t[8], key=str))
    print("h^2 at the exact a_4..a_8 = 0 point:", (Q(7, 72) ** 2) / Q(2, 3))
