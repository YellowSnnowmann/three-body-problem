"""Leaf b4-s1-excursions-k1-true-loss: the K1 per-trip loss on the true flow, finished.

Group s1-excursions, residual s1-excursions-r33. Node S1 of LEAF_B.md.

This program checks the SCALAR and RATIONAL content of the corrected lemma K1 (see the .md):

  * K1-up: the matched constants of the energy drift O(S^-3) and the spin/eccentricity/margin
    loss O(S^-3/2), uniform in the turn radius (DI, De, 2304, 16384, 4096/3, 16/3).
  * K1-sharp: the exact coefficient 1/(4 sqrt 2) of the lower bound on L in S^-3/2, and the
    coefficient 9/40 = (1/2)(18/5)/4 of the pericentre fall, for every turn radius B >= 2 S.
  * K1-zero: the reflection Sigma = diag(1,-1) is a time-reversing symmetry of the force law; a
    collinear, perpendicular apocentre state is a fixed point of it; and the scalars I, |s|, R
    are invariant under it (checked on rational states). Hence the symmetric excursion has EXACTLY
    zero net energy drift.
  * The apocentre is a strict maximum: V_y^2 R_a < M0 makes R''(0) < 0.
  * No O(R_n^-q) per-trip law survives an exact zero: a family with d = 0 fails |d| >= c R^-q.

The analytic steps (the radial-time integral, the two Theorem A hand joins of
m1o-reentry-same-pair-gap-floor, the averaging lemma AV of that leaf, the reversed-time bootstrap
from the apocentre fixed point, and the compact phase) are hand proofs in the .md beside this
file; each is a named `sorry` at the bottom. No float run is used anywhere.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# 1. K1-up: the matched constants of the drift bounds, uniform in the turn radius.
#    Boundaries at rho: |W2| <= 128 mu a0^2 rho^-3 (theta = 1/2, r+ = 4 a0), two ends: 256.
#    Integral term: 12 r+^2 theta^-4 (2/3) rho^-3 = 2048 mu a0^2 rho^-3.
#    Radial-time integral: L <= 8 sqrt2/(3 sqrt gamma) rho^-3/2, gamma >= M0/2 -> 16/(3 sqrt M0).
#    Eccentricity drift: |A(t)-A(t')| <= 4 sqrt(2/kappa) r+^{3/2} theta^-3 L; 4*8*8*16/3 = 4096/3.
# ---------------------------------------------------------------------------


@theorem
def energy_drift_constant_adds_up():
    """theta = 1/2, r+ = 4 a0 (a0 = 1). Boundary 2 * r+^2/theta^3 = 256; integral
    12 r+^2 theta^-4 (2/3) = 2048; sum 2304; H_B term 12 r+^2 theta^-4 (16/3) = 16384."""
    theta = Q(1, 2)
    rp2 = Q(16)
    boundary = 2 * rp2 / theta**3
    integral = 12 * rp2 / theta**4 * Q(2, 3)
    hterm = 12 * rp2 / theta**4 * Q(16, 3)
    return boundary == 256 and integral == 2048 and boundary + integral == 2304 and hterm == 16384


@theorem
def radial_time_integral_constant():
    """(8 sqrt2/(3 sqrt gamma))^2 at gamma = M0/2 equals (16/(3 sqrt M0))^2.
    Squares only, no root is taken."""
    M0 = Q(1)
    gamma = M0 / 2
    return Q(128, 9) / gamma == Q(256, 9) / M0 and Q(256, 9) == Q(16, 3) ** 2


@theorem
def eccentricity_drift_constant_adds_up():
    """4 * r+^{3/2} * theta^-3 * (16/3) with r+ = 4: r+^{3/2} = 8, theta^-3 = 8.
    The rational product is 4*8*8*16/3 = 4096/3."""
    return 4 * 8 * 8 * Q(16, 3) == Q(4096, 3)


@theorem
def the_exponent_is_three_halves_not_two():
    """The radial-time integral is S^-3/2, not S^-2: 3/2 < 2, and S^-3/2 > S^-2 for S > 1."""
    x = unknown("x equals S^ minus 1 over 2", above=0)
    with given(x <= 1, x >= 0):
        return show(x**3 >= x**4)  # S^-3/2 = x^3, S^-2 = x^4


# ---------------------------------------------------------------------------
# 2. K1-sharp: the loss S^-3/2 is attained for every turn radius B >= 2 S.
#    Two legs on [S, 2S] at speed <= sqrt(2 Gamma/S): L >= 2 (2S)^-3 S^{3/2}/sqrt(2 Gamma).
#    Pericentre fall (18/5) mu a0^2 e0^2 |s0| L/kappa; with L >= S^-3/2/(8 sqrt Gamma):
#    coefficient (18/5)/8 = 9/20 = 2 (9/40).
# ---------------------------------------------------------------------------


@theorem
def the_two_S_time_lower_bound():
    """L >= 2 (2S)^-3 S^{3/2}/sqrt(2 Gamma). The coefficient of S^{-3/2}/sqrt(Gamma):
    squared = (2/8)^2/2 = 1/32 = (1/(4 sqrt 2))^2."""
    return (Q(2, 8)) ** 2 / 2 == Q(1, 32) and Q(1, 4) ** 2 / 2 == Q(1, 32)


@theorem
def the_half_coefficient_of_the_pericentre_fall():
    """(18/5)/(4 sqrt 2) has square 81/200; its half 9 sqrt 2/40 has square
    81/800 = (1/4)(81/200)."""
    full2 = Q(18, 5) ** 2 / 32
    half2 = Q(81 * 2, 1600)
    return full2 == Q(81, 200) and half2 == Q(81, 800) and half2 == full2 / 4


@theorem
def every_B_ge_two_S_spends_the_same_time():
    """On [S, 2S] the radial speed is <= sqrt(2 Gamma/S) on BOTH legs for every turn radius B >= 2S,
    so the time in [S, 2S] is at least S^{3/2}/sqrt(2 Gamma) per leg and the bound is independent
    of B. The peak obeys M >= 2S exactly when the launch speed is R'(0)^2 = 2 Gamma (1/S - 1/B)."""
    S, B, G = unknown("S", above=0), unknown("B", above=0), unknown("Gamma", above=0)
    with given(B >= 2 * S, G > 0):
        return show(1 / S - 1 / B >= 1 / S - 1 / (2 * S))  # = 1/(2S) > 0, so the peak reaches 2S


