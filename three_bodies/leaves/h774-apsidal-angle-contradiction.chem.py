"""Checks for leaf h774-apsidal-angle-contradiction (note 187 s.5, last paragraph).

Joins by reading, not checked here (all are listed in the markdown):
  J1. The alignment conclusion of note 100 ss.2-3: from (1) of note 100 at a test
      point with pair 12 closest, and a safe future through a tau-interval of
      length one past it, k x A -> 0 at that point. Only its algebraic core
      (the bracket of s.3 and its case split) is checked here. The named sorry
      `note_100_alignment_at_the_launch` stands for the rest.
  J2. The definitions of A, B, h, s, L, E, Psi, p are those of notes 95 and 183.
  J3. The list of launch conditions in notes 186 s.1 and 187 s.1 is the one quoted
      in the markdown; the example is checked against that list.
  J4. Triangle inequality for the distances |Y + beta q|, |Y - alpha q|.
This file checks the algebra: the apsidal reduction of A, the hypotheses of note
100 (1) from the launch data, the case split of note 100 s.3, the chain that ends
in the contradiction, and every number of the example launch.
"""

from chemlean import *


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def vec(name):
    return tuple(unknown(name + str(i)) for i in (1, 2, 3))


# ---------------------------------------------------------------- section 2


@theorem
def scaled_outer_spin_and_eccentricity_vector():
    """Y = S N, V = z / r with r^2 = S: V x (Y x V) = N |z|^2 - z (N.z) and |Y x V|^2 = S |N x z|^2."""
    N, z = vec("N"), vec("z")
    r, S = unknown("r"), unknown("S")
    with given(r > 0, S == r**2):
        Y = tuple(S * x for x in N)
        V = tuple(x / r for x in z)
        h = cross(Y, V)
        VxH = cross(V, h)
        zz, w = dot(z, z), dot(N, z)
        Nxz = cross(N, z)
        return (
            show(VxH[0] == N[0] * zz - z[0] * w)
            and show(VxH[1] == N[1] * zz - z[1] * w)
            and show(VxH[2] == N[2] * zz - z[2] * w)
            and show(dot(h, h) == S * dot(Nxz, Nxz))
        )


@theorem
def A_lies_in_the_outer_plane():
    """A = V x h / K - N is normal to h = Y x V for any Y, V: so A is normal to m = h/|h|."""
    Y, V = vec("Y"), vec("V")
    R, K = unknown("R"), unknown("K")
    with given(K > 0, R > 0):
        h = cross(Y, V)
        A = tuple(c / K - y / R for c, y in zip(cross(V, h), Y))
        return show(dot(A, h) == 0)


@theorem
def A_dot_N_equals_T_over_K_minus_one():
    """|N| = 1, |z|^2 = w^2 + T: A.N = (|z|^2 - w^2)/K - 1 = T/K - 1 (the identity of 186 s.5)."""
    zz, w, T, K = (unknown(n) for n in ("zz", "w", "T", "K"))
    with given(K > 0, zz == w**2 + T):
        return show((zz - w * w) / K - 1 == T / K - 1)


@theorem
def apsidal_launch_makes_A_a_multiple_of_N():
    """w = 0 gives A_i = (|z|^2/K - 1) N_i exactly, and |z|^2 = T: A = s N with s = T/K - 1."""
    Ni, zi, zz, w, K, T = (unknown(n) for n in ("Ni", "zi", "zz", "w", "K", "T"))
    with given(K > 0, w == 0, zz == w**2 + T):
        A_i = (Ni * zz - zi * w) / K - Ni
        return show(A_i == (T / K - 1) * Ni)


@theorem
def scaled_outer_energy():
    """B = |V|^2/2 - K/R with R = S, |V|^2 = |z|^2/S: B = (|z|^2 - 2K)/(2S); with w = 0 this is (T - 2K)/(2S)."""
    zz, S, K = unknown("zz"), unknown("S"), unknown("K")
    with given(S > 0):
        return show(zz / S / 2 - K / S == (zz - 2 * K) / (2 * S))


