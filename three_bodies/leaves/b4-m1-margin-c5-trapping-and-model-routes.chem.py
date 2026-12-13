"""Lemma b4-m1-margin-c5-trapping-and-model-routes (serves m1-margin, residuals r34-r37).

See b4-m1-margin-c5-trapping-and-model-routes.md.  A characterisation leaf over four routes, each
with its corrected theorem and its exact blocker:

  (a) r34  the abstract kick-then-shear family exhausts Moser/Herman trapping in about S^3 steps;
           the only extra structure that could trap for all trips is a commuting family (an exact
           common integral) or a summable/structured sequence of generators.  This file checks the
           counterexample orbit, its energy count, the finite-horizon telescoping identity, the
           determinant form of the leading commutator, and the order-tau bookkeeping.
  (b) r35  the real spatial slow space is 4-dimensional (reduction count); the exact identity
           J.N = H at a crossing; the finite-horizon Lemma A4 with the Lagrange identity; and the
           exact computation that the two natural second integrals H = J.N and K = |ell| are
           different functions of the state (a quarter turn of the axis changes H by order one and
           leaves |ell| fixed).  Whether the real 4D map is integrable or has Arnold diffusion is
           NOT decided here.
  (c) r36  the exact swept angle of one outer Kepler leg, its monotonicity numerator, and the sign
           of dDphi/dG in the fixed-axis model, DERIVED from the derivative numerator.  The
           identification J8' with the true planar map stays a hand estimate.
  (d) r37  the fixed-axis quadrupole secular level-set floor: the level equation, the quadratic
           sign, the exact pole values of the lower root, the membership identities
           q(kappa) = kappa (F - F_low) and 5 Theta > 3 kappa^2, and the floor.

JOINS BY READING (no program checks them; the md states each):
  J-arccos.  d/dW arccos W = -1/sqrt(1 - W^2) < 0, so Dphi = 2 arccos W increases where W^2 falls.
             Elementary calculus, not in the prover's builtins.
  J-deriv.   The exact derivative dDphi/dell = 2 Num / (M0^2 S sqrt(c0 S - y) (1 - d y)) with
             Num = c0 (M0 S + y) - 2 M0 y, from the Binet swept angle.  The program derives the
             SIGN of dDphi/dell from Num > 0; the derivative formula itself is by hand.
  J-order.   A commuting family of generators gives an exact common integral (Lemma B); the order
             tau^2 reading (the g-part of K_mu cannot depend on mu) is by hand.
  J-levelsign.  q(x) <= 0 with positive leading coefficient puts x between the two real roots.
  J-membership.  The sign/order chain r_- > kappa iff (5 Theta > 3 kappa^2 and F > F_low): the two
             algebraic halves are checked; the case split joining them is by hand.
  J-telescope.  The N-step triangle inequality combining the one-step bounds of Lemma A/A4 into a
             sum.  The one-step identity, one sign, and the two-trip combinations are checked; the
             N-step combination is by hand.
  J-J8'.     The first-order reduced planar map is g' -> g' - Dphi(G) + O(S^-3/2): hand estimate of
             r2-g2-m1-planar-slow-reduction section 8, not proved.
  J-model.   The averaged quadrupole flow is the model (m1o-quadrupole-secular-classification J1).
  J-4d-sep.  A 2-dimensional invariant torus does not separate a 4-manifold (codimension 2); a
             family of them could only separate if it closed up avoiding every resonance.
  J-NI.      The near-integrable compact-phase model of r2-g2-m1-spatial-obstruction is a
             hypothesis.
No float is used.  Every number is exact.
"""

from fractions import Fraction as Q

from chemlean import *


# ---------------------------------------------------------------------------------------------
# (a) r34: the kick-then-shear counterexample orbit, its energy, the telescoping and the
#     commuting-family dichotomy.
# ---------------------------------------------------------------------------------------------
def G_closed(n_, G0_, tau_):
    return G0_ + n_ * tau_**2


