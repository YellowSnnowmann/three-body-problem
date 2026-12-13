"""Exact checks for the lemma r2-g4-ledger-K1-per-trip-margin-loss-true-flow (node M1 / g4-ledger).

Joins by reading (no program checks them; they are in the md):
  1. The trip is the excursion R = S to R = S, not the full map to the next launch (md section 1, join 1).
  2. Theorem A and Theorem B of m1o-reentry-same-pair-gap-floor were read, not re-derived. Their
     hand proofs are used. Here only the arithmetic of their constants is rechecked.
  3. The sub-excursion form, the extension of Theorem B to every turn radius, the averaging sketch
     and the symmetric-orbit existence are hand joins and named sorries below.
  4. Notes 105 to 108 were not read. Note 109 was read in part (sections 1 to 3).
No float is used. The float runs of the md are evidence only.
"""

from fractions import Fraction as Q

from chemlean import *

# ------------------------------------------------------------------ constants of K1-up


@theorem
def the_energy_drift_constant_adds_up():
    """theta = 1/2, r+ = 4 a0 (a0 = 1). Boundary terms: 2 * mu r+^2/theta^3 = 256.
    Integral term: 12 r+^2 theta^-4 * (2/3) = 2048. Sum 2304. The H_B term: 12 r+^2 theta^-4 * (16/3) = 16384."""
    theta = Q(1, 2)
    rp2 = Q(16)
    boundary = 2 * rp2 / theta**3
    integral = 12 * rp2 / theta**4 * Q(2, 3)
    hterm = 12 * rp2 / theta**4 * Q(16, 3)
    return boundary == 256 and integral == 2048 and boundary + integral == 2304 and hterm == 16384


@theorem
def the_radial_time_integral_constant():
    """L <= 8 sqrt2/(3 sqrt gamma) rho^-3/2 with gamma >= M0/2 gives 16/(3 sqrt M0).
    Squares: 128/(9 gamma) at gamma = M0/2 equals 256/(9 M0) (M0 = 1 scaled out)."""
    M0 = Q(1)
    gamma = M0 / 2
    return Q(128, 9) / gamma == Q(256, 9) / M0


@theorem
def the_eccentricity_drift_constant_adds_up():
    """4 sqrt(2/kappa) r+^{3/2} theta^-3 L with r+ = 4: r+^{3/2} = 8, theta^-3 = 8, L const 16/3.
    The rational part is 4 * 8 * 8 * 16/3 = 4096/3, times sqrt2/sqrt(kappa M0)."""
    return 4 * 8 * 8 * Q(16, 3) == Q(4096, 3)


# ------------------------------------------------------------------ the lower bound on L for every turn radius


@theorem
def the_time_in_two_S_lower_bound():
    """L >= 2 (2S)^-3 S^{3/2}/sqrt(2 Gamma). The coefficient of S^{-3/2}/sqrt(Gamma) squared:
    (2/8)^2/2 = 1/32 = (1/(4 sqrt2))^2."""
    return (Q(2, 8)) ** 2 / 2 == Q(1, 32) and Q(1, 4) ** 2 / 2 == Q(1, 32)


@theorem
def the_half_coefficient_of_the_pericentre_fall():
    """(18/5)/(4 sqrt2) has square 324/25/32 = 81/200. Half of it is 9 sqrt2/40, square 81*2/1600 = 81/800.
    And 81/800 = (1/4)(81/200)."""
    full2 = Q(18, 5) ** 2 / 32
    half2 = Q(81 * 2, 1600)
    return full2 == Q(81, 200) and half2 == Q(81, 800) and half2 == full2 / 4


# ------------------------------------------------------------------ reflection symmetry (exact)


def g_with(n, w):
    """g(w) = w/|w|^3, with the cube of the norm given as the exact number n."""
    return [x / n for x in w]


def acc(masses, q, Y, n_q, n_a, n_b):
    """Jacobi accelerations. n_* are |q|^3, |Y + alpha q|^3, |Y - beta q|^3, shared by x and its reflection."""
    mi, mj, mk = masses
    kap = mi + mj
    M0 = kap + mk
    al, be = mj / kap, mi / kap
    ga = g_with(n_a, [Y[0] + al * q[0], Y[1] + al * q[1]])
    gb = g_with(n_b, [Y[0] - be * q[0], Y[1] - be * q[1]])
    F = [mk * (gb[i] - ga[i]) for i in range(2)]
    qa = [-kap * q[i] / n_q + F[i] for i in range(2)]
    Ya = [-M0 * (be * ga[i] + al * gb[i]) for i in range(2)]
    return qa, Ya