@theorem
def apsidal_A_agrees_with_the_conic_identity_of_note_95():
    """Note 95: B = K^2 (|A|^2 - 1) / (2|h|^2). With |A| = |s|, s = T/K - 1, |h|^2 = S T it gives (T-2K)/(2S)."""
    T, K = unknown("T"), unknown("K")
    with given(K > 0, T > 0):
        return show(K**2 * ((T / K - 1) ** 2 - 1) == T * (T - 2 * K))


@theorem
def note_100_P_grows_with_the_launch_radius():
    """P = |h|^2 / K = S T / K >= S mu / K."""
    S, T, K, mu = (unknown(n) for n in ("S", "T", "K", "mu"))
    with given(S > 0, K > 0, mu > 0, T >= mu):
        return show(S * T / K >= S * mu / K)


@theorem
def total_spin_is_at_least_half_the_outer_one():
    """|L| >= rho H - sigma and rho H >= 2 sigma >= 0 give |L|^2 >= (rho H)^2 / 4."""
    Ln, rho, H, sig = (unknown(n) for n in ("Ln", "rho", "H", "sig"))
    with given(rho > 0, H > 0, sig >= 0, Ln >= rho * H - sig, rho * H >= 2 * sig):
        return show(Ln**2 >= (rho * H) ** 2 / 4)


@theorem
def p_squared_is_at_most_four_over_P():
    """p = rho sqrt(K)/|L| (note 183) and |L|^2 >= (rho H)^2/4 give p^2 H^2 <= 4K, so p^2 <= 4/P."""
    pp, Ln2, rho, H, K = (unknown(n) for n in ("pp", "Ln2", "rho", "H", "K"))
    with given(rho > 0, H > 0, K > 0, pp >= 0, pp * Ln2 == rho**2 * K, Ln2 >= (rho * H) ** 2 / 4,
               example=[rho == 1, H == 2, K == 1, Ln2 == 1, pp == 1]):
        return show(rho**2 * pp * H**2 <= 4 * rho**2 * K)


@theorem
def energy_excess_is_small_against_one_over_P():
    """|E + 1/2| <= eta p^2 and p^2 P <= 4 give |E + 1/2| P <= 4 eta: so E + 1/2 = o(1/P) when eta -> 0."""
    x, eta, pp, P = (unknown(n) for n in ("x", "eta", "pp", "P"))
    with given(eta >= 0, P > 0, pp >= 0, pp * P <= 4, x <= eta * pp, -x <= eta * pp):
        return show(x * P <= 4 * eta) and show(-x * P <= 4 * eta)


@theorem
def outer_energy_bound_pins_T_near_2K():
    """2 S B = T - 2K, |B| <= eta p^2, p^2 S T <= 4K: then |T - 2K| T <= 8 eta K."""
    S, T, K, B, eta, pp = (unknown(n) for n in ("S", "T", "K", "B", "eta", "pp"))
    with given(
        S > 0, T > 0, K > 0, eta >= 0, pp >= 0, 2 * S * B == T - 2 * K,
        B <= eta * pp, -B <= eta * pp, pp * S * T <= 4 * K,
        example=[S == 1, T == 2, K == 1, B == 0, eta == 0, pp == 1],
    ):
        return show((T - 2 * K) * T <= 8 * eta * K) and show((2 * K - T) * T <= 8 * eta * K)


@theorem
def scalar_tends_to_plus_one():
    """|T - 2K| T <= 8 eta K and T >= mu > 0 give |s - 1| mu <= 8 eta, where s = T/K - 1."""
    T, K, eta, mu = (unknown(n) for n in ("T", "K", "eta", "mu"))
    with given(K > 0, mu > 0, T >= mu, eta >= 0, (T - 2 * K) * T <= 8 * eta * K, (2 * K - T) * T <= 8 * eta * K):
        return show((T / K - 2) * mu <= 8 * eta) and show((2 - T / K) * mu <= 8 * eta)