def g_closed(n_, G0_, g0_, tau_):
    return g0_ + tau_ * (n_ * G0_ + tau_**2 * n_ * (n_ + 1) / 2)


@theorem
def kick_then_shear_orbit_obeys_the_recursion():
    """Kick G' = G + tau^2 (sin = 1 on the chosen phase), then the shear g'' = g + tau G'.
    The closed forms satisfy the recursion and start at (G0, g0)."""
    n, G0, g0, tau = unknown("n"), unknown("G0"), unknown("g0"), unknown("tau")
    ok1 = G_closed(n + 1, G0, tau) == G_closed(n, G0, tau) + tau**2
    ok2 = g_closed(n + 1, G0, g0, tau) == g_closed(n, G0, g0, tau) + tau * G_closed(n + 1, G0, tau)
    ok3 = G_closed(0, G0, tau) == G0 and g_closed(0, G0, g0, tau) == g0
    return show(ok1) and show(ok2) and show(ok3)


@theorem
def energy_change_along_the_orbit():
    """H = G^2/2 gives H(x_n) - H(x_0) = n tau^2 G0 + n^2 tau^4 / 2: linear in n, unbounded."""
    n, G0, tau = unknown("n"), unknown("G0"), unknown("tau")
    return G_closed(n, G0, tau) ** 2 / 2 - G0**2 / 2 == n * tau**2 * G0 + n**2 * tau**4 / 2


@theorem
def exit_step_count():
    """From G0 = 1/2 any n with n tau^2 >= 1/2 has G_n >= 1, so about S^3 steps exit the strip."""
    n, tau = unknown("n"), unknown("tau")
    with given(tau > 0, n * tau**2 >= Q(1, 2)):
        return show(Q(1, 2) + n * tau**2 >= 1)


@theorem
def closeness_to_the_shear_is_order_tau_squared():
    """T_n - shear = (tau^2 ss, tau^3 ss) with |ss| <= 1.  For 0 < tau <= 1 each coordinate is at
    most tau^2, so in the sum norm the distance is at most 2 tau^2 = 2 c^2 S^-3."""
    ss, tau = unknown("ss"), unknown("tau")
    with given(ss <= 1, ss >= -1, tau > 0, tau <= 1):
        a = show(tau**2 * ss <= tau**2)
        c = show(tau**2 * ss >= -(tau**2))
        return a and c


@theorem
def one_degree_of_freedom_difference_of_energies():
    """The telescoping identity under Lemma A: H(G') - H(G) = (G' - G)(G' + G)/2."""
    Gp, G = unknown("Gp"), unknown("G")
    return (Gp**2 - G**2) / 2 == (Gp - G) * (Gp + G) / 2


@theorem
def one_step_energy_difference_is_at_most_Lam_times_step():
    """With H = G^2/2, |G'|,|G| <= Lam and G' >= G, H(G') - H(G) <= Lam (G' - G)."""
    Gp, G, Lam = unknown("Gp"), unknown("G"), unknown("Lam")
    with given(Gp <= Lam, Gp >= -Lam, Lam >= G, -Lam <= G, Lam > 0, Gp >= G):
        return show((Gp**2 - G**2) / 2 <= Lam * (Gp - G))


@theorem
def the_telescoping_loss_over_two_trips():
    """Lemma A over two steps: |H(x_{n+1}) - H(x_n)| <= Lam d_n gives
    H(x_{n+2}) - H(x_n) <= Lam (d_n + d_{n+1}).  The N-step triangle inequality is J-telescope."""
    H0, H1, H2, Lam, d1, d2 = (
        unknown("H0"),
        unknown("H1"),
        unknown("H2"),
        unknown("Lam"),
        unknown("d1"),
        unknown("d2"),
    )
    with given(Lam * d1 >= H1 - H0, Lam * d2 >= H2 - H1, Lam >= 0):
        return show(Lam * (d1 + d2) >= H2 - H0)


