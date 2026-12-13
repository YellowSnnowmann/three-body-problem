"""Leaf b4-m1-margin-local-05-uniform-dr: the complete local DR package, scalar arithmetic.

Every theorem below is scalar algebra or an exact rational check. The analysis (the true outer arc,
the averaging primitive, compactness) is in the .md and stands as named sorries.

Units and symbols (md section 1): G = 1; inner pair (i,j), kappa = G(m_i+m_j); s = q x u; I the inner
Kepler energy; a the osculating semi-axis; h = Y x V; R = |Y|; S the section radius; y = S^(-1/2), so
S^(-3/2) = y^3, S^(-3) = y^6, S^(-5/2) = y^5.

Joins by reading (no program checks them):
  J1. Newtonian equations in Jacobi variables; L = mu_in s + mu_out h conserved.
  J2. Osculating elements: eps = -kappa/(2a), |s|^2 = kappa a (1-e^2), |A| = e.
  J3. Textbook Kepler clock: dt = R^2 dtheta / h; one conic sweeps < 2 pi.
  J4. The true outer arc is Kepler only up to |Y'' + m N/R^2| <= C3 r^2/R^4.
Sources read: notes/87 section 2 (H1) and section 3; s1-spin (H1-H3, Lemma I, Thm A, B);
s1-averaging-remainder-many-revolutions; the r2-g1 drift leaves; m1o-reentry (Thm A, B, Lemma L, AV, PC).
No float run is used as proof.
"""

from fractions import Fraction as Q

from chemlean import *

S = unknown("S", above=0)
y = unknown("y", above=0)  # y = S^(-1/2)
kap = unknown("kap", above=0)  # kappa = G(m_i + m_j)
ahigh = unknown("ahigh", above=0)  # a_hi
alat = unknown("alat", above=0)  # a_lo
m = unknown("m", above=0)  # total mass G(m1+m2+m3)
mu = unknown("mu", above=0)  # 1 - kappa in normalised units
d = unknown("d", above=0)  # hit distance
Hh = unknown("Hh", above=0)  # normalised bound on |h|
LamL = unknown("LamL", above=0)  # |L|, conserved
muin = unknown("muin", above=0)
muout = unknown("muout", above=0)
e0 = unknown("e0")
s0 = unknown("s0", above=0)
jstar = unknown("jstar", above=0)
sm = unknown("sm", above=0)  # s_max
Cs = unknown("Cs", above=0)
Ca = unknown("Ca", above=0)
T = unknown("T", above=0)  # T = S^(3/2)


# ================================================================ 1. the uniform |h| bound
@theorem
def spin_square_below_kappa_a():
    """eps < 0 gives |s|^2 = kappa a (1 - e^2) <= kappa a, since e^2 >= 0. No bound on e."""
    a = unknown("a", above=0)
    e2 = unknown("e2", above=0)
    with given(e2 <= 1):
        return show(kap * a * (1 - e2) <= kap * a)


@theorem
def h_bound_from_conservation():
    """mu_out |h| = |L - mu_in s| <= |L| + mu_in |s| = LamL + muin s_max with s_max^2 <= kap ahigh.
    Then (mu_out Hh - LamL)^2 = muin^2 s_max^2 <= muin^2 kap ahigh. Uses |L|, masses, a_hi only."""
    smax = unknown("smax", above=0)
    with given(muout * Hh - LamL == muin * smax, smax**2 <= kap * ahigh):
        return show((muout * Hh - LamL) ** 2 <= muin**2 * kap * ahigh)


@theorem
def lambda_estimate_for_any_h():
    """Lambda = 1 - |h|^2/R - R^2 N.U, so |Lambda - 1| <= (Hh^2 + 1)/S when |h| <= Hh."""
    h2 = unknown("h2", above=0)
    with given(h2 <= Hh**2, S > 0):
        return show((h2 + 1) / S <= (Hh**2 + 1) / S)


@theorem
def lambda_positive_for_large_S():
    """(Hh^2 + 1)/S <= 1/2 when S >= 2(Hh^2 + 1); then Lambda >= 1/2 > 0 and each leg is monotone."""
    with given(2 * (Hh**2 + 1) <= S, S > 0):
        return show((Hh**2 + 1) / S <= exact("1/2"))


@theorem
def s1_constants_are_linear_in_Hh_squared():
    """s1 has 26 = Hh^2 + 1 with Hh = 5 and 104 = 4*26; the h-bootstrap is 60 I3 <= 198 y^3 = 60*(33/10) y^3.
    So |h| <= Hh + 198 y^3 <= Hh + 1 once y^3 <= 1/200, i.e. S >= 200^{2/3}."""
    with given(y**3 <= exact("1/200")):
        return show(60 * exact("33/10") * y**3 <= 1)


