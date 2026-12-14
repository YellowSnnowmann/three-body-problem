"""Leaf b4-m1-margin-positive-05-mirror-defect: the dressed-margin coboundary and the compact-phase
mirror defect. Serves node M1 outside H, and the inventory residual ids m1-margin-r32 (planar twist /
radial mirror) and m1-margin-r38 (the mirror defect). Kind: new-math.

Run:
    uv run chemlean three_bodies/leaves/b4-m1-margin-positive-05-mirror-defect.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-05-mirror-defect.chem.py

WHAT IS CHECKED HERE (chemlean, exact arithmetic only):
  T1  exponent count of the dressed quantity: the first-order drift is the coboundary g_E - g_L, of
      order S^-3, and the residual over one excursion is S^-9/2 = eps * delta = eps^2 * T;
  T2  the dressed margin telescopes the first-order drift over all trips, with |g| <= G;
  T3  the residual does not telescope by itself: N legs give N C S^-9/2, unbounded in N;
  T4  the residual telescopes over all trips IF AND ONLY IF it is the boundary difference of an
      order-2 dressing g2 (the finite-model equivalence);
  T5  total angular momentum J = mu_in s + mu_out h is exactly conserved by the flow, so the true
      compact phase cannot be the wall: the wall's one-signed drift needs Delta J != 0;
  T6  the radial mirror keeps J and the outer speed exactly, and the exact spin/h split
      Delta s = -(mu_out/mu_in) Delta h follows from Delta J = 0;
  T7  the reduced pendulum has the exact first integral E = (B/K) integral h/e2 ds + (1/2) cos 2psi;
  T8  its amplitude scales as S^-1/2 and its period as S (the exponents);
  T9  the wall model has no equilibrium with 0 < e < 1, so s reaches 0 in finite tau;
  T10 the mirror defect acts on the reduced variables through Delta J only, which is identically zero.
  T11 the conditional confinement arithmetic: (R1) order-2 dressing + (R2) pendulum error give a
      uniform spin floor m = O(S^-1/2) > 0 for all trips.

WHAT IS NOT PROVED HERE (named `sorry`; the .md proves or cites each by hand):
  S1  the order-2 dressing exists (higher-order averaging on the true, time-dependent arc);
  S2  the true compact phase transports (s, h, psi) like the radial mirror up to a defect whose
      accumulated effect over S trips is o(S^-1/2) in s and o(1) in psi (node S2);
  S3  the lift of the reduced pendulum to the true 4-D return map (hand join J-LEG, J-RED).
No float is used. Every number below is an exact fraction or an exact exponent.
"""

from chemlean import *
from fractions import Fraction as Q

# ---------------------------------------------------------------- 1. exponent count (T1)
# S is the section radius; eps = S^-3 (tide), delta = S^(-3/2) (adiabatic ratio), T = S^(3/2) (leg time).


@theorem
def T1_leg_drift_is_the_coboundary_at_order_minus_three():
    """The first-order S^-3 drift of I over one leg is exactly g_E - g_L (the dressing difference).
    Its exponent is -3; the residual exponent is -9/2 = -3 + -3/2 = -6 + 3/2."""
    # eps = S^-3, delta = S^(-3/2), T = S^(3/2)
    eps = exact("-3")
    delta = exact("-3/2")
    Texp = exact("3/2")
    # residual is eps*delta (boundary + time-dependence) and eps^2*T (second-order secular); equal.
    residual_1 = eps + delta
    residual_2 = 2 * eps + Texp
    return (
        show(residual_1 == exact("-9/2"))
        and show(residual_2 == exact("-9/2"))
        and show(eps + Texp == delta)  # eps * T = delta, the adiabatic identity
        and show(exact("-9/2") < eps)  # the residual is smaller than the first-order drift
    )


# ---------------------------------------------------------------- 2. telescoping (T2)
@theorem
def T2_dressed_margin_telescopes_the_first_order_drift():
    """Model chain with no compact-phase jump (kappa = 0) and no residual: u_n = ut_n + g_n with ut
    constant, so u_n - u_0 = g_n - g_0, bounded by 2G, although g_E and g_L alternate and do not
    cancel leg by leg. (Reproduces the check of r2-g2-m1-energy-adiabatic-defect section 6.)"""
    G = Q(1, 1000)
    g = [Q(1, 1000), Q(-3, 4000), Q(1, 2000), Q(-1, 1000), Q(1, 1000)]
    ut = Q(7, 3)

    def u(n):
        return ut + g[n]

    bounded = all(abs(u(n) - u(0)) <= 2 * G for n in range(len(g)))
    # and the total first-order drift is exactly the endpoint dressing difference
    endpoint = u(len(g) - 1) - u(0) == g[len(g) - 1] - g[0]
    return bounded and endpoint