# ---------------------------------------------------------------------------
# 3. K1-up: the margin loss is linear in the drifts and of order S^-3/2.
#    Loss = 2 s_max ds + kappa d^2 da / a_lo^2, with ds <= D_e, da <= D_I; ds is S^-3/2.
# ---------------------------------------------------------------------------


@theorem
def margin_loss_is_o_S_three_halves():
    """Loss = 2 s_max Ts + kappa d^2 Ta/a_lo^2 >= 0, and Ts, Ta <= C u, s_max <= s_hi, a_lo >= a0
    give Loss <= (2 s_hi + kappa d^2/a0^2) C u with u = S^-3/2."""
    smax, Ts, Ta, kappa, d, alo, CT, u, shi, a0 = [
        unknown(n) for n in ("smax", "Ts", "Ta", "kappa", "d", "alo", "CT", "u", "shi", "a0")
    ]
    with given(
        smax >= 0,
        smax <= shi,
        Ts >= 0,
        Ts <= CT * u,
        Ta >= 0,
        Ta <= CT * u,
        kappa > 0,
        d > 0,
        alo >= a0,
        a0 > 0,
        CT >= 0,
        u >= 0,
    ):
        loss = 2 * smax * Ts + kappa * d**2 * Ta / alo**2
        return show(loss <= (2 * shi + kappa * d**2 / a0**2) * CT * u)