@theorem
def scalar_is_at_least_a_half_once_eta_is_small():
    """|s - 1| mu <= 8 eta and 16 eta <= mu give s >= 1/2 > 0: s is nonzero and positive."""
    s, mu, eta = unknown("s"), unknown("mu"), unknown("eta")
    with given(mu > 0, eta >= 0, (1 - s) * mu <= 8 * eta, 16 * eta <= mu):
        return show(s >= 1 / 2)


# ------------------------------------------------- note 100 s.3, the algebra


@theorem
def note_100_bracket_in_the_rotating_frame():
    """Frame (m, e, e'), k = (c, q, 0) with q^2 = 1 - c^2, A = (0, a1, a2) (A normal to m, F = (1-5c^2)/4).

    The bracket X = F A + (5/2)(k.A)(k - c m) is (0, (11-15c^2)/4 a1, F a2).
    """
    c, q, a1, a2 = (unknown(n) for n in ("c", "q", "a1", "a2"))
    with given(q**2 == 1 - c**2):
        F = (1 - 5 * c**2) / 4
        k, m, A = (c, q, 0), (1, 0, 0), (0, a1, a2)
        kA = dot(k, A)
        X = tuple(F * a + (5 / 2) * kA * (ki - c * mi) for a, ki, mi in zip(A, k, m))
        return (
            show(X[0] == 0)
            and show(X[1] == (11 - 15 * c**2) / 4 * a1)
            and show(X[2] == F * a2)
            and show(dot(k, k) == 1)
        )


@theorem
def note_100_two_factors_never_vanish_together():
    """If F = (1-5c^2)/4 = 0 then (11-15c^2)/4 = 2: the two factors of the bracket are never both zero."""
    c2 = unknown("c2")  # stands for c^2
    with given(1 - 5 * c2 == 0):
        return show((11 - 15 * c2) / 4 == 2)


@theorem
def note_100_cross_with_a_vector_normal_to_m():
    """k = (c, q, 0), X = (0, x1, x2): k x X = (q x2, -c x2, c x1). With c != 0 it is zero only if X = 0."""
    c, q, x1, x2 = (unknown(n) for n in ("c", "q", "x1", "x2"))
    k, X = (c, q, 0), (0, x1, x2)
    kX = cross(k, X)
    return show(kX[0] == q * x2) and show(kX[1] == -c * x2) and show(kX[2] == c * x1)


@theorem
def note_100_polar_case_bracket_is_minus_A():
    """|c| = 1: k = c m, F = -1, k - c m = 0, so X = -A; and |k x A|^2 = |A|^2 since A is normal to m."""
    c, a1, a2 = unknown("c"), unknown("a1"), unknown("a2")
    with given(c**2 == 1):
        F = (1 - 5 * c**2) / 4
        k, A = (c, 0, 0), (0, a1, a2)
        kxA = cross(k, A)
        return show(F == -1) and show(dot(kxA, kxA) == a1**2 + a2**2)


@theorem
def note_100_equatorial_case_leaves_k_cross_A():
    """c = 0: k = e = (0, 1, 0), X = A/4 + (5/2)(k.A) k, and k x X = (k x A)/4."""
    a1, a2 = unknown("a1"), unknown("a2")
    k, A = (0, 1, 0), (0, a1, a2)
    X = tuple(a / 4 + (5 / 2) * dot(k, A) * ki for a, ki in zip(A, k))
    kX, kA = cross(k, X), cross(k, A)
    return show(kX[0] == kA[0] / 4) and show(kX[1] == kA[1] / 4) and show(kX[2] == kA[2] / 4)


