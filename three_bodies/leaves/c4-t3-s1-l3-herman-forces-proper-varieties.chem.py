"""Leaf c4-t3-s1-l3: what Herman forces on the varieties of a BV scheme (round 2 of this leaf).

The statement in the task is ill posed (see the .md, section 0). The corrected statement: a
certificate with an open part, of kind B or O, in a variety V0 with an invariant measure that is
finite on the compact pieces (IM), forces Herman(V0) to fail.

What the program shows (exact, no float):
  1. Counting step: a wandering set of an injective map has bounded multiplicity of images.
     Exhaustive over all partial injections of 4 points.
  2. Why IM cannot be dropped: H = p q, the invariant line {q = 0}, an open arc that never returns.
  3. Angular momentum is a polynomial first integral, so M must be the level of all integrals.
  4. New. The Lagrange critical level of the planar problem: E c^2 = -s^3 / (2 M), with
     s = m1 m2 + m1 m3 + m2 m3 and M = m1 + m2 + m3. Rational for rational masses.
  5. New. A rational start on that level, equal masses: positions a 3-4-5 triangle, rational
     velocities, E = -121/450, c = 45/11, E c^2 = -9/2. So critical levels hold rational starts.
  6. New. The Lagrange relative equilibrium is non-degenerate for all positive masses: the Hessian
     of the amended potential in the side lengths is -3 D + (4 / s) m m^T, with determinant
     9 m12 m13 m23 (m_ij = m_i m_j), and its gradient is 0 at side 1 when c^2 = s^2 / M.
  7. New. Speed bound on gap >= d, and the exponent count behind "the floor can not be dropped by
     a time change" (.md section 3, Remark 3).
Everything else is a named `sorry`, listed at the foot.

Joins by reading (no program checks them): see the top of the .md (J1 to J8).
"""

from fractions import Fraction
from itertools import combinations, product

from chemlean import *

# --- 1. Counting step. ---


def partial_injections(n):
    pts = range(n)
    for k in range(n + 1):
        for dom in combinations(pts, k):
            for img in product(pts, repeat=k):
                if len(set(img)) == k:
                    yield dict(zip(dom, img))


def power(f, m, x):
    """f^m(x), or None if undefined."""
    for _ in range(m):
        if x not in f:
            return None
        x = f[x]
    return x


@theorem
def a_wandering_set_has_bounded_multiplicity():
    """n = 4, N = 6. For every partial injection f, every W, every T0 < N: if f^k W misses W for
    all T0 < k <= N, then every y lies in at most T0 + 1 of the sets f^n W, 0 <= n <= N."""
    n, N = 4, 6
    subsets = [set(c) for r in range(1, n + 1) for c in combinations(range(n), r)]
    for f in partial_injections(n):
        for W in subsets:
            img = [{power(f, m, x) for x in W} - {None} for m in range(N + 1)]
            for T0 in range(N):
                if all(not (img[k] & W) for k in range(T0 + 1, N + 1)):
                    for y in range(n):
                        if sum(1 for m in range(N + 1) if y in img[m]) > T0 + 1:
                            return False
    return True


# --- 2. Why an invariant measure is needed. ---

p, q = (unknown(s) for s in ("p", "q"))


@theorem
def the_hamiltonian_pq_is_conserved_by_its_own_flow():
    """H = p q. q' = dH/dp = q, p' = -dH/dq = -p. dH/dt = p q' + q p' = 0."""
    return show(p * q + q * (-p) == 0)


@theorem
def an_open_arc_of_the_dissipative_line_never_returns():
    """On {q = 0} (invariant, as q' = q) the flow is p -> p e^-t. Exact stand-in: the halving map,
    the time-log-2 map. h^n((1, 2)) = (2^-n, 2^(1-n)) misses (1, 2) for 1 <= n <= 200."""
    for n in range(1, 201):
        hi = Fraction(2, 2**n)
        if hi > 1:
            return False
    return True


# --- 3. Angular momentum. ---

x1, x2 = (unknown(s) for s in ("x1", "x2"))
r3 = unknown("r3")  # r^-3; the central field is a = -x r^-3


@theorem
def angular_momentum_is_a_first_integral_of_a_central_field():
    """J = x1 v2 - x2 v1. J' = x1 a2 - x2 a1 = x1 (-r3 x2) - x2 (-r3 x1) = 0."""
    return show(x1 * (-r3 * x2) - x2 * (-r3 * x1) == 0)