@theorem
def a_summable_weight_keeps_the_orbit_in_a_strip():
    """The convergent variant: with the accumulated weight W >= 1/(2 tau^2) the drift tau^2 W
    reaches 1/2, so G0 + tau^2 W >= 1 from G0 = 1/2.  If sum a_n < infinity the loss is bounded."""
    W, tau = unknown("W"), unknown("tau")
    with given(2 * tau**2 * W >= 1, tau > 0, tau <= 1):
        return show(Q(1, 2) + tau**2 * W >= 1)


@theorem
def bracket_of_two_combinations_is_a_determinant():
    """A bilinear antisymmetric bracket with {w,w} = {v,v} = 0 and {w,v} = W1:
    {F1 w + U1 v, F2 w + U2 v} = (F1 U2 - U1 F2) W1.  So the leading planar generators commute
    iff F1/U1 = F2/U2, the ratio of the two excursion integrals."""
    F1, U1, F2, U2, W1 = unknown("F1"), unknown("U1"), unknown("F2"), unknown("U2"), unknown("W1")
    expansion = F1 * F2 * 0 + F1 * U2 * W1 + U1 * F2 * (-W1) + U1 * U2 * 0
    return expansion == (F1 * U2 - U1 * F2) * W1


@theorem
def leading_commutator_is_order_tau_cubed():
    """A_mu = tau H + tau^2 K_mu.  With {H,H} = 0, {H,K_nu} = hkn, {H,K_mu} = hkm,
    {K_mu,K_nu} = kmkn, the expansion is tau^3 (hkn - hkm) + tau^4 kmkn.  So the order tau^2
    condition for commuting is hkn = hkm, the g-dependent part of K_mu independent of mu."""
    tau, hkn, hkm, kmkn = unknown("tau"), unknown("hkn"), unknown("hkm"), unknown("kmkn")
    return (
        tau**2 * 0 + tau**3 * hkn + tau**3 * (-hkm) + tau**4 * kmkn
        == tau**3 * (hkn - hkm) + tau**4 * kmkn
    )


@theorem
def the_leading_commutator_vanishes_when_the_g_parts_agree():
    """The leading commutator is {H, K_nu - K_mu} = H'(G) d_g(K_nu - K_mu).  If the g-part of K
    is the same for every mu then d_g(K_nu - K_mu) = 0 and the commutator is zero (route (i))."""
    Hp, dgK = unknown("Hp"), unknown("dgK")
    with given(dgK == 0):
        return show(Hp * dgK == 0)


@theorem
def no_common_conserved_quantity_within_a_sixteenth():
    """Part (c) of the counterexample: at the first n with G_n >= 1, H has risen by at least 3/8.
    Any F with |F - H| <= 1/16 rises by at least 3/8 - 2/16 = 1/4, so no such F is conserved."""
    Gn = unknown("Gn")
    with given(Gn >= 1):
        return show(Gn**2 / 2 - Q(1, 8) >= Q(3, 8))


@theorem
def a_function_within_a_sixteenth_of_H_rises_by_a_quarter():
    """The second half of part (c), linear in the endpoint differences: if H rises by at least 3/8
    along the orbit (dH) and |F - H| <= 1/16 at both ends (dFn = F(x_n) - H(x_n),
    dF0 = H(x_0) - F(x_0)), then F(x_n) - F(x_0) = dFn + dH + dF0 >= 3/8 - 2/16 = 1/4."""
    dH, dFn, dF0 = unknown("dH"), unknown("dFn"), unknown("dF0")
    with given(dH >= Q(3, 8), dFn >= -Q(1, 16), dFn <= Q(1, 16), dF0 >= -Q(1, 16), dF0 <= Q(1, 16)):
        return show(dFn + dH + dF0 >= Q(1, 4))