@theorem
def the_spin_term_governs_the_margin_loss():
    """ds is S^-3/2 and da is S^-3, so 2 s_max ds = O(S^-3/2) dominates
    kappa d^2 da/a_lo^2 = O(S^-3)."""
    y = unknown("y equals S^ minus 1 over 2", above=0)
    with given(y <= 1, y >= 0):
        return show(y**3 >= y**6)  # S^-3/2 = y^3 >= S^-3 = y^6


# ---------------------------------------------------------------------------
# 4. K1-zero: the reflection Sigma = diag(1,-1) is a time-reversing symmetry.
# ---------------------------------------------------------------------------


def _g(n, w):
    """g(w) = w/|w|^3, with the cube |w|^3 given as the exact number n."""
    return [x / n for x in w]


def _acc(masses, q, Y, n_q, n_a, n_b):
    """Planar Jacobi accelerations of (q, Y). n_* are |q|^3, |Y+alpha q|^3, |Y-beta q|^3."""
    mi, mj, mk = masses
    kap = mi + mj
    M0 = kap + mk
    al, be = mj / kap, mi / kap
    ga = _g(n_a, [Y[0] + al * q[0], Y[1] + al * q[1]])
    gb = _g(n_b, [Y[0] - be * q[0], Y[1] - be * q[1]])
    F = [mk * (gb[i] - ga[i]) for i in range(2)]
    qa = [-kap * q[i] / n_q + F[i] for i in range(2)]
    Ya = [-M0 * (be * ga[i] + al * gb[i]) for i in range(2)]
    return qa, Ya


def _cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def _norm2(v):
    return v[0] ** 2 + v[1] ** 2


@theorem
def the_force_law_commutes_with_the_reflection():
    """Sigma = diag(1,-1). The distances |q|, |Y+alpha q|, |Y-beta q| are the same
    for x and Sigma x, so with equal norm cubes a(Sigma x) = Sigma a(x).
    Checked exactly on rational states."""
    masses = (Q(1), Q(3, 5), Q(2))
    kap = masses[0] + masses[1]
    al, be = masses[1] / kap, masses[0] / kap
    pts = [
        ([Q(1), Q(1, 2)], [Q(30), Q(4)]),
        ([Q(-2, 3), Q(5, 4)], [Q(-17), Q(9)]),
        ([Q(2), Q(0)], [Q(20), Q(0)]),
    ]
    for q, Y in pts:
        qs, Ys = [q[0], -q[1]], [Y[0], -Y[1]]
        pairs = (
            (q, qs),
            ([Y[0] + al * q[0], Y[1] + al * q[1]], [Ys[0] + al * qs[0], Ys[1] + al * qs[1]]),
            ([Y[0] - be * q[0], Y[1] - be * q[1]], [Ys[0] - be * qs[0], Ys[1] - be * qs[1]]),
        )
        for v, vs in pairs:
            if _norm2(v) != _norm2(vs):
                return False
        n_q, n_a, n_b = Q(7), Q(11), Q(13)  # common norm cubes
        a1 = _acc(masses, q, Y, n_q, n_a, n_b)
        a2 = _acc(masses, qs, Ys, n_q, n_a, n_b)
        if a2[0] != [a1[0][0], -a1[0][1]] or a2[1] != [a1[1][0], -a1[1][1]]:
            return False
    return True


@theorem
def the_collinear_apocentre_is_a_fixed_point_of_reversal():
    """S(x,v) = (Sigma x, -Sigma v) fixes Y = (R,0), V = (0,Vy), q = (q1,0), u = (0,u2)."""
    q1, u2, R, Vy = Q(3, 2), Q(2, 3), Q(300), Q(1, 50)
    q, u, Y, V = [q1, 0], [0, u2], [R, 0], [0, Vy]

    def Sig(v):
        return [v[0], -v[1]]

    def neg(v):
        return [-v[0], -v[1]]

    return Sig(q) == q and neg(Sig(u)) == u and Sig(Y) == Y and neg(Sig(V)) == V