@theorem
def the_force_law_commutes_with_the_reflection():
    """Sigma = diag(1,-1). The squared norms of q, Y + alpha q, Y - beta q are the same for x and Sigma x
    (checked exactly). With equal norm cubes, a(Sigma x) = Sigma a(x). This is the symmetry of md section 5."""
    masses = (Q(1), Q(3, 5), Q(2))
    kap = masses[0] + masses[1]
    al, be = masses[1] / kap, masses[0] / kap
    pts = [([Q(1), Q(1, 2)], [Q(30), Q(4)]), ([Q(-2, 3), Q(5, 4)], [Q(-17), Q(9)]), ([Q(2), Q(0)], [Q(20), Q(0)])]
    for q, Y in pts:
        qs, Ys = [q[0], -q[1]], [Y[0], -Y[1]]

        def n2(v):
            return v[0] ** 2 + v[1] ** 2

        for v, vs in ((q, qs), ([Y[0] + al * q[0], Y[1] + al * q[1]], [Ys[0] + al * qs[0], Ys[1] + al * qs[1]]),
                      ([Y[0] - be * q[0], Y[1] - be * q[1]], [Ys[0] - be * qs[0], Ys[1] - be * qs[1]])):
            if n2(v) != n2(vs):
                return False
        n_q, n_a, n_b = Q(7), Q(11), Q(13)  # any shared positive values stand for the common norm cubes
        a1 = acc(masses, q, Y, n_q, n_a, n_b)
        a2 = acc(masses, qs, Ys, n_q, n_a, n_b)
        if a2[0] != [a1[0][0], -a1[0][1]] or a2[1] != [a1[1][0], -a1[1][1]]:
            return False
    return True


@theorem
def the_collinear_apocentre_state_is_a_fixed_point_of_reversal():
    """(x, v) -> (Sigma x, -Sigma v) fixes Y = (R,0), V = (0,Vy), q = (q1,0), u = (0,u2).
    And s = q x u is unchanged by it: (Sigma q) x (-Sigma u) = q x u (planar cross, scalar)."""
    q1, u2, R, Vy = Q(3, 2), Q(2, 3), Q(300), Q(1, 50)
    q, u, Y, V = [q1, 0], [0, u2], [R, 0], [0, Vy]

    def Sig(v):
        return [v[0], -v[1]]

    def neg(v):
        return [-v[0], -v[1]]

    fixed = Sig(q) == q and neg(Sig(u)) == u and Sig(Y) == Y and neg(Sig(V)) == V

    def cross(a, b):
        return a[0] * b[1] - a[1] * b[0]

    # s for a generic planar pair state and its image
    qg, ug = [Q(2), Q(1, 3)], [Q(-1, 5), Q(3, 2)]
    return fixed and cross(Sig(qg), neg(Sig(ug))) == cross(qg, ug)


# ------------------------------------------------------------------ the sums


@theorem
def a_constant_bound_has_a_divergent_sum():
    """If |d_n| <= C S^-3 is all the excursion bound gives, the sum of the bounds over N trips is N C S^-3,
    exceeding any margin once N > u_0 S^3/C. Checked for u_0 = 1, S = 30, C = 1 exactly."""
    C, S, u0 = Q(1), Q(30), Q(1)
    N = 1
    while N * C / S**3 <= u0:
        N += 1
    return N == 27001


# ------------------------------------------------------------------ not shown


@theorem
def sub_excursion_drift_bounds():
    """K1-up on J_rho for every rho >= S, constants uniform in the turn radius (md section 3)."""
    return sorry("repeat of Theorem A's bootstrap and drift integrals on {R >= rho}; md section 3, hand join")


@theorem
def loss_lower_bound_uniform_in_turn_radius():
    """Theorem B of the reentry leaf with R'(0)^2 = 2 Gamma (1/S - 1/B), any B >= 2S (md section 4)."""
    return sorry("carry Theorem B steps 1 to 7 to every turn radius; needs lemma AV; md section 4, hand join")


@theorem
def energy_drift_not_decaying():
    """|I_ret - I_launch| >= c S^-3 along a sequence of turn radii tending to infinity (md section 4)."""
    return sorry("boundary term W2(ret) - W2(launch) is the leading part; inner phase unlocks with the turn radius")


@theorem
def symmetric_excursion_exists():
    """An admitted launch exists whose excursion is the time-symmetric one of md section 5."""
    return sorry("reversed-time bootstrap of Theorem A from a collinear apocentre state; md section 5, join J-sym")


@theorem
def the_compact_phase_changes_the_margin():
    """NOT claimed. Whether and how much the passage inside R < S changes the margin is node S2."""
    return sorry("S2: compact phase from the inbound crossing to the next outward crossing")