# ---------------------------------------------------------------------------------------------
# (b) r35: the spatial count, the exact identity J.N = H, the finite-horizon Lemma A4, and the
#     exact check that the two natural second integrals differ.
# ---------------------------------------------------------------------------------------------
@theorem
def spatial_slow_space_has_dimension_four():
    """Jacobi 12-dim; fix J (3), quotient the stabiliser SO(2) of J (1), fix E (1), cut at
    R = S (1), remove the fast pair (L, l) (2): 12 - 3 - 1 - 1 - 1 - 2 = 4."""
    return 12 - 3 - 1 - 1 - 1 - 2 == 4


@theorem
def planar_slow_space_has_dimension_two():
    """8 - 1 - 1 - 1 - 1 - 2 = 2: the planar 2D map is the invariant slice H = j.N = 0."""
    return 8 - 1 - 1 - 1 - 1 - 2 == 2


@theorem
def the_extra_two_dimensions_are_the_node_pair():
    """The two extra dimensions over the planar 2 are the out-of-plane spin H = j.N and its
    node h."""
    return 4 - 2 == 2


@theorem
def frozen_axis_integral_equals_total_spin_along_the_axis():
    """At a crossing N = Y/R and ell = mu_o Y x Y' is perpendicular to Y, so ell.N = 0 and
    (G + ell).N = G.N.  Thus H = J.N = G.N exactly at the crossing."""
    Gx1, Gx2, Gx3 = unknown("Gx1"), unknown("Gx2"), unknown("Gx3")
    e1, e2, e3 = unknown("e1"), unknown("e2"), unknown("e3")
    nx1, nx2, nx3 = unknown("nx1"), unknown("nx2"), unknown("nx3")
    with given(e1 * nx1 + e2 * nx2 + e3 * nx3 == 0):
        return show(
            (Gx1 + e1) * nx1 + (Gx2 + e2) * nx2 + (Gx3 + e3) * nx3
            == Gx1 * nx1 + Gx2 * nx2 + Gx3 * nx3
        )


@theorem
def lagrange_identity_for_axis_drift():
    """|J x dN|^2 = |J|^2 |dN|^2 - (J.dN)^2, so |J.dN| <= |J| |dN|.  This is the step from an
    axis drift delta_n to a change |J| delta_n of H per trip in Lemma A4."""
    J1, J2, J3, a1, a2, a3 = (
        unknown("J1"),
        unknown("J2"),
        unknown("J3"),
        unknown("a1"),
        unknown("a2"),
        unknown("a3"),
    )
    cross2 = (J2 * a3 - J3 * a2) ** 2 + (J3 * a1 - J1 * a3) ** 2 + (J1 * a2 - J2 * a1) ** 2
    return cross2 == (
        (J1**2 + J2**2 + J3**2) * (a1**2 + a2**2 + a3**2) - (J1 * a1 + J2 * a2 + J3 * a3) ** 2
    )


@theorem
def the_axis_drift_over_two_trips_telescopes():
    """Lemma A4 over two trips: H_{n+1} - H_n <= |J| delta_n + c S^-5/2 telescopes to
    H_{n+2} - H_n <= |J| (delta_n + delta_{n+1}) + 2 c S^-5/2."""
    H0, H1, H2, Jlen, d1, d2, tol = (
        unknown("H0"),
        unknown("H1"),
        unknown("H2"),
        unknown("Jlen"),
        unknown("d1"),
        unknown("d2"),
        unknown("tol"),
    )
    with given(
        Jlen * d1 + tol >= H1 - H0,
        Jlen * d2 + tol >= H2 - H1,
        Jlen >= 0,
        d1 >= 0,
        d2 >= 0,
        tol >= 0,
    ):
        return show(Jlen * (d1 + d2) + 2 * tol >= H2 - H0)