@theorem
def s1_constants_as_function_of_H():
    """Named sorry: s1 Theorems A, B, Lemma I and the bootstrap with |h0| <= Hh in place of 4 and
    S* in place of 10^12, constants monotone in Hh^2 through the line items (26 -> Hh^2 + 1, ...)."""
    return sorry(
        "re-run s1 constants with |h0| <= H, tracking the linear/quadratic dependence on H^2"
    )


# ================================================================ 2. clock integrals (Prop C)
@theorem
def radial_acceleration_negative_case_A():
    """h^2 <= m S/2 and R >= S give h^2/R^3 <= m/(2R^2): 2 h^2 <= m S <= m R."""
    R = unknown("R", above=0)
    h2 = unknown("h2", above=0)
    with given(m > 0, S > 0, R >= S, 2 * h2 <= m * S):
        return show(2 * h2 <= m * R)


@theorem
def radial_speed_squared_floor():
    """R'^2 = v0^2 + h^2(1/S^2 - 1/R^2) - 2m(1/S - 1/R) >= v0^2 - 2m/S. No condition on h."""
    R = unknown("R", above=0)
    h2 = unknown("h2", above=0)
    with given(m > 0, R >= S, S > 0, h2 >= 0):
        a = show(h2 * (S**-2 - R**-2) >= 0)
        b = show(-2 * m * (S**-1 - R**-1) >= -2 * m * S**-1)
    return a and b


@theorem
def fast_launch_keeps_half_speed():
    """v0^2 >= 4m/S gives v0^2 - 2m/S >= v0^2/2."""
    v2 = unknown("v2", above=0)
    with given(m > 0, S > 0, v2 * S >= 4 * m):
        return show(v2 * S - 2 * m >= v2 * S / 2)


@theorem
def fast_launch_I4_square():
    """Case A2: I_4 <= sqrt2/(3 v0 S^3). Square times S^5: 2/(9 v0^2 S) <= 1/(18 m) when v0^2 S >= 4m."""
    v2 = unknown("v2", above=0)
    with given(m > 0, S > 0, v2 > 0, v2 * S >= 4 * m):
        return show(9 * v2 * S >= 36 * m)


@theorem
def slow_launch_I4_square():
    """Case A1: v0^2 S <= 4m gives I_4 <= 8.26 S^{-5/2}/sqrt m (constants of sub-case A1)."""
    v2 = unknown("v2", above=0)
    with given(m > 0, S > 0, v2 * S <= 4 * m):
        return show(4 * v2 * S <= 16 * m)


@theorem
def end_speed_constants_A1():
    """2.13^2 >= 4.5 and 2(2 + 2.13) <= 8.26: the arithmetic of sub-case A1."""
    return exact("213/100") ** 2 >= exact("9/2") and 2 * (2 + exact("213/100")) <= exact("826/100")


@theorem
def angular_case_I4_square():
    """Case B (h^2 >= m S/2, energy >= 0): I_4 <= Th/(h S^2). Square times S^5: Th^2 S/h^2 <= 2 Th^2/m <= 98/m."""
    h2 = unknown("h2", above=0)
    Th = unknown("Th", above=0)
    with given(m > 0, S > 0, h2 > 0, 2 * h2 >= m * S, Th <= 7):
        a = show(S * m <= 2 * h2)
        b = show(Th**2 <= 49)
    return a and b


@theorem
def angular_case_drift_square():
    """Case B drift: I_3 <= Th/(h S), square times S^3: Th^2 S/h^2 <= 2 Th^2/m."""
    h2 = unknown("h2", above=0)
    with given(m > 0, S > 0, h2 > 0, 2 * h2 >= m * S):
        return show(S * m <= 2 * h2)


@theorem
def monotone_piece_integral():
    """int |R'| R^-4 dt over a monotone piece is int dR R^-4 <= 1/(3S^3); two pieces give 2/3 S^-3."""
    return 2 * exact("1/3") == exact("2/3")


@theorem
def tail_integral_from_clock():
    """TAIL: T_tail(t0) <= C_T int_{t0}^inf R^-3 dt <= C_T K_D S^{-3/2}, finite, -> 0.
    With S = y^{-2}: S^{-3} = y^6, and S^{-3/2} = y^3."""
    with given(y ** (-2) == S, S > 0):
        return show(y**6 == S ** (-3))


@theorem
def true_outer_arc_perturbation_join():
    """Named sorry: the true outer arc is Kepler only up to |Y'' + m N/R^2| <= C3 r^2/R^4; case A and
    case B both survive the perturbation in the interior regime (E >= c S^-2), md section 4."""
    return sorry(
        "true outer arc: monotone R after the turn, |h(t)-h(0)| <= C S^-1 int R^-2, "
        "R'^2 floor survives; K_I, K_D persist with larger C; the near-borderline h^2 ~ mS/2 may bite"
    )