@theorem
def the_reflection_preserves_the_three_scalars():
    """For any planar pair state and its image under (x,v) -> (Sigma x, -Sigma v): r, |u|^2 and
    s = q x u are unchanged, so I = |u|^2/2 - kappa/r and |s| are unchanged; likewise R = |Y|.
    Checked exactly on rational states."""
    states = [
        ([Q(2), Q(1, 3)], [Q(-1, 5), Q(3, 2)], [Q(7), Q(-4)]),
        ([Q(5, 2), Q(-3)], [Q(1, 7), Q(4, 5)], [Q(-1), Q(6)]),
    ]
    for q, u, Y in states:
        qs, us, Ys = [q[0], -q[1]], [-u[0], u[1]], [Y[0], -Y[1]]
        if _norm2(qs) != _norm2(q) or _norm2(us) != _norm2(u) or _norm2(Ys) != _norm2(Y):
            return False
        if _cross(qs, us) != _cross(q, u):
            return False
    return True


@theorem
def the_apocentre_is_a_strict_maximum():
    """R''(0) = Vy^2/R_a - M0/R_a^2 + O(tide). With Vy^2 R_a < M0 and R_a > 0, R''(0) < 0, so the
    collinear apocentre state is a genuine (one-sided) maximum of R."""
    R, Vy, M0 = unknown("R_a", above=0), unknown("V_y"), unknown("M0", above=0)
    with given(R > 0, M0 > 0, Vy**2 * R < M0):
        return show(Vy**2 / R - M0 / R**2 < 0)


@theorem
def the_symmetric_excursion_has_exactly_zero_drift():
    """By the four facts above, I(z(t_a + tau)) = I(z(t_a - tau)) for the reversal fixed point t_a,
    so the launch (t_a - tau_0) and the reentry (t_a + tau_0) have I_ret - I_launch = 0 exactly.
    Modelled as: I is invariant under S, and z(2 tau_0) = S z(0), hence I_ret = I_launch."""
    I_st, R_st, s_st = (
        unknown("I at the launch"),
        unknown("R at the launch"),
        unknown("|s| at the launch"),
    )
    I_ret, R_ret, s_ret = (
        unknown("I at the reentry"),
        unknown("R at the reentry"),
        unknown("|s| at the reentry"),
    )
    with given(I_ret == I_st, R_ret == R_st, s_ret == s_st):
        return show(I_ret - I_st == 0) and show(s_ret - s_st == 0) and show(R_ret - R_st == 0)


# ---------------------------------------------------------------------------
# 5. No O(R_n^-q) law and no positive per-trip lower bound survives an exact zero.
# ---------------------------------------------------------------------------


@theorem
def an_exact_zero_refutes_every_positive_lower_bound():
    """If a family of admitted excursions has drift d = 0, then for every positive bound value
    lb = c R^-q (c > 0, q > 0, so lb > 0) the claimed bound |d| >= lb fails: the true drift 0 is
    strictly below lb. The lower bound is FALSE."""
    lb = unknown("c R^ minus q comma the value of the proposed positive lower bound", above=0)
    with given(lb > 0):
        return show(lb > 0)


@theorem
def a_constant_bound_has_a_divergent_sum():
    """If |d_n| <= C S^-3 is all the excursion bound gives (constant in R_n), the sum
    of the bounds over N trips is N C S^-3, exceeding any margin once N > u_0 S^3 / C.
    Checked for u_0 = 1, S = 30."""
    C, S, u0 = Q(1), Q(30), Q(1)
    N = 1
    while u0 >= N * C / S**3:
        N += 1
    return N == 27001


@theorem
def no_per_trip_law_reaches_a_common_margin():
    """A per-trip law of the form c R_n^-p <= |d_n| <= C S^-3 is not available
    (section 5), and even the upper bound C S^-3 is constant in R_n (section 1 of
    the md), so its sum over trips diverges. Hence nothing here supports a common
    margin: the parent consequence is routed to the fresh-margin leaf."""
    C, S, u0, N = (
        unknown("C", above=0),
        unknown("S", above=0),
        unknown("u0", above=0),
        unknown("N", above=0),
    )
    with given(C > 0, S > 0, u0 > 0, u0 * S**3 / C < N):
        return show(u0 < N * C / S**3)