@theorem
def note_100_alignment_at_the_launch():
    """J1: note 100 ss.2-3 applied at the launch gives k x A -> 0 along the contradiction sequence."""
    return sorry(
        "note 100 ss.2-3: from P -> oo, E + 1/2 = o(1/P), |A| -> 1 at a test point with pair 12 closest "
        "and a safe future over tau in [0, 1] past it, the limiting equation k x [F A + (5/2)(k.A)(k - c m)] = 0 "
        "holds on the window, so k x A -> 0 at the test point (hand argument of note 100, read, not checked)"
    )


# ------------------------------------------------------ sections 3 and 4


@theorem
def spin_components_in_outer_frame():
    """k = (n, l, c) in the orthonormal frame (N, P, N x P): l^2 = 1 - n^2 - c^2 <= 1 - n^2."""
    n, l, c = (unknown(x) for x in ("n", "l", "c"))
    with given(n**2 + l**2 + c**2 == 1):
        return show(l**2 <= 1 - n**2)


@theorem
def cross_with_a_multiple_of_N():
    """|k x (s N)|^2 = s^2 (1 - n^2) for unit k, N with n = k.N."""
    s = unknown("s")
    k, N = vec("k"), vec("N")
    with given(dot(k, k) == 1, dot(N, N) == 1):
        sN = tuple(s * x for x in N)
        kxA = cross(k, sN)
        return show(dot(kxA, kxA) == s**2 * (1 - dot(k, N) ** 2))


@theorem
def transverse_part_bounded_below_by_nl():
    """|nl| >= c0 > 0, n^2 + l^2 <= 1, n^2 <= 1: then l^2 >= c0^2 and 1 - n^2 >= c0^2."""
    n, l, c0 = (unknown(x) for x in ("n", "l", "c0"))
    with given(c0 > 0, (n * l) ** 2 >= c0**2, n**2 + l**2 <= 1, n**2 <= 1):
        return show(l**2 >= c0**2) and show(1 - n**2 >= c0**2)


@theorem
def alignment_defect_has_fixed_lower_bound():
    """s >= 1/2 and 1 - n^2 >= c0^2 give |k x A|^2 = s^2 (1 - n^2) >= c0^2 / 4."""
    s, n, c0 = (unknown(x) for x in ("s", "n", "c0"))
    with given(c0 > 0, s >= 1 / 2, 1 - n**2 >= c0**2):
        return show(s**2 * (1 - n**2) >= c0**2 / 4)


@theorem
def the_apsidal_family_contradicts_alignment():
    """The chain: A = sN, s >= 1/2, |nl| >= c0, so |k x A|^2 >= c0^2/4; note 100 says k x A -> 0."""
    return (
        apsidal_launch_makes_A_a_multiple_of_N()
        and outer_energy_bound_pins_T_near_2K()
        and scalar_tends_to_plus_one()
        and scalar_is_at_least_a_half_once_eta_is_small()
        and cross_with_a_multiple_of_N()
        and spin_components_in_outer_frame()
        and transverse_part_bounded_below_by_nl()
        and alignment_defect_has_fixed_lower_bound()
        and note_100_alignment_at_the_launch()
    )


# ----------------------------------------------------- section 6, example


@theorem
def example_binary_frame():
    """k = (1,2,2)/3, qh = (2,1,-2)/3, uh = k x qh = (-2,2,-1)/3: orthonormal, and qh x uh = k."""
    k = (1 / 3, 2 / 3, 2 / 3)
    qh = (2 / 3, 1 / 3, -2 / 3)
    uh = cross(k, qh)
    return (
        show(uh[0] == -2 / 3) and show(uh[1] == 2 / 3) and show(uh[2] == -1 / 3)
        and show(dot(k, k) == 1) and show(dot(qh, qh) == 1) and show(dot(uh, uh) == 1)
        and show(dot(k, qh) == 0) and show(dot(qh, uh) == 0)
        and all(a == b for a, b in zip(cross(qh, uh), k))
    )