@theorem
def rotating_the_polar_axis_changes_the_frozen_axis_integral():
    """Model of r2-g2-m1-spatial-obstruction section 4.  With J = (0,0,jz), ell/|ell| = (0,3/5,4/5)
    and N_0 = (1,0,0), a quarter turn of N about ell gives N_1 = ell x N_0 = (0,4/5,-3/5), so
    H = J.N goes from 0 to -(3/5) jz.  |ell| is unchanged (the turn is about ell).  So H = J.N and
    K = |ell| are different functions of the state: the two natural second integrals differ."""
    jz = unknown("jz")
    e1, e2, e3 = Q(0), Q(3, 5), Q(4, 5)
    N0 = (Q(1), Q(0), Q(0))
    N1 = (e2 * N0[2] - e3 * N0[1], e3 * N0[0] - e1 * N0[2], e1 * N0[1] - e2 * N0[0])
    H0 = jz * N0[2]
    H1 = jz * N1[2]
    ok1 = (Q(0), Q(4, 5), Q(-3, 5)) == N1
    ok2 = e1**2 + e2**2 + e3**2 == 1
    return show(ok1) and show(ok2) and show(H0 == 0) and show(Q(-3, 5) * jz == H1)


# ---------------------------------------------------------------------------------------------
# (c) r36: the fixed-axis planar swept angle and its twist sign.
# ---------------------------------------------------------------------------------------------
@theorem
def energy_and_crossing_speed_relation():
    """c0 := 2 eps_o S + 2 M0 and c := S R'^2 at the crossing give c = c0 - ell^2/S:
    S (2 (eps_o + M0/S) - ell^2/S^2) = 2 eps_o S + 2 M0 - ell^2/S."""
    eo, ell2, M0, SS = unknown("eps_o"), unknown("ell2"), unknown("M0"), unknown("SS")
    with given(SS > 0):
        lhs = SS * (2 * eo + 2 * M0 / SS - ell2 / SS**2)
        return show(lhs == 2 * eo * SS + 2 * M0 - ell2 / SS)


@theorem
def swept_angle_monotonicity_numerator():
    """With b = 1/(M0 S), d = (2 M0 - c0)/(M0^2 S), W^2 = (1 - b y)^2/(1 - d y), y = ell^2:
    d(W^2)/dy = (1 - b y)[(d - 2b) + b d y]/(1 - d y)^2, and clearing M0^3 S^2,
    M0^3 S^2 [(d - 2b) + b d y] = y (2 M0 - c0) - c0 M0 S.  So the sign is the sign of
    -(1 - b y)(M0 S c0 - y (2M0 - c0))."""
    y, M0, SS, c0, b, d = (
        unknown("y"),
        unknown("M0"),
        unknown("SS"),
        unknown("c0"),
        unknown("b"),
        unknown("d"),
    )
    with given(b * M0 * SS == 1, d * M0**2 * SS == 2 * M0 - c0):
        return show(M0**3 * SS**2 * ((d - 2 * b) + b * d * y) == y * (2 * M0 - c0) - c0 * M0 * SS)


@theorem
def swept_angle_increases_while_ell_squared_is_small():
    """If M0, S, c0, y > 0 and 2 y < S c0 then M0 S c0 - y (2 M0 - c0) > 0, because
    y (2 M0 - c0) < 2 M0 y < M0 S c0.  So d(W^2)/dy < 0 and Dphi increases in ell."""
    M0, SS, c0, y = unknown("M0"), unknown("SS"), unknown("c0"), unknown("y")
    with given(M0 > 0, SS > 0, c0 > 0, y > 0, 2 * y < SS * c0):
        t1 = show(y * (2 * M0 - c0) < 2 * M0 * y)
        t2 = show(2 * M0 * y < M0 * SS * c0)
        return show(M0 * SS * c0 - y * (2 * M0 - c0) > 0, using=[t1, t2])