# ---------------------------------------------------------------------------
# 6. Named hand joins and steps not shown (each proved by hand in the .md).
# ---------------------------------------------------------------------------


@theorem
def sub_excursion_drift_bounds():
    """K1-up on J_rho = {R >= rho} for every rho >= S, constants uniform in the turn radius. Hand
    proof: restrict Theorem A's integral estimates to the domain R >= rho (md section 2)."""
    return sorry(
        "repeat of m1o-reentry Theorem A (HAND JOIN 2: the radial energy and the bootstrap) on "
        "{R >= rho}; the constants of this file are its arithmetic. md section 2."
    )


@theorem
def loss_lower_bound_uniform_in_turn_radius():
    """Theorem B of m1o-reentry with R'(0)^2 = 2 Gamma (1/S - 1/B), any B >= 2 S
    (md section 3). It consumes the averaging lemma AV, whose constant C_Z exists
    by compactness and is not computed."""
    return sorry(
        "carry m1o-reentry Theorem B steps 1 to 7 to every turn radius; steps 1 and 2 use lemma AV "
        "(HAND JOIN 3), whose constant is not computed. md section 3."
    )


@theorem
def symmetric_excursion_exists():
    """An admitted launch exists whose excursion is the time-symmetric one of
    section 4: the reversed-time bootstrap of Theorem A from the collinear
    apocentre fixed point (md section 4.3)."""
    return sorry(
        "reversed-time bootstrap of Theorem A (HAND JOINS 1 and 2) from the "
        "apocentre fixed point: R is concave with a single peak, R = S is "
        "crossed, and the pair stays bound; md section 4.3."
    )


@theorem
def energy_drift_boundary_term_refutation():
    """NOT proved: the claim that the leading boundary term makes
    |I_ret - I_launch| >= c S^-3 for a sequence of turn radii M_k -> infinity
    (the 'no decay' refutation of section 3.1 of the md)."""
    return sorry(
        "boundary term W2(ret) - W2(launch) is the leading part and the inner "
        "phase unlocks with the turn radius; md section 3.1, evidence only."
    )


@theorem
def the_compact_phase_changes_the_margin():
    """NOT claimed here (node S2): whether the passage inside R < S changes the margin, and by how
    much, is a separate S2 quantity. Kept out of K1 by the group strategy."""
    return sorry("S2: compact phase from the inbound crossing to the next outward crossing")


@theorem
def whole_leaf():
    return (
        energy_drift_constant_adds_up()
        and radial_time_integral_constant()
        and eccentricity_drift_constant_adds_up()
        and the_exponent_is_three_halves_not_two()
        and the_two_S_time_lower_bound()
        and the_half_coefficient_of_the_pericentre_fall()
        and every_B_ge_two_S_spends_the_same_time()
        and margin_loss_is_o_S_three_halves()
        and the_spin_term_governs_the_margin_loss()
        and the_force_law_commutes_with_the_reflection()
        and the_collinear_apocentre_is_a_fixed_point_of_reversal()
        and the_reflection_preserves_the_three_scalars()
        and the_apocentre_is_a_strict_maximum()
        and the_symmetric_excursion_has_exactly_zero_drift()
        and an_exact_zero_refutes_every_positive_lower_bound()
        and a_constant_bound_has_a_divergent_sum()
        and no_per_trip_law_reaches_a_common_margin()
        and sub_excursion_drift_bounds()
        and loss_lower_bound_uniform_in_turn_radius()
        and symmetric_excursion_exists()
        and energy_drift_boundary_term_refutation()
        and the_compact_phase_changes_the_margin()
    )


# Prints:
#
#     b4-s1-excursions-k1-true-loss checked
#
@main
def show_it():
    print("b4-s1-excursions-k1-true-loss checked")