@theorem
def example_inner_state():
    """q = g^2 qh, u = uh / g: r = g^2, |u|^2 = 1/g^2 (circular for unit parameter), s = q x u = g k, eps = -1/(2g^2)."""
    g = unknown("g")
    k = (1 / 3, 2 / 3, 2 / 3)
    qh = (2 / 3, 1 / 3, -2 / 3)
    uh = (-2 / 3, 2 / 3, -1 / 3)
    with given(g > 0):
        q = tuple(g**2 * x for x in qh)
        u = tuple(x / g for x in uh)
        s = cross(q, u)
        return (
            show(dot(q, q) == g**4)
            and show(dot(u, u) == 1 / g**2)
            and show(s[0] == g * k[0]) and show(s[1] == g * k[1]) and show(s[2] == g * k[2])
            and show(dot(u, u) / 2 - 1 / g**2 == -1 / (2 * g**2))
        )


@theorem
def example_masses():
    """Masses 3/4, 1/4, 1/3 in note 95: alpha = 3/4, nu = 3/16, gamma = 1/3, K = 4/3, lambda = 16/9, rho = 4/3."""
    alpha, beta, m3 = 3 / 4, 1 / 4, 1 / 3
    nu = alpha * beta
    gamma = m3 / (alpha + beta)
    K = 1 + gamma
    lam = gamma / nu
    rho = lam / K
    return (
        alpha != beta and alpha + beta == 1
        and nu == 3 / 16 and K == 4 / 3 and lam == 16 / 9 and rho == 4 / 3
        and 2 * lam * nu == 2 * gamma
    )


@theorem
def example_outer_state():
    """Y = (0, R, 0), V = (v, 0, 0), R = 8 s^4/3, v = 1/s^2, K = 4/3.

    Y.V = 0; B_physical = v^2/2 - K/R = 0 exactly; h = (0, 0, -R v), |h| = 8 s^2 / 3;
    T = |N x z|^2 = R v^2 = 8/3 = 2K; P = |h|^2 / K = 16 s^4 / 3.
    """
    s = unknown("s")
    with given(s > 0):
        R, v, K = 8 * s**4 / 3, 1 / s**2, 4 / 3
        Y, V = (0, R, 0), (v, 0, 0)
        h = cross(Y, V)
        return (
            show(dot(Y, V) == 0)
            and show(v**2 / 2 - K / R == 0)
            and show(h[2] == -8 * s**2 / 3) and h[0] == 0 and h[1] == 0
            and show(R * v**2 == 2 * K)
            and show(dot(h, h) / K == 16 * s**4 / 3)
        )


@theorem
def example_spin_projections():
    """N = e_y, P = e_x, m = h/|h| = -e_z: n = 2/3, l = 1/3, k.m = -2/3; nl = 2/9, n^2 - l^2 = 1/3, 1 - (k.m)^2 = 5/9."""
    k = (1 / 3, 2 / 3, 2 / 3)
    n, l, km = dot(k, (0, 1, 0)), dot(k, (1, 0, 0)), dot(k, (0, 0, -1))
    return (
        n == 2 / 3 and l == 1 / 3 and km == -2 / 3
        and n * l == 2 / 9 and n**2 - l**2 == 1 / 3 and 1 - km**2 == 5 / 9 and 1 - n**2 == 5 / 9
    )


@theorem
def example_A_equals_N_and_misses_k_by_a_fixed_angle():
    """s = T/K - 1 = 1, A = N = e_y; |k x A|^2 = 1 - n^2 = 5/9 at every s."""
    K, T = 4 / 3, 8 / 3
    k, A = (1 / 3, 2 / 3, 2 / 3), (0, 1, 0)
    kxA = cross(k, A)
    return T / K - 1 == 1 and dot(kxA, kxA) == 5 / 9