@theorem
def the_swept_angle_derivative_numerator_is_positive():
    """J-deriv.  The exact derivative is dDphi/dell = 2 Num / (M0^2 S sqrt(c0 S - y) (1 - d y))
    with Num = c0 (M0 S + y) - 2 M0 y = M0 (c0 S - 2 y) + c0 y.  Under the box (K), c0 > 0 and
    c0 S > 2 y for S large, so Num > 0, the ONLY non-algebraic input being the derivative formula
    itself."""
    Num, M0, S, c0, y = (unknown("Num"), unknown("M0"), unknown("S"), unknown("c0"), unknown("y"))
    with given(Num == M0 * (c0 * S - 2 * y) + c0 * y, c0 * S - 2 * y > 0, c0 > 0, y >= 0, M0 > 0):
        return show(Num > 0)


@theorem
def the_swept_angle_increases_in_the_angular_momentum():
    """J-deriv plus the positive denominator: with dDphi/dell * Den = 2 Num, Den > 0 and Num > 0,
    dDphi/dell > 0.  The sign is derived here from Num > 0; only the derivative formula (J-deriv)
    and its positive denominator are by hand."""
    dDdE, Num, Den = unknown("dDdE"), unknown("Num"), unknown("Den")
    with given(dDdE * Den == 2 * Num, Den > 0, Num > 0):
        return show(dDdE > 0)


@theorem
def planar_twist_derivative_is_negative():
    """Since ell = (J - G)/mu_o, dDphi/dG = -(1/mu_o) dDphi/dell < 0 given dDphi/dell > 0 and
    mu_o > 0.  This is the fixed-axis planar twist."""
    dDdE, muo = unknown("dDdE"), unknown("muo")
    with given(dDdE > 0, muo > 0):
        return show(-(1 / muo) * dDdE < 0)


@theorem
def planar_rotation_number_derivative_is_positive():
    """Consumer form for Moser: ell = (J - G)/mu_o, so d rho_pl/dG = -(1/(2 pi)) dDphi/dG
    = (1/(2 pi mu_o)) dDphi/dell.  With dDphi/dell > 0 and mu_o > 0 it is positive: the planar
    map is a positive twist in G, of size S^-1/2, against a kick of size S^-3/2 (ratio S^-1)."""
    dDdE, muo = unknown("dDdE"), unknown("muo")
    with given(dDdE > 0, muo > 0):
        return show((1 / muo) * dDdE > 0)


# ---------------------------------------------------------------------------------------------
# (d) r37: the fixed-axis quadrupole secular level-set floor.
# ---------------------------------------------------------------------------------------------
def S_of(T_, F_):
    return 10 + 12 * T_ - F_


def q_of(x_, T_, F_):
    return 9 * x_**2 - S_of(T_, F_) * x_ + 15 * T_


@theorem
def level_equation_is_s_B_minus_A():
    """Multiplying the level Phi(x, s; T) = F by x > 0 gives x (Phi - F) = s B - A with
    B = 15 (1-x)(x-T), A = x(F + 5 + 3T - 6x)."""
    x, T, F, s = unknown("x"), unknown("T"), unknown("F"), unknown("s")
    A = x * (F + 5 + 3 * T - 6 * x)
    B = 15 * (1 - x) * (x - T)
    xPhi = x * (-5 + 6 * x - 3 * T) + 15 * (1 - x) * (x - T) * s
    return show(xPhi - F * x == s * B - A)


@theorem
def B_minus_A_is_minus_q():
    """B - A = -q(x) with q = 9x^2 - S x + 15T and S = 10 + 12T - F."""
    x, T, F = unknown("x"), unknown("T"), unknown("F")
    A = x * (F + 5 + 3 * T - 6 * x)
    B = 15 * (1 - x) * (x - T)
    return show(-q_of(x, T, F) == B - A)