# --- 4. The Lagrange critical value. ---

s, M, a = unknown("s", above=0), unknown("M", above=0), unknown("a", above=0)


@theorem
def the_lagrange_critical_value_is_rational_in_the_masses():
    """Equilateral side a: U = s / a, I = s a^2 / M. Any relative equilibrium has w^2 I = U
    (virial, U homogeneous of degree -1), E = w^2 I / 2 - U, c = I w. So
    E c^2 = (w^2 I / 2 - U) I^2 w^2 with w^2 = U / I, which is -s^3 / (2 M), free of a."""
    U = s / a
    I = s * a**2 / M
    w2 = U / I
    E = w2 * I / 2 - U
    return show(E * I**2 * w2 == -(s**3) / (2 * M))


# --- 5. A rational start on the equal-mass Lagrange critical level. ---


@theorem
def a_rational_start_lies_on_the_lagrange_critical_level():
    """Equal masses 1: s = 3, M = 3, so the level is E c^2 = -9/2. Positions: the 3-4-5 triangle,
    centred. Velocities rational, total momentum 0. Mutual distances 3, 4, 5 (rational, as the
    lifted coordinates need). Checks E = -121/450, c = 45/11, E c^2 = -9/2, E < 0."""
    Fr = Fraction
    pos = [(Fr(-1), Fr(-4, 3)), (Fr(2), Fr(-4, 3)), (Fr(-1), Fr(8, 3))]
    vel = [
        (Fr(7133, 16060), Fr(-2171, 9636)),
        (Fr(3921, 16060), Fr(5371, 12045)),
        (Fr(-5527, 8030), Fr(-3543, 16060)),
    ]
    centred = sum(x for x, _ in pos) == 0 and sum(y for _, y in pos) == 0
    still = sum(u for u, _ in vel) == 0 and sum(w for _, w in vel) == 0

    def d2(i, j):
        return (pos[i][0] - pos[j][0]) ** 2 + (pos[i][1] - pos[j][1]) ** 2

    sides = sorted([d2(0, 1), d2(0, 2), d2(1, 2)]) == [9, 16, 25]
    U = Fr(1, 3) + Fr(1, 4) + Fr(1, 5)
    K = sum(u * u + w * w for u, w in vel) / 2
    E = K - U
    c = sum(x * w - y * u for (x, y), (u, w) in zip(pos, vel))
    kappa = Fr(3) ** 3 / (2 * 3)
    return (
        centred
        and still
        and sides
        and E == Fr(-121, 450)
        and c == Fr(45, 11)
        and E * c * c == -kappa
        and E < 0
    )


# --- 6. The Lagrange relative equilibrium is non-degenerate. ---

m12, m13, m23 = (unknown(n, above=0) for n in ("m12", "m13", "m23"))
Mt = unknown("Mt", above=0)


@theorem
def the_amended_potential_is_critical_at_the_equilateral_triangle():
    """V_c(r) = -sum m_a / r_a + c^2 / (2 I), I = sum m_a r_a^2 / Mt, s = sum m_a.
    d V_c / d r_a = m_a / r_a^2 - c^2 m_a r_a / (Mt I^2). At r_a = 1, I = s / Mt, with
    c^2 = s^2 / Mt, this is m_a (1 - 1) = 0, for each a."""
    sig = m12 + m13 + m23
    I = sig / Mt
    c2 = sig**2 / Mt
    return all(show(m - c2 * m / (Mt * I**2) == 0) for m in (m12, m13, m23))


@theorem
def the_lagrange_relative_equilibrium_is_non_degenerate():
    """Hessian of V_c at r = (1, 1, 1), c^2 = s^2 / Mt: from -U, diag(-2 m_a); from c^2 / (2 I),
    -m_a delta_ab + 4 m_a m_b / s (the derivative of I^-2 gives 2 * 2 m_b r_b / Mt). So
    H = -3 diag(m) + (4 / s) m m^T. Its determinant, written out, is 9 m12 m13 m23 > 0."""
    sig = m12 + m13 + m23
    m = (m12, m13, m23)
    H = [[(-3 * m[i] if i == j else 0) + 4 * m[i] * m[j] / sig for j in range(3)] for i in range(3)]
    det = (
        H[0][0] * (H[1][1] * H[2][2] - H[1][2] * H[2][1])
        - H[0][1] * (H[1][0] * H[2][2] - H[1][2] * H[2][0])
        + H[0][2] * (H[1][0] * H[2][1] - H[1][1] * H[2][0])
    )
    return show(det == 9 * m12 * m13 * m23)