@theorem
def example_total_spin_is_large():
    """L = g k + rho h = (g/3, 2g/3, 2g/3 - 32 s^2/9); for 1 <= g <= 2, s >= 3: |L|^2 <= 16 s^4."""
    g, s = unknown("g"), unknown("s")
    with given(g >= 1, g <= 2, s >= 3):
        L = (g / 3, 2 * g / 3, 2 * g / 3 - 32 * s**2 / 9)
        return show(dot(L, L) <= 16 * s**4, using=[s**2 - 9, 32 * s**2 / 9 - 2 * g / 3])


@theorem
def example_p_squared_from_below():
    """p^2 = rho^2 K / |L|^2 = (64/27)/|L|^2 and |L|^2 <= 16 s^4 give p^2 >= 4/(27 s^4)."""
    pp, L2, s = unknown("pp"), unknown("L2"), unknown("s")
    with given(s >= 3, L2 > 0, pp * L2 == 64 / 27, L2 <= 16 * s**4):
        return show(pp * 27 * s**4 >= 4)


@theorem
def reciprocal_distance_gap():
    """J4 gives |d - R| <= x < R; then |1/d - 1/R| <= x / ((R - x) R)."""
    d, R, x = unknown("d"), unknown("R"), unknown("x")
    with given(R > x, x >= 0, d - R <= x, R - d <= x):
        return show(1 / d - 1 / R <= x / ((R - x) * R)) and show(1 / R - 1 / d <= x / ((R - x) * R))


@theorem
def example_coupling_is_tiny():
    """|Psi| <= lambda (alpha beta r + beta alpha r)/((R - r) R) = 2 gamma r/((R-r)R); r <= 2, R = 8 s^4/3, s >= 3: <= 3/(8 s^8)."""
    s, r = unknown("s"), unknown("r")
    with given(s >= 3, r > 0, r <= 2):
        R = 8 * s**4 / 3
        bound = 2 * (1 / 3) * r / ((R - r) * R)
        return show(bound <= 3 / (8 * s**8), using=[s**4 - 81])


@theorem
def example_energy_excess():
    """e = t^5 with t = 1/s <= 1/3: 0 < (g^2-1)/(2 g^2) <= 3e/2, g = 1 + e; with |Psi| <= 3 t^8/8 the excess lies in (0, 2 t^5]."""
    t = unknown("t")
    with given(t > 0, t <= 1 / 3):
        e = t**5
        g = 1 + e
        excess = (g**2 - 1) / (2 * g**2)
        return (
            show(excess <= 3 * e / 2)
            and show(excess - 3 * t**8 / 8 > 0)
            and show(3 * e / 2 + 3 * t**8 / 8 <= 2 * t**5)
        )


@theorem
def example_energy_excess_is_below_eta_p_squared():
    """|E + 1/2| <= 2 t^5 and p^2 >= 4 t^4 / 27: |E + 1/2| <= eta p^2 once 27 t <= 2 eta, i.e. s >= 27/(2 eta)."""
    t, eta, x, pp = (unknown(n) for n in ("t", "eta", "x", "pp"))
    with given(t > 0, eta > 0, 27 * t <= 2 * eta, x <= 2 * t**5, -x <= 2 * t**5, 27 * pp >= 4 * t**4):
        return show(x <= eta * pp) and show(-x <= eta * pp)


@theorem
def example_meets_the_launch_conditions():
    """All numbered conditions of 186 s.1 (|w| bound replaced by Y.V = 0), 187 s.1 and |B_physical| <= eta p^2."""
    mu, c0 = 1 / 2, 2 / 9
    T, zz = 8 / 3, 8 / 3
    return (
        example_masses()
        and example_binary_frame()
        and example_inner_state()
        and example_outer_state()
        and example_spin_projections()
        and example_total_spin_is_large()
        and example_p_squared_from_below()
        and reciprocal_distance_gap()
        and example_coupling_is_tiny()
        and example_energy_excess()
        and example_energy_excess_is_below_eta_p_squared()
        and example_A_equals_N_and_misses_k_by_a_fixed_angle()
        and T >= mu and zz * mu**2 <= 1
        and 2 / 9 >= c0 and 1 / 3 >= c0
    )