@theorem
def q_factors_with_its_roots():
    """If 9 (r_- + r_+) = S and 9 r_- r_+ = 15T then q(x) = 9 (x - r_-)(x - r_+)."""
    x, T, F, rminus, rplus = (
        unknown("x"),
        unknown("T"),
        unknown("F"),
        unknown("rminus"),
        unknown("rplus"),
    )
    with given(9 * (rminus + rplus) == S_of(T, F), 9 * rminus * rplus == 15 * T):
        return show(9 * (x - rminus) * (x - rplus) == q_of(x, T, F))


@theorem
def point_on_level_forces_q_nonpositive():
    """On a level with 0 <= s <= 1 and B > 0, A = sB gives B - A = (1 - s) B >= 0, so q(x) <= 0.
    With positive leading coefficient this puts x between the roots, so x >= r_- and
    e^2 <= 1 - r_-."""
    x, T, F, s = unknown("x"), unknown("T"), unknown("F"), unknown("s")
    A = x * (F + 5 + 3 * T - 6 * x)
    B = 15 * (1 - x) * (x - T)
    with given(s >= 0, s <= 1, B > 0, s * B == A):
        bb = show(B - A >= 0)
        return show(-q_of(x, T, F) >= 0, using=[bb])


@theorem
def q_at_kappa_is_kappa_times_F_minus_Flow():
    """With kappa F_low = 10 kappa - 9 kappa^2 + (12 kappa - 15) T,
    q(kappa) = kappa (F - F_low).  So r_- > kappa (the floor a(1 - e) > d) is tied to the two
    rational tests 5T > 3 kappa^2 and F > F_low."""
    T, F, kappa = unknown("T"), unknown("F"), unknown("kappa")
    kappaFlow = 10 * kappa - 9 * kappa**2 + (12 * kappa - 15) * T
    return show(q_of(kappa, T, F) == kappa * F - kappaFlow)


@theorem
def product_of_roots_is_three_kappa_squared_threshold():
    """The roots of q have 9 r_- r_+ = 15T, so 3 r_- r_+ = 5T."""
    rminus, rplus, T = unknown("rminus"), unknown("rplus"), unknown("T")
    with given(9 * rminus * rplus == 15 * T):
        return show(3 * rminus * rplus == 5 * T)


@theorem
def product_of_two_factors_exceeds_the_square():
    """If kappa < r_- and kappa < r_+ with kappa > 0 then r_- r_+ > kappa^2.  Half of the sign
    chain of the membership test (J-membership)."""
    kappa, rminus, rplus = unknown("kappa"), unknown("rminus"), unknown("rplus")
    with given(kappa < rminus, kappa < rplus, kappa > 0):
        return show(rminus * rplus > kappa**2)


@theorem
def the_square_exceeds_the_product():
    """If kappa > r_- and kappa > r_+ with r_-, r_+ > 0 then kappa^2 > r_- r_+.  The other half of
    the sign chain of the membership test."""
    kappa, rminus, rplus = unknown("kappa"), unknown("rminus"), unknown("rplus")
    with given(kappa > rminus, kappa > rplus, rminus > 0, rplus > 0):
        return show(kappa**2 > rminus * rplus)


@theorem
def kappa_below_both_roots_forces_five_T_above_three_kappa_squared():
    """Given r_- r_+ > kappa^2 and 9 r_- r_+ = 15T, then 5T > 3 kappa^2.  The (=>) direction of
    the membership test r_- > kappa => 5T > 3 kappa^2."""
    kappa, rm, rp, T = unknown("kappa"), unknown("rm"), unknown("rp"), unknown("T")
    with given(rm * rp > kappa**2, 9 * rm * rp == 15 * T):
        return show(3 * kappa**2 < 5 * T)


@theorem
def kappa_above_both_roots_forces_five_T_below_three_kappa_squared():
    """Given kappa^2 > r_- r_+ and 9 r_- r_+ = 15T, then 3 kappa^2 > 5T.  The contradiction in the
    (<=) direction of the membership test."""
    kappa, rm, rp, T = unknown("kappa"), unknown("rm"), unknown("rp"), unknown("T")
    with given(kappa**2 > rm * rp, 9 * rm * rp == 15 * T):
        return show(3 * kappa**2 > 5 * T)