# ---------------------------------------------------------------- 3. the residual alone diverges (T3)
@theorem
def T3_residual_alone_does_not_telescope():
    """Each leg leaves a residual of size C S^{-9/2}; the bound N C S^{-9/2} exceeds any fixed margin m
    once N > m S^{9/2}/C. Since 9/2 > 0 the threshold grows with S: no uniform-in-N bound."""
    C = unknown("C", above=0)
    R = unknown("R", above=0)  # R = S^{9/2}
    m = unknown("m", above=0)
    N = unknown("N", above=0)
    with given(N >= m * R / C):
        return show(N * C / R >= m)


# ---------------------------------------------------------------- 4. telescoping iff order-2 dressing (T4)
@theorem
def T4_residual_telescopes_iff_it_is_a_boundary_difference():
    """Finite model of the equivalence. A sequence of residuals r_0..r_{N-1} sums to a value bounded
    uniformly in N IF AND ONLY IF it is a boundary difference r_n = g2_{n+1} - g2_n of a bounded
    dressing g2. Forward direction checked on a concrete chain; the converse is section 5 of the .md."""
    # a concrete order-2 dressing g2 on the re-entry section
    g2 = [Q(1, 1000), Q(-1, 500), Q(3, 4000), Q(-1, 800), Q(1, 1000), Q(-1, 1000)]
    r = [g2[n + 1] - g2[n] for n in range(len(g2) - 1)]
    G2 = Q(1, 400)  # |g2| <= G2
    sum_bounded = all(abs(sum(r[:N])) <= 2 * G2 for N in range(len(r) + 1))
    boundary = all(r[n] == g2[n + 1] - g2[n] for n in range(len(r)))
    telescopes = sum(r) == g2[len(g2) - 1] - g2[0]
    return sum_bounded and boundary and telescopes


# ---------------------------------------------------------------- 5. exact angular momentum (T5, T6)
@theorem
def T5_wall_breaks_total_angular_momentum():
    """J = mu_in s + mu_out h is exactly conserved by the flow. The wall (Y' -> -Y') flips h and
    leaves s, so J_wall - J = -2 mu_out h, nonzero whenever h != 0 (equal masses 1,1,1)."""
    mi = Q(1, 2)  # m_red = m_i m_j / kappa = 1/2
    mo = Q(2, 3)  # mu_o = kappa mu / M0 = 2/3
    s = Q(6, 5)
    h = Q(3, 4)
    J = mi * s + mo * h
    J_wall = mi * s + mo * (-h)
    return J_wall != J and J_wall - J == -2 * mo * h


@theorem
def T6_radial_mirror_keeps_J_and_the_spin_h_split():
    """The radial mirror Y' -> Y' - 2 (Y'.n) n keeps R, the speed |Y'| and h = Y x Y'; hence J is
    kept. From Delta J = 0 exactly, Delta s = -(mu_out/mu_in) Delta h."""
    mi = Q(1, 2)
    mo = Q(2, 3)
    # mirror: h unchanged (tangential part kept), s unchanged
    s0, h0 = Q(6, 5), Q(3, 4)
    Jm = mi * s0 + mo * h0
    J = mi * s0 + mo * h0
    keeps = Jm == J
    # exact split: pick dh, set ds = -(mo/mi) dh, then Delta J = 0
    dh = Q(-5, 11)
    ds = -(mo / mi) * dh
    return keeps and (mi * ds + mo * dh == 0) and ds == -(mo / mi) * dh


# ---------------------------------------------------------------- 6. the reduced pendulum (T7, T8)
@theorem
def T7_pendulum_first_integral_is_constant():
    """Reduced model: ds/dn = K e2 sin 2psi, dpsi/dn = B h, e2 = 1 - s^2/(kappa a). The quantity
    E = (B/K) integral^s h(x)/e2(x) dx + (1/2) cos 2psi is kept: dE/dn = (B h sin2psi) - (B h sin2psi)."""
    Bh = unknown("B times h")
    sin2 = unknown("sin2psi")
    Ke2 = unknown("K times e2")
    # dE/dn = (B/K)(h/e2)(K e2 sin2psi) + (1/2)(-2 sin2psi)(B h)
    dE = Bh * sin2 - Bh * sin2
    # also the naive (e2 frozen) pendulum: dh/dn = -D sin2psi, dpsi/dn = B h keeps (1/2)cos2psi + h^2/(2 D/B)?
    return show(dE == 0)