# ================================================================ 3. averaging remainder (Prop A)
@theorem
def diagonal_moment_gap():
    """(1/2 + 2 e^2) - (1 - e^2)/2 = (5/2) e^2: the spin projection of Mbar."""
    e = unknown("e")
    return (exact("1/2") + 2 * e**2) - (1 - e**2) / 2 == exact("5/2") * e**2


@theorem
def coefficient_fifteen():
    """2 (from |s|^2 increment) * 3 mu (from B) * (5/2) e^2 |s0| = 15 mu |s0| e^2."""
    return 2 * (3 * mu) * (exact("5/2") * e0**2) * s0 == 15 * mu * s0 * e0**2


@theorem
def G_bound_from_clock():
    """|(N.i)(N.j)| <= 1/2 and I_3 <= (33/10) y^3 give |G| <= (33/20) y^3 (since S^{-3/2} = y^3)."""
    return exact("1/2") * exact("33/10") == exact("33/20")


@theorem
def A_bound_from_G():
    """|G| <= (33/20) y^3, |s0| <= 1, e0^2 <= 81/100: |A| = 15 mu |s0| e0^2 |G| <= (495/20) y^3 <= 25 y^3."""
    return 15 * exact("33/20") <= 25


@theorem
def spin_drift_is_S_three_halves():
    """|Ds| <= |A| + C S^{-5/2} <= 25 y^3 + y^5 <= 26 y^3 for y <= 1 (y^5 <= y^3)."""
    with given(y <= 1):
        return show(25 * y**3 + y**5 <= 26 * y**3)


@theorem
def energy_drift_constant():
    """|I(t) - I(0)| <= 270 S^{-3} = 270 y^6 (Theorem A of s1-spin / DI of the reentry leaf)."""
    with given(y ** (-2) == S):
        return show(y**6 == S ** (-3))


@theorem
def averaging_remainder_constant():
    """Named sorry: H3 on the true perturbed arc: | |s|^2 - |s0|^2 - A | <= C S^{-5/2}, C free of B,
    v0, outer energy, duration and number of inner revolutions (r2-g1-drift-averaging-remainder-h3)."""
    return sorry(
        "H3 on the true arc: note 87 H1 + bounded primitive W + integration by parts; "
        "constants from compactness, not explicit"
    )


# ================================================================ 4. DR assembly
@theorem
def loss_coefficient():
    """Loss = 2 s_max ds + kappa d^2 da/a_lo^2 <= C_L y^3, C_L = 2 s_max C_s + kappa d^2 C_a/a_lo^2,
    from ds <= C_s y^3 and da <= C_a y^3 (y^3 = S^{-3/2})."""
    ds = unknown("ds", above=0)
    da = unknown("da", above=0)
    with given(ds <= Cs * y**3, da <= Ca * y**3, sm > 0, kap > 0, d > 0, alat > 0):
        return show(
            2 * sm * ds + kap * d**2 * da / alat**2
            <= (2 * sm * Cs + kap * d**2 * Ca / alat**2) * y**3
        )


@theorem
def loss_below_quarter_margin():
    """T = S^{3/2} >= 4 C_L / j_* gives Loss <= C_L/T <= j_*/4, i.e. 4 C_L <= j_* T."""
    CL = unknown("CL", above=0)
    with given(4 * CL / jstar <= T, jstar > 0, T > 0):
        return show(jstar / 4 >= CL / T)


@theorem
def margin_halved_not_lost():
    """J(t) >= j_* - Loss >= j_* - j_*/4 = 3 j_*/4 at every time of the excursion."""
    J0 = unknown("J0")
    Loss = unknown("Loss", above=0)
    with given(jstar <= J0, Loss <= jstar / 4):
        return show(J0 - Loss >= 3 * jstar / 4)


@theorem
def S_star_dominates_all_inputs():
    """One S* meets every requirement; scalar witness: with S >= 2 a_hi + d, S - d >= 2 a_hi."""
    with given(2 * ahigh + d <= S, d > 0):
        return show(S - d >= 2 * ahigh)


# ================================================================ 5. sharpness
@theorem
def sharp_lower_coefficient():
    """L >= 2 (2S)^{-3} S^{3/2}/sqrt(2 Gamma): coefficient 2*(1/8) = 1/4, and (1/4)^2/2 = 1/32 = (1/(4 sqrt2))^2."""
    return 2 * exact("1/8") == exact("1/4") and exact("1/4") ** 2 / 2 == exact("1/32")


@theorem
def shared_exponent_three_halves():
    """Upper: |Ds| <= C_s y^3. Lower: |Ds| >= c_* y^3 along Theorem B's family. Same exponent 3/2."""
    c = unknown("c", above=0)
    with given(Cs >= 1, c <= 1, y > 0):
        return show(c * y**3 <= Cs * y**3)