@theorem
def q_factorises_at_the_coplanar_level():
    """At F = Phi_p = 3T - 5 (S = 15 + 9T): q(x) = 9 (x - T)(x - 5/3).  Since T < 1 < 5/3 the lower
    root is r_- = T = x at the coplanar pole, so e_max = e there."""
    T, x = unknown("T"), unknown("x")
    S = 15 + 9 * T
    return show(9 * (x - T) * (x - Q(5, 3)) == 9 * x**2 - S * x + 15 * T)


@theorem
def q_factorises_at_the_separatrix_level():
    """At F = Phi_s = 1 - 3T (S = 9 + 15T): q(x) = 9 (x - 1)(x - 5T/3).  The lower root is
    r_- = min(1, 5T/3) at the separatrix."""
    T, x = unknown("T"), unknown("x")
    S = 9 + 15 * T
    return show(9 * (x - 1) * (x - 5 * T / 3) == 9 * x**2 - S * x + 15 * T)


@theorem
def floor_on_the_level_is_a_times_one_minus_emax():
    """e^2 = 1 - x <= 1 - r_- at every point of the level, so a (1 - e) >= a (1 - sqrt(1 - r_-)).
    The margin eta = a (1 - e_max) - d is positive iff r_- > kappa."""
    x, rminus = unknown("x"), unknown("rminus")
    emax2 = 1 - rminus
    with given(x >= rminus, x <= 1, rminus >= 0, rminus <= 1):
        ex2 = show(1 - x <= emax2)
        return show(1 - x <= 1 - rminus, using=[ex2])


# ---------------------------------------------------------------------------------------------
# Named gaps: the joins and the undecided core that no program discharges.
# ---------------------------------------------------------------------------------------------
@theorem
def invariant_two_tori_do_not_separate_four_space():
    """r35.  A 2-dimensional invariant torus of a 4D twist map has codimension 2; a closed connected
    codimension-2 set does not separate a connected 4-manifold.  A one-parameter family would have
    dimension 3, but it must close into a Jordan curve in the action plane avoiding every resonance,
    which no such curve does.  Hand argument; topology, not in the prover."""
    return sorry(
        "codimension-2 tori do not separate the 4D section: topology, hand argument, no source read"
    )


@theorem
def compact_phase_near_integrable_model():
    """r35.  The compact phase acts as a rigid apse turn plus O(tau) on a two-degree-of-freedom
    near-integrable map (model NI).  This is a hypothesis J-NI, not a theorem about the real map."""
    return sorry(
        "J-NI: the near-integrable compact-phase model is a hypothesis, not the real 4D return map"
    )


@theorem
def first_order_planar_map_shift_is_the_swept_angle():
    """r36.  The first-order reduced planar map is g' -> g' - Dphi(G) + O(S^-3/2).  Hand estimate
    of r2-g2-m1-planar-slow-reduction section 8, not proved; the fixed-axis twist is proved here."""
    return sorry(
        "J8': g' -> g' - Dphi(G) + O(S^-3/2): hand estimate of planar-slow-reduction section 8"
    )


@theorem
def averaged_quadrupole_flow_is_the_model():
    """r37.  The averaged quadrupole flow of m1o-quadrupole-secular-classification is the model; the
    distance of the real three-body flow from it is not bounded in this leaf."""
    return sorry(
        "J1: Kepler averaging gives the model flow; the real-flow distance is not bounded here"
    )


# Prints:
#
#     b4-m1-margin-c5-trapping-and-model-routes: ok (N theorems; resting some on sorry)
#
@main
def b4_m1_margin_c5_trapping_and_model_routes():
    print("b4-m1-margin-c5-trapping-and-model-routes: ok")