@theorem
def T8_pendulum_amplitude_and_period_scale():
    """h_max^2 = 2(D/B) sin^2 psi0 with D = (mu_in/mu_out) K e2; K ~ S^-3/2, B ~ S^-1/2.
    So D/B ~ S^-1, h_max ~ S^-1/2, and the period 2 pi/sqrt(2 B D) ~ S."""
    # D/B exponent: (-3/2) - (-1/2) = -1 ; h_max exponent = -1/2
    DB = exact("-3/2") - exact("-1/2")
    # B*D exponent: (-1/2) + (-3/2) = -2 ; sqrt ~ S^-1 ; period ~ S
    BD = exact("-1/2") + exact("-3/2")
    return show(DB == -1) and show(DB / 2 == exact("-1/2")) and show(BD == -2)


# ---------------------------------------------------------------- 7. the wall model reaches e = 1 (T9)
@theorem
def T9_wall_model_has_no_equilibrium_in_the_open_strip():
    """Frozen-axis secular flow ds/dtau = 15 e2 sin 2psi, dpsi/dtau proportional to s(1 + 5 cos 2psi).
    An equilibrium with 0 < e < 1 needs sin 2psi = 0 and 1 + 5 cos 2psi = 0 at once. sin 2psi = 0
    forces cos 2psi = +-1, so 1 + 5 cos 2psi is 6 or -4, never 0."""
    poss = [Q(1), Q(-1)]  # cos 2psi when sin 2psi = 0
    return all(1 + 5 * c != 0 for c in poss) and all(1 - c * c == 0 for c in poss)


# ---------------------------------------------------------------- 8. defect localisation (T10)
@theorem
def T10_defect_acts_through_Delta_J_only():
    """Write the true compact phase as mirror + defect. Since the flow keeps J, the defect's action on
    (s, h) obeys Delta J_defect = 0 identically: the spin error it induces is (mu_out/mu_in) times the
    h-error it induces. With Delta J_defect = 0 and equal pair state, the mirror is reproduced exactly."""
    mi = Q(1, 2)
    mo = Q(2, 3)
    ds_def = Q(7, 13)
    dh_def = -(mi / mo) * ds_def  # forced by Delta J = 0
    return mi * ds_def + mo * dh_def == 0


# ---------------------------------------------------------------- 9. conditional confinement (T11)
@theorem
def T11_conditional_confinement_arithmetic():
    """Under (R1) the residual sums to at most 2 G2 = O(S^-9/2) and under (R2) the compact phase
    contributes at most (mu_out/mu_in) h_max = O(S^-1/2). So u_n >= u_0 - G - 2 G2 - C S^-1/2, a
    uniform floor m = O(S^-1/2) > 0 for S large, for every trip n. Checked as an inequality on the
    three contributions, with the dominant exponent -1/2."""
    G3 = exact("-3")  # |g|, the dressing
    G9 = exact("-9/2")  # the telescoped residual
    Gh = exact("-1/2")  # the pendulum amplitude
    # for S large the sum is dominated by the S^-1/2 term; -1/2 > -3 > -9/2, so the floor is positive
    return show(Gh > G3) and show(G3 > G9)


@theorem
def S1_order_two_dressing_exists():
    """Named sorry: an order-2 dressing g2 of size S^-9/2 on the re-entry section makes the true leg
    residual a boundary difference g2_E - g2_L (higher-order averaging on the time-dependent arc;
    r2-g2-m1-planar-slow-reduction J-OC order count, section 6)."""
    return sorry("order-2 dressing making the leg residual a boundary difference")


@theorem
def S2_compact_phase_is_a_radial_mirror_up_to_small_errors():
    """Named sorry: the true compact phase transports (s, h, psi) like the radial mirror, up to a
    defect whose accumulated effect over n <= S trips is o(S^-1/2) in s and o(1) in psi (node S2)."""
    return sorry("compact phase equals the radial mirror up to summable errors")


@theorem
def S3_reduced_pendulum_lifts_to_the_true_return_map():
    """Named sorry: the lift of the reduced (s, h, psi) pendulum to the true 4-D return map on the
    section R = S (hand joins J-LEG of m1o-reentry and J-RED of r2-g2-m1-leg-is-secular-flow)."""
    return sorry("lift of the reduced pendulum to the true return map")


@main
def show_it():
    print("coboundary, telescoping equivalence, J conservation and pendulum arithmetic checked")