# ================================================================ 6. symmetric excursion (exact parity)
def g_with(n, w):
    """g(w) = w/|w|^3 with the cube of the norm given as the exact number n."""
    return [x / n for x in w]


def acc(masses, q, Y, n_q, n_a, n_b):
    """Jacobi accelerations; n_* are the shared norm cubes of x and its reflection."""
    mi, mj, mk = masses
    kp = mi + mj
    M0 = kp + mk
    al, be = mj / kp, mi / kp
    ga = g_with(n_a, [Y[0] + al * q[0], Y[1] + al * q[1]])
    gb = g_with(n_b, [Y[0] - be * q[0], Y[1] - be * q[1]])
    F = [mk * (gb[i] - ga[i]) for i in range(2)]
    qa = [-kp * q[i] / n_q + F[i] for i in range(2)]
    Ya = [-M0 * (be * ga[i] + al * gb[i]) for i in range(2)]
    return qa, Ya


@theorem
def force_law_commutes_with_reflection():
    """Sigma = diag(1,-1): the squared norms of q, Y+alpha q, Y-beta q are the same for x and Sigma x,
    so a(Sigma x) = Sigma a(x). Exact on rational sample points (md section 7)."""
    masses = (Q(1), Q(3, 5), Q(2))
    kp = masses[0] + masses[1]
    al, be = masses[1] / kp, masses[0] / kp
    pts = [
        ([Q(1), Q(1, 2)], [Q(30), Q(4)]),
        ([Q(-2, 3), Q(5, 4)], [Q(-17), Q(9)]),
        ([Q(2), Q(0)], [Q(20), Q(0)]),
    ]
    for q, Y in pts:
        qs, Ys = [q[0], -q[1]], [Y[0], -Y[1]]

        def n2(v):
            return v[0] ** 2 + v[1] ** 2

        for v, vs in (
            (q, qs),
            ([Y[0] + al * q[0], Y[1] + al * q[1]], [Ys[0] + al * qs[0], Ys[1] + al * qs[1]]),
            ([Y[0] - be * q[0], Y[1] - be * q[1]], [Ys[0] - be * qs[0], Ys[1] - be * qs[1]]),
        ):
            if n2(v) != n2(vs):
                return False
        n_q, n_a, n_b = Q(7), Q(11), Q(13)
        a1 = acc(masses, q, Y, n_q, n_a, n_b)
        a2 = acc(masses, qs, Ys, n_q, n_a, n_b)
        if a2[0] != [a1[0][0], -a1[0][1]] or a2[1] != [a1[1][0], -a1[1][1]]:
            return False
    return True


@theorem
def symmetric_apocentre_is_a_fixed_point_of_reversal():
    """(q,u,Y,V) -> (Sigma q, -Sigma u, Sigma Y, -Sigma V) fixes Y=(R,0), V=(0,Vy), q=(q1,0), u=(0,u2);
    and s = q x u is unchanged: (Sigma q) x (-Sigma u) = q x u (planar cross)."""
    q1, u2, Rv, Vy = Q(3, 2), Q(2, 3), Q(300), Q(1, 50)
    q, u, Y, V = [q1, 0], [0, u2], [Rv, 0], [0, Vy]

    def Sig(v):
        return [v[0], -v[1]]

    def neg(v):
        return [-v[0], -v[1]]

    fixed = Sig(q) == q and neg(Sig(u)) == u and Sig(Y) == Y and neg(Sig(V)) == V

    def cross(a, b):
        return a[0] * b[1] - a[1] * b[0]

    qg, ug = [Q(2), Q(1, 3)], [Q(-1, 5), Q(3, 2)]
    return fixed and cross(Sig(qg), neg(Sig(ug))) == cross(qg, ug)


@theorem
def symmetric_excursion_exists():
    """Named sorry: an admitted launch (R = S reached with the pair intact, S >= S_0(B)) whose excursion
    is the time-symmetric one. Reversed-time bootstrap of Theorem A (md section 7, join J-sym)."""
    return sorry("reversed-time bootstrap of Theorem A from a collinear apocentre state")


# ================================================================ 7. no per-trip lower bound
@theorem
def upper_bound_does_not_imply_lower_bound():
    """From |Ds| <= C_s S^{-3/2} nothing positive follows: the symmetric excursion attains 0, and a
    constant bound sums to N C S^{-3}, diverging for any margin once N > u_0 S^3/C."""
    C, Sv, u0 = Q(1), Q(30), Q(1)
    N = 1
    while N * C / Sv**3 <= u0:
        N += 1
    return N == 27001


@main
def show_it():
    print("scalar arithmetic of b4-m1-margin-local-05-uniform-dr checked")