# --- 7. Speed bound, and exponents. ---

E_, U_, mm = unknown("E"), unknown("U", above=0), unknown("m", above=0)


@theorem
def kinetic_energy_is_at_most_the_potential_on_a_negative_level():
    """m |v|^2 <= 2 K = 2 (E + U) <= 2 U when E < 0. On gap >= d, U <= s / d, so speed is bounded."""
    with given(E_ < 0):
        return show(2 * (E_ + U_) / mm <= 2 * U_ / mm)


@theorem
def the_sqrt_U_time_change_diverges_at_binary_collisions_on_the_integral_level():
    """Planar, binary relative distance r. Fibre measure of {H = E, J = c} near r = 0: area r dr,
    1/r from delta(J), the third body's momentum disc gives r^(-1/2). Unweighted: r^(-1/2),
    integrable. With weight U^(1/2) ~ r^(-1/2): r^(-1), not integrable (log). On the energy
    level alone (no J): area r, density U^1 ~ r^-1, weight r^-1/2: r^(-1/2), integrable."""
    Fr = Fraction
    full = 1 - 1 + Fr(-1, 2)
    weighted = full + Fr(-1, 2)
    energy_only = 1 - 1 + Fr(-1, 2)
    return full > -1 and weighted == -1 and energy_only > -1


@theorem
def a_morse_bott_critical_set_of_transverse_rank_six_has_finite_fibre_measure_scale():
    """delta(Q) over |y| < rho in R^n, Q a non-degenerate quadratic form: scales as rho^(n - 2),
    since Q(rho u) = rho^2 Q(u). For the planar reduced space n = 6: exponent 4 > 0. A saddle in
    n = 2 (Q = x y) gives exponent 0 and the measure of {Q = 0} is infinite (log)."""
    rho, y1, y2 = unknown("rho", above=0), unknown("y1"), unknown("y2")
    homogeneous = show((rho * y1) * (rho * y2) == rho**2 * (y1 * y2))
    return homogeneous and 6 - 2 > 0


# --- Named sorries. ---


@theorem
def the_witness_gives_an_open_part_of_the_kind():
    return sorry(
        "J1, T2 Theorem 5(b) read as a statement: Phi_t(x) in int Y gives a relatively open "
        "neighbourhood of x in V0 inside the answer set"
    )


@theorem
def the_answer_set_returns_to_a_collision_free_compact():
    return sorry(
        "J2': every state in the B or O answer set of a witness has "
        "liminf_t (size + 1/gap) < infinity (weaker than one floor for all time)"
    )


@theorem
def euler_relative_equilibria_are_non_degenerate():
    return sorry(
        "Euler (collinear) relative equilibria are non-degenerate critical points of the "
        "amended potential, for all masses; needed only at Euler critical levels"
    )


@theorem
def the_spatial_integral_level_has_finite_fibre_measure():
    return sorry(
        "IM-fin(d) for the spatial problem: J vector, its singular set (rectilinear motions) "
        "at c = 0, and the relative equilibria at c != 0"
    )


@theorem
def finite_fibre_measure_on_planar_levels():
    """IM-fin(d), planar: regular levels by compactness; Lagrange levels by non-degeneracy and
    the scaling (hand, .md section 2); Euler levels by the sorry."""
    return (
        the_lagrange_relative_equilibrium_is_non_degenerate()
        and the_amended_potential_is_critical_at_the_equilateral_triangle()
        and a_morse_bott_critical_set_of_transverse_rank_six_has_finite_fibre_measure_scale()
        and euler_relative_equilibria_are_non_degenerate()
    )


@theorem
def the_corrected_lemma():
    """Chain: J1 and J2' give N open in V0 and inside the returning set; IM(V0) plus the
    counting step plus the speed bound give N inside Omega(V0); so Herman(V0) fails."""
    return (
        a_wandering_set_has_bounded_multiplicity()
        and kinetic_energy_is_at_most_the_potential_on_a_negative_level()
        and the_witness_gives_an_open_part_of_the_kind()
        and the_answer_set_returns_to_a_collision_free_compact()
        and finite_fibre_measure_on_planar_levels()
    )
